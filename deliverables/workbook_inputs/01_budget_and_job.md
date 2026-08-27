# Phần 1 — Ngân sách khách hàng và định nghĩa Job

## 1. Phạm vi quyết định

| Trường | Quyết định |
|---|---|
| Sản phẩm | AURA — AI-powered Urban Weather Risk Awareness Agent |
| Phạm vi MVP | Cảnh báo rủi ro ngập trên 5–8 tuyến ra/vào một khu đô thị; web và Telegram; hai vai trò Cư dân và BQL |
| Khách hàng trả tiền | Chủ đầu tư hoặc đơn vị quản lý vận hành khu đô thị |
| Người dùng chính | Nhân viên BQL trực vận hành; cư dân là người hưởng lợi và người dùng thứ cấp |
| Economic buyer | Giám đốc vận hành/Giám đốc BQL hoặc người chịu ngân sách an toàn và vận hành khu đô thị |
| Người đồng phê duyệt | Procurement, IT/Information Security và bộ phận pháp chế/an toàn khi áp dụng thực tế |
| Budget line chính | Ngân sách vận hành và an toàn cư dân |
| Budget line phụ | Chuyển đổi số vận hành hoặc phần mềm, chỉ dùng nếu khách không có ngân sách vận hành riêng |

### Căn cứ từ sản phẩm

- PRD xác định vấn đề của cư dân là thiếu thông tin theo tuyến để quyết định
  thời điểm di chuyển; vấn đề của BQL là chưa chuyển được dữ liệu thời tiết
  thành hành động vận hành có thứ tự ưu tiên.
- AURA phân biệt với bản đồ ngập hiện tại bằng khả năng dự báo sớm, xác định
  đối tượng bị ảnh hưởng và đề xuất việc BQL cần làm.
- Directive không được phát tự động: BQL có quyền phê duyệt, từ chối hoặc để
  hệ thống hạ cấp sau timeout. Vì vậy BQL vừa là người vận hành vừa là bên chịu
  trách nhiệm nghiệp vụ.

Evidence ID:

- `AURA-PROD-001`: vai trò, problem statement và mục tiêu theo tuyến.
- `AURA-TECH-001`: architecture, HITL, audit và vận hành.
- `AURA-MVP-001`: phạm vi 5–8 tuyến, web và Telegram.

Định nghĩa và giới hạn của từng ID nằm trong
[`../evidence/aura_evidence_register.md`](../evidence/aura_evidence_register.md).

## 2. Hai phiên bản định vị

### Phiên bản A — đóng gói như công cụ

> AURA là nền tảng AI giám sát thời tiết và cảnh báo ngập theo tuyến cho khu
> đô thị.

| Câu hỏi | Trả lời |
|---|---|
| Khách xếp vào đâu? | Phần mềm/chuyển đổi số |
| Ai ký? | IT hoặc lãnh đạo phụ trách chuyển đổi số, sau đó qua Procurement |
| Rủi ro | Bị so sánh với dashboard thời tiết, bản đồ ngập và các công cụ cảnh báo đang có |

### Phiên bản B — đóng gói như công việc vận hành

> AURA giúp BQL phát hiện rủi ro ngập theo tuyến sớm 30–60 phút và chuyển dữ
> liệu thời tiết thành cảnh báo cùng kế hoạch ứng phó có kiểm soát trước giờ
> cư dân di chuyển.

| Câu hỏi | Trả lời |
|---|---|
| Khách xếp vào đâu? | Vận hành, an toàn cư dân và quản lý rủi ro |
| Ai ký? | Giám đốc vận hành/Giám đốc BQL; IT, Procurement và an toàn thông tin đồng thẩm định |
| So sánh kinh tế | Thời gian trực, xử lý cảnh báo thủ công, phản ứng chậm và thiệt hại vận hành có thể tránh |

## 3. Quyết định định vị

**Chọn phiên bản B.**

Lý do: giá trị phân biệt của AURA không nằm ở việc cung cấp thêm một dashboard
AI mà ở việc biến dữ liệu thời tiết thành quyết định vận hành theo tuyến. Cách
đóng gói này đặt sản phẩm vào ngân sách vận hành/an toàn, nơi khách có thể so
sánh chi phí AURA với quy trình trực thủ công và chi phí phản ứng chậm. Phần
mềm vẫn là phương thức giao hàng, không phải giá trị cuối cùng được bán.

### Câu định vị dùng trong bài nộp

> AURA giúp ban quản lý khu đô thị phát hiện rủi ro ngập theo tuyến sớm 30–60
> phút và chuyển dữ liệu thời tiết thành cảnh báo cùng kế hoạch ứng phó có kiểm
> soát trước giờ cư dân di chuyển.

### Điều chưa được tuyên bố như sự thật

Mốc 30–60 phút là mục tiêu sản phẩm trong PRD, chưa phải kết quả pilot đã được
chứng minh. Trong One-Pager, mốc này phải được ghi là **target** cho đến khi
Eval/Pilot Report cung cấp số đo thực tế.

