#!/usr/bin/env node
// Put the copy where it will be read, before you judge it: an X-style phone feed, your post between other
// people's, at thumb-scroll size. "Does this actually grab my attention or not?" is a question about the feed,
// never about the document you wrote it in.
//
//   node feed.mjs draft.txt                       → draft.feed.png (390×844 phone, dark)
//   node feed.mjs draft.txt --image chart.png --name "Maya" --handle maya --avatar me.jpg
//   node feed.mjs v1.txt v2.txt v3.txt            → one PNG per version, same neighbours: compare side by side
//   node feed.mjs draft.txt --desktop             → 600-wide timeline column instead of a phone
//   node feed.mjs draft.txt --neighbours feed.json  ([{name,handle,text}] taken from the real feed you will post into)
//
// Then do the two-second test on the PNG: look away, look back, one Mississippi, two Mississippi. Do you get it?
// Needs playwright-core (from the project, this folder or `npm i -g playwright-core`) and Chrome or Playwright's Chromium.
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { execSync } from "node:child_process";

function playwright() {
  const roots = [process.cwd(), import.meta.dirname];
  try { roots.push(execSync("npm root -g", { encoding: "utf8" }).trim()); } catch {}
  if (process.env.PLAYWRIGHT_FROM) roots.unshift(process.env.PLAYWRIGHT_FROM);
  for (const r of roots) { try { return createRequire(path.join(r, "_.js"))("playwright-core"); } catch {} }
  throw new Error("playwright-core not found: npm i -g playwright-core, or set PLAYWRIGHT_FROM to a folder that has it");
}

const args = process.argv.slice(2); const files = []; const opt = { name: "You", handle: "you" };
for (let i = 0; i < args.length; i++) {
  const a = args[i];
  if (a === "--desktop") opt.desktop = true;
  else if (a.startsWith("--")) opt[a.slice(2)] = args[++i];
  else files.push(a);
}
if (!files.length) { console.error("usage: node feed.mjs <draft.txt> [more.txt] [--image f] [--name n] [--handle h] [--avatar f] [--desktop] [--neighbours f.json]"); process.exit(1); }

// Generic neighbours: the kinds of posts a builder's feed is made of. Replace with real ones (--neighbours).
const neighbours = opt.neighbours ? JSON.parse(fs.readFileSync(opt.neighbours, "utf8")) : [
  { name: "Launch Guy", handle: "shipfast", text: "We're excited to announce our biggest release yet 🚀\n\nSeamless. Powerful. Built for teams who move fast.\n\nTry it free today 👇" },
  { name: "AI News", handle: "ainews", text: "BREAKING: the new model is here and it changes everything.\n\nHere are 10 things you need to know (thread) 🧵" },
  { name: "Indie Builder", handle: "indiebuilds", text: "If you're building in AI, let's connect 🤝" },
  { name: "Growth Tips", handle: "growthtips", text: "Most people don't realise this about distribution.\n\nLet that sink in." },
];

const esc = s => s.replace(/[&<>]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
const data = f => `data:image/${path.extname(f).slice(1).replace("jpg", "jpeg")};base64,${fs.readFileSync(f).toString("base64")}`;
const icon = d => `<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#71767b" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
const actions = `<div class="act">${icon('<path d="M4 12a8 8 0 1 1 4.5 7.2L4 20l1-4A8 8 0 0 1 4 12Z"/>')}${icon('<path d="M7 7h9a3 3 0 0 1 3 3v6M17 17H8a3 3 0 0 1-3-3V8M4.5 9.5 7 7l2.5 2.5M19.5 14.5 17 17l-2.5-2.5"/>')}${icon('<path d="M12 20s-7-4.4-7-9.5A4 4 0 0 1 12 8a4 4 0 0 1 7 2.5C19 15.6 12 20 12 20Z"/>')}${icon('<path d="M5 20V10M12 20V4M19 20v-7"/>')}${icon('<path d="M6 4h12v16l-6-4-6 4Z"/>')}</div>`;
const post = (p, mine) => `<div class="post${mine ? " mine" : ""}"><div class="av" ${p.avatar ? `style="background-image:url(${p.avatar})"` : ""}>${p.avatar ? "" : esc(p.name[0])}</div><div class="body">
  <div class="head"><b>${esc(p.name)}</b><span>@${esc(p.handle)} · ${mine ? "now" : p.age || "2h"}</span></div>
  <div class="text">${esc(p.text)}</div>${p.image ? `<img class="media" src="${p.image}">` : ""}${actions}</div></div>`;

const { chromium } = playwright();
const browser = await chromium.launch().catch(() => chromium.launch({ channel: "chrome" }))
  .catch(() => chromium.launch({ executablePath: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" }));
const W = opt.desktop ? 600 : 390, H = opt.desktop ? 900 : 844;
for (const f of files) {
  const mine = { name: opt.name, handle: opt.handle, text: fs.readFileSync(f, "utf8").replace(/\s+$/, ""), image: opt.image && data(opt.image), avatar: opt.avatar && data(opt.avatar) };
  const html = `<!doctype html><meta charset="utf-8"><style>
  html,body{margin:0;background:#000;color:#e7e9ea;font:15px/20px -apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
  .bar{height:${opt.desktop ? 53 : 96}px;border-bottom:1px solid #2f3336;display:flex;align-items:flex-end;justify-content:center;gap:56px;padding-bottom:12px;box-sizing:border-box;color:#71767b;font-weight:700}
  .bar b{color:#e7e9ea;border-bottom:4px solid #1d9bf0;padding-bottom:8px;margin-bottom:-12px}
  .post{display:flex;gap:10px;padding:12px 16px;border-bottom:1px solid #2f3336}
  .av{width:40px;height:40px;border-radius:50%;background:#333639 center/cover;flex:none;display:flex;align-items:center;justify-content:center;color:#71767b;font-weight:700}
  .body{min-width:0;flex:1}.head{display:flex;gap:5px;white-space:nowrap;overflow:hidden}.head span{color:#71767b;overflow:hidden;text-overflow:ellipsis}
  .text{white-space:pre-wrap;overflow-wrap:anywhere}.media{display:block;width:100%;margin-top:10px;border-radius:16px;border:1px solid #2f3336}
  .act{display:flex;justify-content:space-between;max-width:320px;margin-top:10px}
  </style><div class="bar"><b>For you</b><span>Following</span></div>${post(neighbours[0])}${post(mine, true)}${neighbours.slice(1).map(n => post(n)).join("")}`;
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  await page.setContent(html); await page.waitForTimeout(150);
  const out = (opt.out && files.length === 1) ? opt.out : f.replace(/\.[^.]+$/, "") + ".feed.png";
  await page.screenshot({ path: out });
  const box = await page.locator(".mine").boundingBox(); const lines = await page.locator(".mine .text").evaluate(e => Math.round(e.getBoundingClientRect().height / 20));
  console.log(`${out}  ·  ${lines} lines of text, ${Math.round(box.height)}px tall (${Math.round(100 * box.height / H)}% of the screen)${box.y + box.height > H ? "  ·  runs off the first screen" : ""}`);
  await page.close();
}
await browser.close();
