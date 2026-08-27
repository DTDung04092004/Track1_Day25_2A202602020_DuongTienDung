# Value Metric Benchmark Snapshot

**Ngày kiểm tra:** 27/08/2026

**Người kiểm tra:** Dương Tiến Dũng

**Mục đích:** Benchmark Value Metric cho AURA; không dùng các mức giá này làm
giá API trong Cost/Job.

Giá và packaging có thể thay đổi. Trước khi nộp bản cuối, phải mở lại từng URL
và cập nhật ngày nếu nội dung đã thay đổi.

## Benchmark 1 — Tomorrow.io Weather API

| Trường | Ghi nhận từ nguồn chính thức |
|---|---|
| Loại sản phẩm | Weather monitoring, weather alerts, events API và weather-on-routes |
| Job gần AURA | Theo dõi một địa điểm/tuyến và kích hoạt cảnh báo theo điều kiện thời tiết |
| Value Metric quan sát được | Monitored location, weather-based alert và năng lực API/SLA |
| Giá công khai | Free plan: miễn phí, gồm 1 automatically monitored location và 1 weather-based alert |
| Enterprise | Liên hệ để nhận offer; có custom monitored locations, custom alerts, weather on routes và custom SLA |
| Link nguồn | https://www.tomorrow.io/weather-api/ |
| Ngày truy cập | 27/08/2026 |

### Điều học được cho AURA

Đơn vị mở rộng của một sản phẩm theo dõi thời tiết không nhất thiết là seat.
Tomorrow.io gắn packaging với địa điểm được giám sát và cảnh báo, là hai yếu tố
gần hơn với cost driver của AURA so với số người đăng nhập dashboard.

### Giới hạn benchmark

Tomorrow.io chủ yếu bán weather intelligence/API, còn AURA thêm risk model,
quy trình BQL, HITL, audit và truyền thông cho cư dân. Vì Enterprise không công
bố số tiền cụ thể, benchmark này chỉ chứng minh đơn vị đóng gói, không dùng để
neo trực tiếp mức giá AURA.

## Benchmark 2 — Everbridge 360 Critical Event Management

| Trường | Ghi nhận từ nguồn chính thức |
|---|---|
| Loại sản phẩm | Critical Event Management: phát hiện rủi ro, điều phối phản ứng, cảnh báo đa kênh và báo cáo sau sự kiện |
| Job gần AURA | Chuyển tín hiệu rủi ro thành cảnh báo và hành động vận hành có kiểm soát |
| Value Metric quan sát được | Custom package theo số người, locations và geographic areas cần bao phủ |
| Giá công khai | Custom pricing; không có một mức USD cố định trên trang công khai |
| Packaging | Core, Professional và Enterprise theo độ phức tạp vận hành và phạm vi triển khai |
| Hỗ trợ | Trang chính thức nêu 24/7 support nằm trong pricing |
| Link nguồn | https://www.everbridge.com/platform/critical-event-management/ |
| Ngày truy cập | 27/08/2026 |

### Điều học được cho AURA

Trong critical-event management, phạm vi người và địa lý được bảo vệ là cơ sở
báo giá thực tế hơn số alert đã phát. Điều này hỗ trợ cách đóng gói AURA theo
khu đô thị và tuyến giám sát, sau đó điều chỉnh theo phạm vi/SLA.

### Giới hạn benchmark

Everbridge phục vụ tổ chức lớn, nhiều loại sự kiện và nhiều kênh hơn AURA. Giá
custom không phải bằng chứng rằng AURA có thể áp một ACV enterprise tương tự;
giá AURA vẫn phải đi từ Cost/Job và willingness-to-pay của BQL.

## Đối chứng — mô hình Seat

SafetyCulture công bố Free $0/seat/tháng, Premium $24/seat/tháng và Enterprise
custom tại https://safetyculture.com/pricing/. Đây là ví dụ mô hình vận hành
theo seat, nhưng không được chọn làm benchmark chính vì AURA có cost driver là
địa điểm/tuyến và chu kỳ giám sát, không phải số nhân viên BQL.

## Kết luận benchmark

Hai sản phẩm gần nhất đều cung cấp bằng chứng rằng phạm vi theo dõi, địa điểm,
cảnh báo, geography và SLA là các trục packaging hợp lý. Không có benchmark
nào cung cấp bằng chứng để AURA bán theo “thiệt hại tránh được” hoặc “sự cố
được ngăn chặn”; vì vậy Outcome pricing chưa được hỗ trợ.