## 4. Định nghĩa một Job

### Định nghĩa chính thức

> **Một job là một ca giám sát rủi ro cho một tuyến trong chu kỳ 15 phút được
> xử lý hoàn tất:** dữ liệu đầu vào còn hiệu lực, AURA phân loại được mức rủi
> ro, và hệ thống ghi nhận trạng thái không cần cảnh báo hoặc tạo/giao đúng
> Advisory hay Directive theo chính sách. Ca thiếu dữ liệu, lỗi xử lý, vi phạm
> guardrail hoặc không giao được cảnh báo bắt buộc không được tính là hoàn
> thành.

### Quy tắc đếm

| Tình huống | Attempted job | Completed job | Lý do |
|---|---:|---:|---|
| Dữ liệu hợp lệ, mức `none`, trạng thái được ghi nhận | 1 | 1 | Hệ thống đã hoàn thành việc giám sát và ra quyết định không cảnh báo |
| Advisory hợp lệ được tạo và giao đúng kênh | 1 | 1 | Workflow hoàn tất tự động |
| Directive được BQL phê duyệt rồi giao | 1 | 1 | Workflow hoàn tất với HITL đúng thiết kế |
| Directive hết hạn, hạ cấp đúng chính sách và Advisory được giao | 1 | 1 | Kết thúc an toàn theo timeout policy |
| Dữ liệu stale/missing, trả `INSUFFICIENT_DATA` | 1 | 0 | Không hoàn thành việc đánh giá rủi ro |
| Alert bị suppress vì trùng lặp nhưng trạng thái đã được đánh giá đúng | 1 | 1 | Suppression là kết quả vận hành hợp lệ, không phải lỗi |
| API/model lỗi sau toàn bộ retry | 1 | 0 | Không hoàn thành job |
| Cảnh báo cần giao nhưng dispatcher thất bại | 1 | 0 | Giá trị chưa đến được người dùng |
| Output vi phạm guardrail và fallback cũng không hợp lệ | 1 | 0 | Không đạt tiêu chuẩn an toàn |

### Công thức khối lượng

Với chu kỳ 15 phút:

```text
Attempted jobs/tháng = Số tuyến × 96 chu kỳ/ngày × Số ngày vận hành
Completed jobs/tháng = Attempted jobs − failed/incomplete jobs
Completion rate      = Completed jobs ÷ Attempted jobs
```

Ví dụ quy mô, **chưa phải số cuối để nộp**:

```text
5 tuyến × 96 × 30 ngày = 14.400 attempted jobs/tháng
```

Số completed chỉ được điền sau khi lấy dữ liệu log hoặc chạy replay. Không
được mặc định completion rate bằng 100%.

### Quan hệ với đơn vị thương mại

Job 15 phút là đơn vị đo chi phí và độ tin cậy nội bộ. Đơn vị khách hàng dễ
mua hơn sẽ được đánh giá ở Phần 2; giả thuyết hiện tại là gộp các chu kỳ này
thành `tuyến giám sát-tháng`, kết hợp với phí nền theo khu đô thị.

## 5. Nội dung điền vào workbook

Khi có file Excel, điền vào `1_Cost_Job`:

| Khu vực | Nội dung |
|---|---|
| S1 — Job definition | Dùng nguyên định nghĩa chính thức tại §4 |
| S2 — Attempted jobs | `số tuyến × 96 × số ngày` |
| S2 — Completion/containment | Lấy từ log/replay; chưa có thì ghi rõ là estimate và nguồn giả định |
| Ghi chú mô hình | Chu kỳ `INSUFFICIENT_DATA` và delivery failure không được tính completed |

## 6. Checkpoint Phần 1

- [x] Câu định vị nói công việc vận hành được cải thiện, không chỉ nói công nghệ.
- [x] Nêu rõ khách hàng trả tiền, người dùng và economic buyer.
- [x] Chọn một budget line chính.
- [x] Job có giá trị vận hành, đếm được và có điều kiện hoàn thành rõ ràng.
- [x] Phân biệt attempted với completed job.
- [x] Không dùng kết quả đánh giá của sản phẩm khác làm evidence cho AURA.
- [ ] Xác nhận buyer và budget line qua phỏng vấn BQL thực tế.
- [ ] Đo completion rate từ log/replay trước khi hoàn thành Cost/Job.

## 7. Câu hỏi cần xác minh ở buổi phỏng vấn đầu tiên

1. Ai đang chịu trách nhiệm ra quyết định cảnh báo và ai ký ngân sách cho quy
   trình đó?
2. Chi phí hiện tại gồm bao nhiêu giờ trực, bao nhiêu người và công cụ nào?
3. Khách gọi khoản chi này là vận hành, an toàn, quản lý rủi ro hay phần mềm?
4. Một ca giám sát được khách coi là hoàn thành ở thời điểm nào?
5. BQL chấp nhận tối đa bao nhiêu phút dữ liệu cũ và bao nhiêu phút chờ duyệt?
