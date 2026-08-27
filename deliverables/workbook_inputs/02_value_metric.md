# Phần 2 — Value Metric và Decision Note

## 1. Trạng thái evidence được dùng để chấm

Điểm dưới đây phản ánh **AURA hôm nay**, không phản ánh roadmap mong muốn.

Evidence thiết kế/code đã có (`AURA-PROD-002`, `AURA-TECH-001`,
`AURA-CODE-001` đến `AURA-CODE-003`):

- Kiến trúc scheduled monitoring và agent workflow.
- Phân tier Advisory/Directive cùng HITL và timeout downgrade.
- Audit/correlation ID được thiết kế trong code và tài liệu.
- Năm test case manual được báo cáo PASS.
- Tài liệu `EVAL_EVIDENCES.md` ghi 458 automated tests pass.
- Bộ 7 scenario agent và security payload đã được định nghĩa.

Evidence chưa có hoặc chưa hoàn chỉnh:

- `eval/reports/eval_summary.md` chưa có kết quả thực nghiệm.
- Model backtest, lead time, agent task success và security summary còn TODO.
- Chưa có Pilot Report của một BQL thật.
- Chưa có bằng chứng nhân quả rằng cảnh báo AURA làm giảm thiệt hại.
- Chưa có quy trình refund/dispute cho Outcome.

Kết luận: năm manual test và unit test chứng minh một phần **correctness**, nhưng
không đủ chứng minh **Attribution** thương mại.

## 2. Chấm Attribution — 5 câu

Thang điểm: 1 = chưa chứng minh; 3 = có thiết kế/bằng chứng một phần; 5 = đo
được lặp lại bằng dữ liệu production hoặc pilot độc lập.

| # | Câu kiểm tra | Điểm | Bằng chứng và giới hạn |
|---|---|---:|---|
| A1 | Kết quả của một job có định nghĩa và đo được không? | 4 | Phần 1 đã định nghĩa completed job; trạng thái alert, approval và delivery có schema. Chưa có dashboard số liệu production. |
| A2 | Có log để nối input → quyết định → cảnh báo → người duyệt không? | 3 | Thiết kế có correlation ID, audit và approval state; chưa có bộ trace pilot được kiểm tra độc lập. |
| A3 | Có chứng minh kết quả cuối do AURA tạo ra không? | 1 | Chưa thể chứng minh AURA là nguyên nhân làm cư dân tránh thiệt hại; thời tiết, hành vi cư dân và BQL đều là biến ngoài. |
| A4 | Eval độc lập đã xác nhận chất lượng trên sự kiện thật chưa? | 1 | PRD yêu cầu ≥2 sự kiện thật nhưng báo cáo tổng hợp vẫn TODO. Năm manual case không thay thế đánh giá này. |
| A5 | Khi khách tranh chấp, AURA có thể tái hiện và bảo vệ billing outcome không? | 3 | Audit/approval design hỗ trợ tái hiện kỹ thuật, nhưng chưa có billing definition, refund rule và pilot evidence. |
| | **Tổng/Trung bình** | **12/25 = 2,4/5** | **Attribution thấp–trung bình** |

### Kết luận Attribution

AURA đo được workflow kỹ thuật tốt hơn đo được kết quả kinh doanh. Có thể tính
“job hoàn thành”, nhưng chưa thể tính tiền cho “thiệt hại được ngăn chặn” hoặc
“cư dân đã thay đổi hành vi nhờ AURA” mà không phát sinh tranh chấp.

## 3. Chấm Autonomy — 5 câu

