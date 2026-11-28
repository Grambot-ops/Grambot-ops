#!/usr/bin/env bash
# Rebuild readme.html from ../README.md using GitHub's Markdown API.
set -euo pipefail
cd "$(dirname "$0")"
rm -rf assets && cp -r ../assets .
body=$(jq -n --rawfile t ../README.md '{text:$t, mode:"markdown", context:"Grambot-ops/Grambot-ops"}' | gh api markdown --input -)
cat > readme.html <<HTML
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Grambot-ops profile preview</title>
<link id="md" rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.8.1/github-markdown.min.css">
<style>
  :root { --bg:#ffffff; --fg:#1f2328; --muted:#59636e; --border:#d1d9e0; }
  @media (prefers-color-scheme: dark) { :root:not(.light) { --bg:#0d1117; --fg:#f0f6fc; --muted:#9198a1; --border:#3d444d; } }
  :root.dark { --bg:#0d1117; --fg:#f0f6fc; --muted:#9198a1; --border:#3d444d; }
  * { box-sizing: border-box; }
  body { margin:0; background:var(--bg); color:var(--fg); font:14px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif; }
  .bar { display:flex; gap:8px; align-items:center; padding:10px max(16px,3vw); border-bottom:1px solid var(--border); color:var(--muted); font-size:13px; }
  .bar button { background:transparent; color:var(--fg); border:1px solid var(--border); border-radius:6px; padding:4px 10px; cursor:pointer; font:inherit; }
  .bar button[aria-pressed="true"] { background:var(--border); }
  .page { max-width:1280px; margin:0 auto; padding:32px max(16px,3vw); display:grid; grid-template-columns:296px minmax(0,1fr); gap:24px; }
  @media (max-width: 860px) { .page { grid-template-columns:minmax(0,1fr); } }
  .side img { width:100%; max-width:296px; border-radius:50%; border:1px solid var(--border); }
  .side h1 { margin:16px 0 0; font-size:24px; line-height:1.25; }
  .side .login { color:var(--muted); font-size:20px; font-weight:300; }
  .side p { margin:12px 0; }
  .side .meta { color:var(--muted); display:grid; gap:4px; }
  .side a { color:inherit; }
  .box { border:1px solid var(--border); border-radius:6px; padding:24px; min-width:0; }
  .box .path { font-size:12px; color:var(--muted); margin-bottom:16px; font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace; }
  .markdown-body { background:transparent; }
</style>
</head>
<body>
<div class="bar">Theme:
  <button data-t="system" aria-pressed="true">System</button>
  <button data-t="light" aria-pressed="false">Light</button>
  <button data-t="dark" aria-pressed="false">Dark</button>
  <span>Local preview, rendered by GitHub's own Markdown API</span>
</div>
<div class="page">
  <aside class="side">
    <img src="https://github.com/Grambot-ops.png?size=460" alt="">
    <h1>Maximus Mukiza</h1>
    <div class="login">Grambot-ops</div>
    <p>DevSecOps &amp; AI Infrastructure Engineer · MSc Cybersecurity student</p>
    <div class="meta"><span>Belgium</span><a href="https://mmt-labs.be">https://mmt-labs.be</a></div>
  </aside>
  <main class="box">
    <div class="path">Grambot-ops / README.md</div>
    <article class="markdown-body">
$body
    </article>
  </main>
</div>
<script>
  // GitHub's <themed-picture> script unwraps the auto-link around images in a <picture>; do the same here.
  document.querySelectorAll("picture > a > img").forEach(img => { const a = img.parentElement; a.parentElement.replaceChild(img, a); });
  const base = "https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.8.1/";
  const files = { system: "github-markdown.min.css", light: "github-markdown-light.min.css", dark: "github-markdown-dark.min.css" };
  const media = { system: "(prefers-color-scheme: dark)", light: "not all", dark: "all" };
  document.querySelectorAll(".bar button").forEach(b => b.addEventListener("click", () => {
    const t = b.dataset.t;
    document.getElementById("md").href = base + files[t];
    document.documentElement.className = t === "system" ? "" : t;
    document.querySelectorAll("picture source[media]").forEach(s => s.media = media[t]);
    document.querySelectorAll(".bar button").forEach(x => x.setAttribute("aria-pressed", String(x === b)));
  }));
</script>
</body>
</html>
HTML
echo "built readme.html"
