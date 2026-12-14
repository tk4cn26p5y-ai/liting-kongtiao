# 一键发布：把主页 HTML 同步成 site/index.html，连同图标、manifest、sw.js 整目录发布
$ErrorActionPreference = 'Stop'
$root = 'C:\Users\Administrator\Doubao\chats\2026-12-14\new-chat'
$site = Join-Path $root 'site'
New-Item -ItemType Directory -Force -Path $site | Out-Null

foreach ($f in @('manifest.json','icon-192.png','icon-512.png','icon-512-maskable.png','apple-touch-icon.png','sw.js')) {
  Copy-Item -LiteralPath (Join-Path $root $f) -Destination $site -Force
}
Copy-Item -LiteralPath (Join-Path $root '空调记账.html') -Destination (Join-Path $site 'index.html') -Force

Set-Location -LiteralPath $site
lark-cli apps +deploy --dir . --app-id app_17kyz7uux5a
