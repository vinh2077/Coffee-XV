# Quán Nhà: app quản lý quán cà phê chạy trên Wi-Fi nhà

ESP32 nối vào Wi-Fi nhà, chứa luôn app và dữ liệu. Chỉ điện thoại cùng Wi-Fi **và** nhập đúng mật khẩu app mới dùng được, đăng nhập hay thêm món.

## Nạp cho ESP32 (Arduino IDE 2.x)
1. Mở `quannha_esp32/quannha_esp32.ino`, chọn board **DOIT ESP32 DEVKIT V1** và cổng COM.
2. Sửa 3 dòng đầu: tên Wi-Fi nhà (2.4GHz), mật khẩu Wi-Fi nhà, mật khẩu app.
3. Bấm Upload, mở Serial Monitor (115200) để xem địa chỉ IP.

## Dùng
1. Điện thoại nối cùng Wi-Fi nhà. Mở Chrome, vào địa chỉ IP trong Serial Monitor (ví dụ `http://192.168.1.50`) rồi đăng nhập.
2. Vào trang quản trị router, **gán IP cố định** (DHCP reservation) cho ESP32 để địa chỉ không đổi.
3. Menu ⋮ của Chrome, chọn **Thêm vào màn hình chính** để có biểu tượng như app.

## Sửa app
Sửa `index.html`, chạy `python make_header.py`, rồi nạp lại ESP32. Mở `index.html` trực tiếp từ máy tính để xem thử (dữ liệu thử lưu trên trình duyệt).

## Lưu ý
- Không dùng được GitHub Pages: trang HTTPS bị trình duyệt chặn khi gọi vào ESP32 (HTTP).
- Đừng đưa mật khẩu thật lên repository công khai. Để repository **private**.
- Không mở cổng (port forwarding) cho ESP32 ra Internet.
- Mọi máy trong Wi-Fi nhà đều thấy được trang đăng nhập, nên mật khẩu app phải mạnh. Mạng khách (guest) của router thường bị chặn nên dùng mạng chính.
- Bàn và thực đơn ghi ra flash mỗi 10 giây, mất điện đột ngột có thể mất vài giây gần nhất. Hóa đơn ghi ngay. Flash chứa được vài nghìn hóa đơn, nên xuất CSV định kỳ.
