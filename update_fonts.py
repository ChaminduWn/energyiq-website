import os

filepath = r"d:\website\index.html"
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace(
    '<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">',
    '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Roboto+Mono:wght@400;500&display=swap" rel="stylesheet">'
)
content = content.replace("'DM Sans', sans-serif", "'Inter', sans-serif")
content = content.replace("'Syne', sans-serif", "'Inter', sans-serif")
content = content.replace("'JetBrains Mono', monospace", "'Roboto Mono', monospace")
content = content.replace("'JetBrains Mono',monospace", "'Roboto Mono', monospace")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print('Fonts replaced successfully')
