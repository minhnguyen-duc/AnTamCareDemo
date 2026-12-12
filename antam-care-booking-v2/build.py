from pathlib import Path
import base64,json
p=Path(__file__).resolve().parent
assets={f.stem:'data:image/webp;base64,'+base64.b64encode(f.read_bytes()).decode() for f in (p/'assets').glob('*.webp')}
html=(p/'index.html').read_text(encoding='utf-8')
for file in ('style.css','admin.css'):
    css=(p/file).read_text(encoding='utf-8').replace("url('assets/hero.webp')",f"url('{assets['hero']}')")
    html=html.replace(f'<link rel="stylesheet" href="{file}">','<style>'+css+'</style>')
for file in ('app.js','admin.js','init.js'):
    js=(p/file).read_text(encoding='utf-8').replace('const asset=(name)=>`assets/${name}.webp`;',f'const ASSETS={json.dumps(assets)};\nconst asset=(name)=>ASSETS[name]||"";')
    html=html.replace(f'<script src="{file}"></script>','<script>'+js+'</script>')
(p/'AnTamCare-Booking-Management-Demo.html').write_text(html,encoding='utf-8')