| # | Câu kiểm tra | Điểm | Bằng chứng và giới hạn |
|---|---|---:|---|
| B1 | Hệ thống tự thu thập dữ liệu và kích hoạt giám sát không? | 4 | Scheduler 15 phút, Open-Meteo/MQTT và scoring pipeline hoạt động tự động; nguồn ngoài vẫn có thể lỗi. |
| B2 | Hệ thống tự phân loại rủi ro mà không cần người ở giữa không? | 4 | Nowcast/risk path dùng model và rule; LLM không sinh xác suất. Dữ liệu thiếu chuyển trạng thái an toàn. |
| B3 | Hệ thống tự tạo và giao đầu ra không? | 3 | Advisory tự động; Directive phải chờ BQL hoặc hạ cấp sau timeout. |
| B4 | Hệ thống tự xử lý lỗi và trường hợp biên không? | 4 | Có suppression, retry/fallback design, `INSUFFICIENT_DATA`, guardrail và timeout downgrade; cần evidence production. |
| B5 | Toàn bộ job có thể kết thúc mà không cần người không? | 2 | Không. Directive cố ý cần BQL có thẩm quyền; đây là giới hạn an toàn, không phải lỗi thiết kế. |
| | **Tổng/Trung bình** | **17/25 = 3,4/5** | **Autonomy trung bình** |

### Kết luận Autonomy

AURA có autonomy cao ở giám sát và Advisory nhưng thấp hơn ở hành động rủi ro.
Không được mô tả sản phẩm như agent tự vận hành end-to-end vì BQL vẫn là điểm
ra quyết định bắt buộc cho Directive.

## 4. Kết quả ma trận Attribution × Autonomy

```text
Attribution: 2,4/5 — thấp–trung bình
Autonomy:    3,4/5 — trung bình
Gợi ý ma trận: Usage là lựa chọn an toàn
Quyết định cuối: Hybrid, có Market Override được giải thích
```

Không chọn Outcome. Outcome yêu cầu attribution gần như tuyệt đối và định nghĩa
refund/dispute chặt; AURA hiện chưa đạt điều kiện này.

## 5. Đánh giá bốn Value Metric

| Metric | Mức phù hợp | Nhận định cho AURA |
|---|---|---|
| Seat | Thấp | Số nhân viên BQL không làm chi phí scoring tăng tương ứng; tính seat cho cư dân tạo rào cản adoption. |
| Usage kỹ thuật | Trung bình | Route/cycle phản ánh cost driver, nhưng bill theo 14.400 chu kỳ hoặc API call khó hiểu và tạo hóa đơn khó dự đoán. |
| Outcome | Chưa đủ điều kiện | Không quy được thiệt hại tránh được hoàn toàn cho AURA; chưa có eval/pilot/refund rule. |
| Hybrid | Cao nhất | Phí nền cover năng lực luôn bật, integration, audit và SLA; route-month cho phép doanh thu tăng cùng phạm vi/cost. |

## 6. Value Metric đã chốt

> **Hybrid: phí nền theo khu đô thị-tháng cộng phí theo tuyến giám sát-tháng
> vượt mức bao gồm.**

### Công thức packaging

```text
Hóa đơn tháng = Phí nền cho 1 khu đô thị-tháng
              + max(0, số tuyến active − số tuyến bao gồm)
                × phí mỗi tuyến giám sát-tháng
```

Giả thuyết packaging để đưa sang Phần 3:

- Phí nền bao gồm một khu triển khai, dashboard BQL, audit log, tích hợp
  Telegram/webhook, support/SLA cơ bản và tối đa 5 tuyến active.
- Tuyến thứ 6 trở đi tính theo `tuyến giám sát-tháng`.
- Chatbot cư dân có quota/fair-use trong phí nền; chưa tính overage riêng cho
  đến khi có log usage và Cost/Job ở Phần 3.
- Không tính phí theo số cảnh báo đã phát.
- Không tính phí theo số cư dân nhận cảnh báo trong giai đoạn MVP.

### Định nghĩa tuyến giám sát-tháng

Một tuyến được tính active trong tháng khi đã được cấu hình, có nguồn dữ liệu
được chấp nhận, được chạy giám sát theo lịch và có báo cáo SLA. Nếu AURA không
cung cấp dịch vụ cho tuyến đó trong toàn bộ tháng do lỗi của nhà cung cấp, phải
credit/prorate theo điều khoản pilot thay vì vẫn tính đủ.

## 7. Market Override

