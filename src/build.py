"""把 ffmpeg.wasm 核心嵌入模板，產生單一 HTML 檔。"""
import base64, gzip, json, sys
tpl_path, core_dir, out_path = sys.argv[1:4]
tpl = open(tpl_path, encoding='utf-8').read()
js = open(f'{core_dir}/dist/umd/ffmpeg-core.js', encoding='utf-8').read()
version = json.load(open(f'{core_dir}/package.json'))['version']
for bad in ('</script', '<!--', '<script'):
    assert bad not in js.lower(), f'core js contains {bad}'
wasm = base64.b64encode(gzip.compress(open(f'{core_dir}/dist/umd/ffmpeg-core.wasm', 'rb').read(), 9, mtime=0)).decode()
for key in ('@@FFCORE_JS@@', '@@FFCORE_WASM@@', '@@FFCORE_VERSION@@'):
    assert tpl.count(key) == 1, key
html = tpl.replace('@@FFCORE_VERSION@@', version).replace('@@FFCORE_WASM@@', wasm).replace('@@FFCORE_JS@@', js)
open(out_path, 'w', encoding='utf-8').write(html)
print(f'{out_path}: {len(html.encode()) / 1048576:.1f} MB (ffmpeg.wasm {version})')
