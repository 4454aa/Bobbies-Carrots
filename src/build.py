from pathlib import Path
import base64,json
p=Path(__file__).resolve().parent
assets={f.stem:'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in sorted((p/'assets').glob('*.png'))}
levels=json.loads((p/'levels.json').read_text(encoding='utf-8'))
# Prevent script termination in editable level strings.
js=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
s=(p/'template.html').read_text(encoding='utf-8').replace('__CORE__',(p/'core.js').read_text(encoding='utf-8')).replace('__LEVELS__',js(levels)).replace('__ASSETS__',js(assets)).replace('__TILES__',assets['tileset'])
(p.parent/'index.html').write_text(s,encoding='utf-8')