Ma trận gợi ý Usage vì Attribution chưa cao. AURA giữ phần Usage ở đơn vị
`tuyến giám sát-tháng`, nhưng thêm phí nền vì bốn lý do thị trường:

1. Hạ tầng, dashboard, audit, support và integration vẫn phát sinh trong tháng
   không có cảnh báo ngập.
2. BQL mua khả năng bao phủ liên tục cho một địa điểm, không mua API call.
3. Bill theo từng cảnh báo tạo doanh thu mùa vụ và có thể tạo động cơ phát quá
   nhiều alert.
4. Phí nền làm hóa đơn dự đoán được; route-month giữ doanh thu đi cùng phạm vi
   vận hành và cost driver.

## 8. Hai benchmark bắt buộc

Nguồn chi tiết và ngày kiểm tra nằm tại
`deliverables/evidence/benchmark_snapshot_2026-08-27.md`.

| Sản phẩm | Job tương tự | Metric/packaging | Giá công khai ngày 27/08/2026 | Link |
|---|---|---|---|---|
| Tomorrow.io Weather API | Theo dõi location/route và kích hoạt weather alert | Monitored location, weather alert, API/SLA | Free: 1 monitored location + 1 alert; Enterprise: contact for offer | https://www.tomorrow.io/weather-api/ |
| Everbridge 360 | Phát hiện critical event, điều phối và cảnh báo | Package theo people, locations, geographic areas và độ phức tạp | Custom pricing | https://www.everbridge.com/platform/critical-event-management/ |

Benchmark cho thấy thị trường gần AURA thu tiền theo coverage/phạm vi và gói
dịch vụ, không phải theo số “thiệt hại tránh được”.

## 9. Decision Note ba câu

> Tôi chọn **Hybrid: phí nền theo khu đô thị-tháng cộng phí theo tuyến giám
> sát-tháng vượt mức bao gồm**. Attribution hiện là 2,4/5 vì AURA có định
> nghĩa job và audit design nhưng chưa có eval sự kiện thật/pilot để chứng minh
> tác động nhân quả; Autonomy là 3,4/5 vì giám sát và Advisory tự động nhưng
> Directive vẫn bắt buộc BQL phê duyệt. Ma trận nghiêng về Usage, nhưng tôi
> dùng Market Override sang Hybrid vì BQL mua năng lực bao phủ luôn bật, chi
> phí nền vẫn tồn tại trong tháng không có sự kiện và hai benchmark gần nhất
> đều đóng gói theo địa điểm/phạm vi thay vì Outcome.

## 10. Nội dung điền vào `3_Value_Metric`

| Trường | Nội dung |
|---|---|
| Attribution score | 12/25; 2,4/5; thấp–trung bình |
| Autonomy score | 17/25; 3,4/5; trung bình |
| Model suggestion | Usage |
| Selected metric | Hybrid |
| Market override | Dùng bốn lý do tại §7 |
| Benchmark 1 | Tomorrow.io — URL, packaging và giá tại §8 |
| Benchmark 2 | Everbridge — URL, packaging và giá tại §8 |
| Decision Note | Dùng nguyên ba câu tại §9 |

## 11. Checkpoint Phần 2

- [x] Chấm theo trạng thái AURA hiện tại, không theo roadmap.
- [x] Không dùng kết quả đánh giá của sản phẩm khác làm Attribution cho AURA.
- [x] Giải thích được vì sao chưa bán Outcome.
- [x] Phí nền mua các quyền lợi cụ thể; không thu hai lần cho cùng usage.
- [x] Usage unit phản ánh phạm vi vận hành: tuyến giám sát-tháng.
- [x] Có đúng hai benchmark chính, URL, giá/packaging và ngày kiểm tra.
- [x] Có Market Override cụ thể.
- [x] Có Decision Note ba câu.
- [ ] Chốt số tuyến bao gồm và mức giá sau khi hoàn thành Cost/Job ở Phần 3.
- [ ] Xác minh willingness-to-pay với BQL trong pilot.
