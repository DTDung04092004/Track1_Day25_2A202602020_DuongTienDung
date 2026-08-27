# Channel Benchmark Source Snapshot

**Ngày kiểm tra:** 27/08/2026

**Tỷ giá trình bày:** 26.000 VND/USD — quy ước của Lab, không phải tỷ giá giao
ngay.

## 1. CAC payback và LTV/CAC — Bessemer

Nguồn chính thức:
https://www.bvp.com/atlas/scaling-to-100-million

Ghi nhận dùng trong model:

| Phân khúc | CAC payback target |
|---|---:|
| SMB | <12 tháng |
| Mid-market | <18 tháng |
| Enterprise | <24 tháng |

Bessemer cũng khuyến nghị đầu tư acquisition khi `LTV/CAC ≥ 3×` và đo CAC
payback trên gross-margin-adjusted revenue. Trang được kiểm tra ngày
27/08/2026.

AURA dùng **18 tháng** vì buying motion là mid-market: BQL tổ chức mua, cần
Ops + IT + Procurement, cấu hình theo site và controlled pilot. Đây là phân
loại theo độ phức tạp motion; ACV $4.200 vẫn nằm ở đầu thấp. Model giữ thêm
kịch bản SMB 12 tháng để tránh việc chọn segment làm đẹp số.

## 2. Inside Sales ACV — Tomasz Tunguz

Nguồn:
https://tomtunguz.com/smallest-acv-to-justify-inside-sales-team/

Bài viết ngày 21/07/2016 dùng các giả định:

- AE quota $500.000/năm;
- fully-loaded AE cost $100.000/năm;
- 75% quota attainment trong bài toán capacity;
- nhiều startup ưu tiên ACV từ khoảng $3.000 trở lên vì velocity bền vững hơn.

Đây là **historical heuristic**, không phải benchmark chi phí nhân sự Việt Nam
năm 2026. AURA chỉ dùng công thức `quota / ACV / working days` để kiểm tra
velocity; không dùng $100.000 làm chi phí AE của AURA và không lấy kết quả này
làm lý do tuyển sales.

## 3. Funnel và cost per opportunity — ICONIQ 2026

Nguồn chính thức:
https://www.iconiq.com/growth/reports/state-of-go-to-market-2026

Landing page của báo cáo cho biết mẫu gồm hơn 150 lãnh đạo GTM B2B Software.
Trang cũng báo cáo conversion của free-trial/POC khoảng 50% trong 2026, trong
khi traditional SQL/demo khoảng 30–40%.

Các mức ở trang 22 của PDF được tài liệu Lab cung cấp và được dùng như
`LAB_TRANSCRIPTION_FROM_OFFICIAL_REPORT`:

| Segment | Cost/lead | Cost/opportunity |
|---|---:|---:|
| SMB | $500 | $6.300 |
| Mid-market | $600 | $8.000 |
| Enterprise | $800 | $11.200 |

Model AURA dùng $8.000/opportunity cho mid-market và win rate base 25% theo
bài Lab. Mức POC 50% chỉ là sensitivity; không được coi là win rate của AURA
trước khi có funnel thật.

## 4. Quy tắc sử dụng benchmark

- Benchmark rep-driven dùng để **loại trừ việc tuyển AE sớm**, không phải CAC
  đã đo của AURA.
- Actual CAC của AURA hiện chưa có vì chưa có paid customer được ghi nhận.
- Founder-led CAC $800 là `90_DAY_TARGET`, không phải historical result.
- Sau mỗi opportunity phải ghi giờ, cash expense, outcome và lý do mất deal;
  thay toàn bộ estimate bằng cohort thực sau 90 ngày.
