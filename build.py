from pathlib import Path

p = Path(__file__).resolve().parent
html = (p / 'shell.html').read_text(encoding='utf-8')
for marker, source in [('/*ENGINE*/', 'engine.js'), ('/*UI*/', 'ui.js')]:
    if html.count(marker) != 1:
        raise ValueError(f'Expected exactly one {marker} placeholder')
    script = (p / source).read_text(encoding='utf-8')
    if '</script' in script.lower():
        raise ValueError(f'{source} contains a closing script tag; escape it before embedding')
    html = html.replace(marker, script)
(p / 'index.html').write_text(html, encoding='utf-8')
print('Built index.html — self-contained, no runtime dependencies.')
