# An Tâm Care — Phase 01B · Booking Management Portal

## Trình diễn
Mở `AnTamCare-Booking-Management-Demo.html` bằng Chrome hoặc Edge. Tất cả CSS, JS và ảnh đã được nhúng; không cần npm, server, database hoặc Internet. Bấm `Cổng quản trị demo` ở dải thông báo trên website. Dùng cùng một tab để giữ dữ liệu trong bộ nhớ. `RUN-DEMO.bat` mở file trên Windows. `index.html` là phiên bản source nhiều file; `build.py` đóng gói standalone.

## Kịch bản xuyên suốt
1. Từ website chọn dịch vụ và gửi yêu cầu mẫu. Ví dụ người liên hệ Khách demo 99, điện thoại 0900000099, khu vực Cần Thơ, chọn đồng ý dùng dữ liệu mẫu.
2. Kiểm tra nội dung và gửi yêu cầu. Bấm `Xem yêu cầu trong Admin demo` từ màn hình hoàn tất. Mã yêu cầu và thông tin phải khớp.
3. Chọn tư vấn viên, lưu phân công, bắt đầu tư vấn. Ghi chú cuộc trao đổi mẫu.
4. Chuyển chờ xác nhận; nhập kết quả tư vấn. Xác nhận ngày giờ khi đã kiểm tra khả năng phục vụ và khách đồng ý (hai checkbox minh họa).
5. Xem lịch tuần; đổi lịch hoặc hủy với lý do; theo dõi nhật ký. Đóng yêu cầu đã xác nhận khi hoàn tất xử lý booking.
6. Mở danh sách, lọc, phân trang, xuất CSV; tạo yêu cầu thủ công; báo cáo theo nguồn; khôi phục dữ liệu mẫu ở Cấu hình nếu cần.

## Phạm vi và giới hạn
- Kế thừa 19 màn hình/trạng thái public từ bản trước; thêm 11 màn hình Admin và một fallback Admin. Header/Footer website và design system thương hiệu giữ nguyên; Admin dùng bố cục sidebar, bảng và card riêng.
- 12 booking mẫu, 3 tư vấn viên mẫu, 4 dịch vụ chia sẻ với website. Mọi dữ liệu chỉ tồn tại trong bộ nhớ tab; reload sẽ reset. File CSV chỉ được tạo khi bấm xuất. Không nhập thông tin thật.
- Danh mục dịch vụ và tư vấn viên là dữ liệu tham chiếu, chưa có CRUD danh mục; khách hàng là liên hệ tổng hợp theo số điện thoại mẫu. Chưa có hồ sơ bệnh nhân. Không xác thực, phân quyền, backend, database, đồng bộ nhiều tab, SMS/Zalo, thanh toán, báo giá/hợp đồng hay phân ca chăm sóc viên. Không kiểm tra năng lực cung ứng thực tế hoặc xung đột lịch; checkbox xác nhận mô phỏng xác minh thủ công. Đóng yêu cầu là hoàn tất xử lý booking, không chứng minh hoàn thành chăm sóc y tế.
- Website và Admin đều có nội dung demo. Tên và logo An Tâm Care chưa phải thương hiệu chính thức. Ảnh concept chỉ dùng trình diễn; các nhãn và nội dung cần chủ đầu tư duyệt trước triển khai.

## Kiểm thử
`TEST-REPORT.txt` ghi kết quả Chromium/Playwright với HTML trong bộ nhớ; không phải nghiệm thu production. Chưa kiểm thử mở file trực tiếp từ OS, Safari/Edge hoặc backend. `test_demo.py` có thể chạy lại nếu máy có Python, Playwright và Chromium (đường dẫn Chromium cần điều chỉnh theo OS). `previews/` chứa ảnh chụp trực tiếp từ HTML. `SCREEN-INVENTORY.csv` là danh mục screen. `references/` là concept gốc public.
