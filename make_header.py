# Chạy: python make_header.py   (sau mỗi lần sửa index.html)
src = open('index.html', encoding='utf-8').read()
assert ')QN"' not in src
manifest = '{"name":"Quán Nhà","short_name":"Quán Nhà","start_url":"/","display":"standalone","background_color":"#0a1818","theme_color":"#0a1818","icons":[{"src":"/icon.svg","sizes":"any","type":"image/svg+xml"}]}'
icon = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#1f6b4f"/><path d="M18 24h24v14a10 10 0 0 1-10 10h-4a10 10 0 0 1-10-10zM42 27h4a5 5 0 0 1 0 10h-4" fill="none" stroke="#f7cb74" stroke-width="4" stroke-linecap="round"/></svg>'
def lit(name, text):
    return 'const char %s[] PROGMEM = R"QN(%s)QN";\n' % (name, text)
open('quannha_esp32/index_html.h', 'w', encoding='utf-8').write(lit('INDEX_HTML', src) + lit('MANIFEST', manifest) + lit('ICON', icon))
print('Đã tạo quannha_esp32/index_html.h')
