#!/usr/bin/env node
/**
 * 从线上 https://feedmcp.com 自动抓取全站中英文 Markdown 文档与机器规范，
 * 镜像同步到本仓库 docs/，并自动注入 github-docs UTM 归因与目录总索引。
 *
 * 供 GitHub Actions（.github/workflows/sync-docs.yml）每天定时运行，也可本地手动执行：
 *   node scripts/sync-from-live.mjs
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, '..');
const DOCS_OUT = path.join(REPO_ROOT, 'docs');
const SITE_ORIGIN = (process.env.SITE_URL || 'https://feedmcp.com').replace(/\/$/, '');
const UTM_SOURCE = 'github-docs';
const UTM_MEDIUM = 'docs';
const CONCURRENCY = Number(process.env.SYNC_CONCURRENCY || 12);
const MIN_EXPECTED_DOCS = 500;

const PRESERVED_DOCS = new Set(['guardrails.md', 'mcp-setup.md', 'platforms.md', 'reference.md']);
const EXTRA_MD_FILES = ['agents.md', 'auth.md'];
const RAW_MACHINE_FILES = [
  'llms.txt',
  'llms-full.txt',
  'zh/llms.txt',
  'openapi.json',
  'prices.json',
];
// GitHub 镜像仅保留英文（根路径）与简体中文（/zh/），保持 AI 索引器（Context7/DeepWiki）高信噪比；
// 其余语种通过文档索引与主 README 顶部的 14 语种官网导航引流至 feedmcp.com 正本。
const DEFAULT_SKIP_LOCALES = new Set([
  'zh-hant', 'ja', 'ko', 'es', 'pt', 'fr', 'de', 'ru', 'id', 'vi', 'tr', 'it',
]);
const SITE_LOCALE_LINKS = [
  ['English', '/'],
  ['简体中文', '/zh/'],
  ['繁體中文', '/zh-hant/'],
  ['日本語', '/ja/'],
  ['한국어', '/ko/'],
  ['Español', '/es/'],
  ['Português', '/pt/'],
  ['Français', '/fr/'],
  ['Deutsch', '/de/'],
  ['Русский', '/ru/'],
  ['Bahasa Indonesia', '/id/'],
  ['Tiếng Việt', '/vi/'],
  ['Türkçe', '/tr/'],
  ['Italiano', '/it/'],
];

function isMachinePath(pathname) {
  return (
    pathname.startsWith('/.well-known/') ||
    /\.(txt|json|xml|md|yaml|yml|svg|png|ico|zip)$/i.test(pathname)
  );
}

function campaignFor(relPosix) {
  if (relPosix === 'agents.md') return 'agents';
  if (relPosix === 'auth.md') return 'auth';
  const parts = relPosix.split('/');
  if (parts[0] === 'zh') {
    const sec = parts.length > 2 ? parts[1] : 'site';
    return `zh-${sec}`;
  }
  const sec = parts.length > 1 ? parts[0] : 'site';
  return `en-${sec}`;
}

function addUtm(rawUrl, campaign) {
  let u;
  try {
    u = rawUrl.startsWith('/') ? new URL(rawUrl, SITE_ORIGIN) : new URL(rawUrl);
  } catch {
    return rawUrl;
  }
  if (u.origin !== SITE_ORIGIN) return rawUrl;
  if (isMachinePath(u.pathname)) return u.toString();
  if (!u.searchParams.has('utm_source')) u.searchParams.set('utm_source', UTM_SOURCE);
  if (!u.searchParams.has('utm_medium')) u.searchParams.set('utm_medium', UTM_MEDIUM);
  if (!u.searchParams.has('utm_campaign')) u.searchParams.set('utm_campaign', campaign);
  return u.toString();
}

function sitePathToRepoMd(sitePath, allMirroredSet, fromRelPosix) {
  const clean = sitePath.split('#')[0].split('?')[0].replace(/\/$/, '');
  if (!clean || clean === '' || clean === '/zh') return null;
  const candidate = clean.replace(/^\//, '') + '.md';
  if (!allMirroredSet.has(candidate)) return null;
  let rel = path.posix.relative(path.posix.dirname(fromRelPosix), candidate);
  if (!rel.startsWith('.')) rel = './' + rel;
  return rel;
}

function rewriteMarkdown(content, relPosix, allMirroredSet) {
  const campaign = campaignFor(relPosix);

  let frontmatter = '';
  let body = content;
  const fmMatch = content.match(/^---\n[\s\S]*?\n---\n/);
  if (fmMatch) {
    frontmatter = fmMatch[0];
    body = content.slice(frontmatter.length);
  }

  body = body.replace(/<p class="crumbs">([\s\S]*?)<\/p>\n?/g, (_, inner) => {
    const converted = inner.replace(/<a\s+href="([^"]+)">([^<]+)<\/a>/g, (_m, href, label) => {
      const repoRel = sitePathToRepoMd(href, allMirroredSet, relPosix);
      return `[${label}](${repoRel ?? addUtm(href, campaign)})`;
    });
    return `${converted}\n\n`;
  });

  const lines = body.split('\n');
  let inFence = false;
  let fenceChar = '';
  const outLines = [];

  for (const line of lines) {
    const fence = line.match(/^\s*(`{3,}|~{3,})/);
    if (fence) {
      if (!inFence) {
        inFence = true;
        fenceChar = fence[1][0];
      } else if (fence[1][0] === fenceChar) {
        inFence = false;
        fenceChar = '';
      }
      outLines.push(line);
      continue;
    }
    if (inFence) {
      outLines.push(line);
      continue;
    }

    const rewritten = line.replace(
      /(!?\[(?:[^\]`]|`[^`]*`)*\]\()((?:\/|https:\/\/feedmcp\.com\/)[^)\s]*)(\))|(`[^`]*`)|((?:^|[\s(>：:])https:\/\/feedmcp\.com\/[^\s)<>"'，。；、]*)/g,
      (m, linkPre, linkUrl, linkPost, inlineCode, bareMatch) => {
        if (linkPre) {
          if (linkPre.startsWith('![')) return m;
          return `${linkPre}${addUtm(linkUrl, campaign)}${linkPost}`;
        }
        if (inlineCode) return inlineCode;
        if (bareMatch) {
          if (bareMatch.includes('utm_source=')) return bareMatch;
          const lead = bareMatch.match(/^([\s(>：:])/);
          const pre = lead ? lead[1] : '';
          const rawUrl = pre ? bareMatch.slice(pre.length) : bareMatch;
          const trailMatch = rawUrl.match(/([.,;:!?]+)$/);
          const cleanUrl = trailMatch ? rawUrl.slice(0, -trailMatch[1].length) : rawUrl;
          const trail = trailMatch ? trailMatch[1] : '';
          return `${pre}${addUtm(cleanUrl, campaign)}${trail}`;
        }
        return m;
      },
    );

    outLines.push(rewritten);
  }

  let result = frontmatter + outLines.join('\n').trimEnd() + '\n';
  const canonMatch = frontmatter.match(/^canonical:\s*"([^"]+)"/m);
  if (canonMatch) {
    const webUrl = addUtm(canonMatch[1], campaign);
    const keysUrl = addUtm(relPosix.startsWith('zh/') ? '/zh/console/keys/' : '/console/keys/', campaign);
    const isZh = relPosix.startsWith('zh/');
    const footer = isZh
      ? `\n---\n\n> 在线文档：[${canonMatch[1]}](${webUrl}) · [免费获取 API Key（送 $0.10，免绑卡）](${keysUrl})\n`
      : `\n---\n\n> Live page: [${canonMatch[1]}](${webUrl}) · [Get a free $0.10 API key (no card)](${keysUrl})\n`;
    if (!result.includes('utm_source=github-docs') || !result.includes('/console/keys/')) {
      result += footer;
    }
  }
  return result;
}

async function fetchText(url, retries = 3) {
  let lastErr;
  for (let i = 0; i < retries; i++) {
    try {
      const res = await fetch(url, {
        headers: {
          'User-Agent': 'FeedMCP-GitHub-Docs-Sync/1.0 (+https://github.com/FeedMCP/feedmcp)',
          Accept: 'text/markdown, text/plain, application/json, application/xml;q=0.9, */*;q=0.5',
        },
        signal: AbortSignal.timeout(20000),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status} for ${url}`);
      return await res.text();
    } catch (err) {
      lastErr = err;
      if (i + 1 < retries) await new Promise((r) => setTimeout(r, 600 * (i + 1)));
    }
  }
  throw lastErr;
}

function extractLocs(xml) {
  return [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].trim());
}

/** 从 sitemap 的 hreflang 交替链接自动发现新增的非中英语种前缀，防止官网后续再加语种时同步报错 */
function discoverSkipLocales(xmlList) {
  const skip = new Set(DEFAULT_SKIP_LOCALES);
  const re = /<xhtml:link\b[^>]*\bhreflang="([^"]+)"[^>]*\bhref="([^"]+)"/gi;
  for (const xml of xmlList) {
    for (const m of xml.matchAll(re)) {
      const lang = m[1].trim().toLowerCase();
      if (lang === 'en' || lang === 'zh' || lang === 'zh-cn' || lang === 'x-default') continue;
      try {
        const u = new URL(m[2].trim());
        if (u.origin !== SITE_ORIGIN) continue;
        const segs = u.pathname.replace(/^\/+|\/+$/g, '').split('/').filter(Boolean);
        // 仅从单段语言首页（如 /de/、/ja/、/ar/）提取语种前缀，避免误伤常规英文路径
        if (segs.length === 1 && segs[0].toLowerCase() !== 'zh') {
          skip.add(segs[0].toLowerCase());
        }
      } catch {
        // ignore malformed href
      }
    }
  }
  return skip;
}

/** 将公开网页 URL 转为 docs/ 下的目标 .md 相对路径；跳过首页、控制台、非中英语种与带日期的历史热搜存档 */
function pageUrlToRelMd(rawUrl, skipLocales = DEFAULT_SKIP_LOCALES) {
  const u = new URL(rawUrl);
  if (u.origin !== SITE_ORIGIN) return null;
  const p = u.pathname.replace(/\/+$/, '');
  if (!p || p === '' || p === '/zh') return null;
  const firstSeg = p.slice(1).split('/')[0].toLowerCase();
  if (skipLocales.has(firstSeg)) return null;
  if (p.startsWith('/console') || p.startsWith('/zh/console')) return null;
  if (p.startsWith('/.well-known')) return null;
  // 仅保留 6 平台今日实时热搜页，跳过每日历史存档（避免每天无限膨胀）
  if (/\/tools\/hot-search\/[^/]+\/\d{4}-\d{2}-\d{2}$/.test(p)) return null;
  return p.replace(/^\//, '') + '.md';
}

async function runPool(items, limit, worker) {
  const results = new Array(items.length);
  let next = 0;
  async function loop() {
    while (next < items.length) {
      const i = next++;
      results[i] = await worker(items[i], i);
    }
  }
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, loop));
  return results;
}

function extractTitleFromText(raw, fallback) {
  const fm = raw.match(/^title:\s*"([^"]+)"/m);
  if (fm) return fm[1].replace(/\s*\|\s*FeedMCP\s*$/i, '').trim();
  const h1 = raw.match(/^#\s+(.+)$/m);
  if (h1) return h1[1].trim();
  return fallback;
}

function writeFileEnsureDir(filePath, content) {
  fs.mkdirSync(path.dirname(filePath), { recursive: true });
  fs.writeFileSync(filePath, content, 'utf8');
}

function rmOldMirrored(dir, relBase = '') {
  if (!fs.existsSync(dir)) return;
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, ent.name);
    if (!relBase && PRESERVED_DOCS.has(ent.name)) continue;
    fs.rmSync(full, { recursive: true, force: true });
  }
}

function generateIndexes(mirroredMds, titles) {
  const zhFiles = mirroredMds.filter((f) => f.startsWith('zh/'));
  const enFiles = mirroredMds.filter((f) => !f.startsWith('zh/'));
  const pick = (arr, prefix) => arr.filter((f) => f.startsWith(prefix));
  const listFor = (files, relPrefix) =>
    files
      .slice()
      .sort()
      .map((f) => `- [${titles.get(f) || path.basename(f, '.md')}](./${path.posix.relative(relPrefix, f)})`)
      .join('\n');

  const zhPlatformHubs = pick(zhFiles, 'zh/apis/').filter((f) => f.split('/').length === 3);
  const zhEndpoints = pick(zhFiles, 'zh/apis/').filter((f) => f.split('/').length > 3);
  const zhByPlatform = new Map();
  for (const ep of zhEndpoints) {
    const plat = ep.split('/')[2];
    if (!zhByPlatform.has(plat)) zhByPlatform.set(plat, []);
    zhByPlatform.get(plat).push(ep);
  }
  let zhEpDetails = '';
  for (const [plat, eps] of [...zhByPlatform.entries()].sort()) {
    const hub = `zh/apis/${plat}.md`;
    zhEpDetails += `\n### ${titles.get(hub) || plat}（${eps.length} 个接口）\n\n`;
    if (titles.has(hub)) {
      zhEpDetails += `- **[平台总览](./apis/${plat}.md)** · **[MCP 接入](./mcp/${plat}.md)**\n`;
    }
    zhEpDetails += listFor(eps, 'zh') + '\n';
  }

  const localeBar = (campaign) =>
    SITE_LOCALE_LINKS.map(([label, href]) => `[${label}](${addUtm(href, campaign)})`).join(' · ');

  const zhReadme = `# FeedMCP 中文完整文档索引（21 平台 · ${zhEndpoints.length} 接口）

> 本目录由 [FeedMCP 官网](${addUtm('/zh/', 'zh-index')}) 每日自动镜像同步（GitHub 仓库保留中英双语核心文档，其余 12 种语言请直接访问官网对应语种版本）。
>
> **官网 14 语种文档直达**：${localeBar('zh-index')}
>
> **远程 MCP 地址**：\`https://api.feedmcp.com/mcp\`（Streamable HTTP，\`find\` / \`describe\` 免费免 Key）
> **免费试用**：前往 [FeedMCP 控制台](${addUtm('/zh/console/keys/', 'zh-index')}) 用邮箱注册即送 **$0.10**（免绑卡） · [完整定价表](./pricing.md) · [English Docs](../README.md)

## 核心入口

- [定价与免费试用](./pricing.md) · [数据接口总览](./apis.md) · [远程 MCP 总览](./mcp.md) · [AI 客户端接入总览](./integrations.md)
- [中文 llms.txt](./llms.txt) · [Agent 自动接入说明 (\`agents.md\`)](../agents.md) · [OpenAPI 规范](../openapi.json) · [实时价格 JSON](../prices.json)

## 1. 21 个平台 MCP 服务指南

${listFor(pick(zhFiles, 'zh/mcp/'), 'zh')}

## 2. 12 个 AI 客户端接入指南（Claude / Cursor / Codex / DeepSeek / WorkBuddy / 豆包 / Dify / n8n）

${listFor(pick(zhFiles, 'zh/integrations/'), 'zh')}

## 3. 核心开发文档与数据对象

${listFor(pick(zhFiles, 'zh/docs/'), 'zh')}

## 4. 按数据类型浏览（评论 / 字幕 / 热榜 / 广告库 / 达人报价 / 电商）

${listFor(pick(zhFiles, 'zh/roles/'), 'zh')}

## 5. 实战教程与方案对比

### 实战指南
${listFor(pick(zhFiles, 'zh/guides/'), 'zh')}

### 方案与价格对比
${listFor(pick(zhFiles, 'zh/compare/'), 'zh')}

## 6. 免费实时热搜榜与历史存档

${listFor(pick(zhFiles, 'zh/tools/'), 'zh')}

## 7. 常见报错与实操问答（小红书 461 / 抖音星图 / 微信 200013 / 导出评论）

${listFor(pick(zhFiles, 'zh/answers/'), 'zh')}

## 8. 21 平台 ${zhEndpoints.length} 个数据接口明细

### 平台总览页
${listFor(zhPlatformHubs, 'zh')}
${zhEpDetails}
`;
  writeFileEnsureDir(path.join(DOCS_OUT, 'zh', 'README.md'), zhReadme);

  const enPlatformHubs = pick(enFiles, 'apis/').filter((f) => f.split('/').length === 2);
  const enEndpoints = pick(enFiles, 'apis/').filter((f) => f.split('/').length > 2);
  const enByPlatform = new Map();
  for (const ep of enEndpoints) {
    const plat = ep.split('/')[1];
    if (!enByPlatform.has(plat)) enByPlatform.set(plat, []);
    enByPlatform.get(plat).push(ep);
  }
  let enEpDetails = '';
  for (const [plat, eps] of [...enByPlatform.entries()].sort()) {
    const hub = `apis/${plat}.md`;
    enEpDetails += `\n### ${titles.get(hub) || plat} (${eps.length} endpoints)\n\n`;
    if (titles.has(hub)) {
      enEpDetails += `- **[Platform overview](./apis/${plat}.md)** · **[MCP guide](./mcp/${plat}.md)**\n`;
    }
    enEpDetails += listFor(eps, '.') + '\n';
  }

  const enReadme = `# FeedMCP Full Documentation Mirror (21 Platforms · ${enEndpoints.length} Endpoints)

> Mirrored daily from [feedmcp.com](${addUtm('/', 'en-index')}) (English & Simplified Chinese are mirrored in this repo; all 14 localized versions are live on feedmcp.com). Looking for Chinese docs? See **[中文完整文档索引 (\`docs/zh/README.md\`)](./zh/README.md)**.
>
> **Official site in 14 languages**: ${localeBar('en-index')}
>
> **Remote MCP endpoint**: \`https://api.feedmcp.com/mcp\` (Streamable HTTP — \`find\` and \`describe\` are free with no key)
> **Free trial**: Sign up at [FeedMCP Console](${addUtm('/console/keys/', 'en-index')}) for **$0.10 free credit** (no card) · [Pricing](./pricing.md) · [MCP Setup](./mcp-setup.md) · [Spend Guardrails](./guardrails.md)

## Machine-Readable Specs & Entry Points

- [Agent setup instructions (\`agents.md\`)](./agents.md) · [Auth guide (\`auth.md\`)](./auth.md)
- [\`llms.txt\`](./llms.txt) · [\`llms-full.txt\`](./llms-full.txt) · [Chinese \`zh/llms.txt\`](./zh/llms.txt)
- [\`openapi.json\`](./openapi.json) · [\`prices.json\`](./prices.json)

## 1. Platform MCP Guides (21 Platforms)

${listFor(pick(enFiles, 'mcp/'), '.')}

## 2. AI Client Integrations (12 Clients)

${listFor(pick(enFiles, 'integrations/'), '.')}

## 3. Core API Documentation & Data Objects

${listFor(pick(enFiles, 'docs/'), '.')}

## 4. Browse by Capability Role

${listFor(pick(enFiles, 'roles/'), '.')}

## 5. Guides & Comparisons

### Guides
${listFor(pick(enFiles, 'guides/'), '.')}

### Comparisons
${listFor(pick(enFiles, 'compare/'), '.')}

## 6. Free Hot Search Tools

${listFor(pick(enFiles, 'tools/'), '.')}

## 7. Answers & Troubleshooting

${listFor(pick(enFiles, 'answers/'), '.')}

## 8. All ${enEndpoints.length} Endpoints across 21 Platforms

### Platform Hubs
${listFor(enPlatformHubs, '.')}
${enEpDetails}
`;
  writeFileEnsureDir(path.join(DOCS_OUT, 'README.md'), enReadme);
}

