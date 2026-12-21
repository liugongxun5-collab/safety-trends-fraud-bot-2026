import markdown,re
md=open('directions/fraud-bot.md',encoding='utf-8').read()
body=markdown.markdown(md,extensions=['tables','fenced_code'])
tags={'事实':'f','待核':'p','推测':'s','假设':'a'}
for k,c in tags.items():
    body=body.replace(f'<strong>[{k}]</strong>',f'<span class="t {c}">{k}</span>')
    body=body.replace(f'[{k}]',f'<span class="t {c}">{k}</span>')
body=re.sub(r'(?<!["=])(https?://[^\s<）)]+)',lambda m:f'<a href="{m.group(1)}" target="_blank" rel="noopener">{m.group(1)}</a>' ,body)
# undo double-linking inside existing href attributes
body=re.sub(r'href="<a href="([^"]+)"[^>]*>[^<]*</a>"',r'href="\1"',body)
css="""body{font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Noto Sans SC",sans-serif;max-width:980px;margin:0 auto;padding:24px 20px 60px;color:#1f2328;line-height:1.7;background:#fbfbfa}
h2{border-bottom:2px solid #c2410c;padding-bottom:6px}h3{margin-top:2em;color:#9a3412}h4{color:#444}
table{border-collapse:collapse;width:100%;margin:12px 0;font-size:14px;background:#fff}th,td{border:1px solid #ddd;padding:7px 9px;vertical-align:top;text-align:left}th{background:#fff4ec}
blockquote{border-left:4px solid #c2410c;margin:0;padding:6px 14px;background:#fff7f0;color:#555}
pre{background:#1f2328;color:#f6f8fa;padding:14px;overflow-x:auto;font-size:13px;border-radius:6px}
code{background:#f0f0f0;padding:1px 4px;border-radius:3px}pre code{background:none}
a{color:#0969da;word-break:break-all}.t{display:inline-block;font-size:12px;padding:0 6px;border-radius:4px;margin:0 2px;font-weight:600;white-space:nowrap}
.f{background:#dcfce7;color:#166534}.p{background:#fef3c7;color:#92400e}.s{background:#e0e7ff;color:#3730a3}.a{background:#fce7f3;color:#9d174d}
@media(prefers-color-scheme:dark){body{background:#0d1117;color:#e6edf3}table{background:#161b22}th{background:#2a1a10}td,th{border-color:#30363d}blockquote{background:#1c140f;color:#bbb}code{background:#262c36}h3{color:#fb923c}a{color:#58a6ff}}"""
html=f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Fraud 与 Bot 行业：产业链与对抗（深度版 2026-12 · v4）</title><style>{css}</style></head><body>{body}</body></html>"""
open('index.html','w',encoding='utf-8').write(html)
print(len(html), html.count('href='))
