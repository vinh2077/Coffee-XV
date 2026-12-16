# Chạy: python make_header.py   (sau mỗi lần sửa index.html)
src = open('index.html', encoding='utf-8').read()
assert ')QN"' not in src
open('quannha_esp32/index_html.h', 'w', encoding='utf-8').write('const char INDEX_HTML[] PROGMEM = R"QN(' + src + ')QN";\n')
print('Đã tạo quannha_esp32/index_html.h')