async function main() {
  const sitemapIndexXml = await fetchText(`${SITE_ORIGIN}/sitemap.xml`);
  const subSitemaps = extractLocs(sitemapIndexXml).filter((u) => !u.endsWith('sitemap-trends.xml'));
  if (!subSitemaps.length) throw new Error('No sub-sitemaps found in sitemap.xml');

  const subXmls = await runPool(subSitemaps, 6, (u) => fetchText(u));
  const skipLocales = discoverSkipLocales(subXmls);
  const relSet = new Set(EXTRA_MD_FILES);
  for (const xml of subXmls) {
    for (const loc of extractLocs(xml)) {
      const rel = pageUrlToRelMd(loc, skipLocales);
      if (rel) relSet.add(rel);
    }
  }

  const mirroredMds = [...relSet].sort();
  if (mirroredMds.length < MIN_EXPECTED_DOCS) {
    throw new Error(`Refusing to sync: only discovered ${mirroredMds.length} docs (< ${MIN_EXPECTED_DOCS})`);
  }
  console.log(`Discovered ${mirroredMds.length} en/zh markdown docs across ${subSitemaps.length} sitemaps (skipped ${skipLocales.size} non-en/zh locales); fetching...`);

  const fetchedMds = await runPool(mirroredMds, CONCURRENCY, async (rel) => {
    const raw = await fetchText(`${SITE_ORIGIN}/${rel}`);
    if (!raw || raw.trim().startsWith('<!doctype html') || raw.trim().startsWith('<html')) {
      throw new Error(`Unexpected HTML response for ${SITE_ORIGIN}/${rel}`);
    }
    return { rel, raw };
  });

  const fetchedMachine = await runPool(RAW_MACHINE_FILES, 6, async (rel) => {
    const raw = await fetchText(`${SITE_ORIGIN}/${rel}`);
    return { rel, raw };
  });

  // 所有远端拉取均成功后，再原子替换本地 docs/（避免中途失败破坏已有文档）
  rmOldMirrored(DOCS_OUT);

  const titles = new Map();
  for (const { rel, raw } of fetchedMds) {
    titles.set(rel, extractTitleFromText(raw, path.basename(rel, '.md')));
    const rewritten = rewriteMarkdown(raw, rel, relSet);
    writeFileEnsureDir(path.join(DOCS_OUT, rel), rewritten);
  }
  for (const { rel, raw } of fetchedMachine) {
    writeFileEnsureDir(path.join(DOCS_OUT, rel), raw);
  }

  generateIndexes(mirroredMds, titles);
  console.log(`Synced ${fetchedMds.length} markdown docs + ${fetchedMachine.length} machine specs + 2 index READMEs.`);
}

main().catch((err) => {
  console.error('[sync-from-live failed]', err);
  process.exit(1);
});
