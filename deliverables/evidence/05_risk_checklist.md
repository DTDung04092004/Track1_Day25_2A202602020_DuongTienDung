# AURA Procurement & Risk Checklist

**Evidence ID:** `RISK-001`

**Owner:** Dương Tiến Dũng

**Deadline bản reviewable:** 11/10/2026

**Trạng thái:** `DRAFT` — nội dung dưới đây phân biệt control đã có với control
cần hoàn thiện; không được gửi cho khách như security certification.

## 1. Ba câu hỏi có thể giết deal

### 1.1 AURA có hallucinate hoặc phát cảnh báo sai không?

**Câu trả lời hiện có.** Xác suất rủi ro không do LLM tự suy đoán; alert path
dùng dữ liệu/tool và rule, có `INSUFFICIENT_DATA`, guardrail và audit. Advisory
có thể tự phát; Directive bắt buộc BQL phê duyệt hoặc hạ cấp theo timeout.
Evidence: `AURA-PROD-002`, `AURA-TECH-001`, `AURA-CODE-003`.

**Khoảng trống.** Chưa có Eval Results đo completion, false alert, lead time và
approval bypass trên replay/pilot.

**Control cần giao:** chạy `EVAL-PLAN-001` trước 26/09/2026; không bán Outcome
hoặc hứa accuracy khi chưa có report.

### 1.2 Dữ liệu khách có bị dùng để train model không?

Theo tài liệu OpenAI API kiểm tra ngày 27/08/2026, dữ liệu gửi qua API không
được dùng để train/cải thiện model trừ khi khách chủ động opt in. Tuy nhiên,
abuse-monitoring logs mặc định có thể chứa prompt/response và được giữ tới 30
ngày; Zero Data Retention/Modified Abuse Monitoring cần được phê duyệt và cấu
hình riêng.

Nguồn chính thức:
https://developers.openai.com/api/docs/guides/your-data

**Control AURA phải hoàn thiện trước pilot:**

- dùng API project riêng; xác nhận không opt in data sharing;
- không gửi tên, số điện thoại hoặc nội dung không cần thiết vào prompt;
- pseudonymize Telegram/user ID trước LLM call;
- lập data-flow diagram và vendor list;
- ghi rõ retention mặc định, khả năng ZDR và giới hạn trong hợp đồng;
- chụp configuration evidence, không chỉ trích policy của vendor.

Trạng thái: `DRAFT_CONTROL`; deadline 11/10/2026.

### 1.3 Nếu AURA ngừng hoạt động, dữ liệu khách ở đâu?

**Cam kết dự kiến, chưa phải control đã triển khai:**

- khách được export route config, alert history, approval/audit log và ground
  truth ở CSV/JSON;
- khóa API/integration bị revoke khi kết thúc hợp đồng;
- production data xóa trong 30 ngày sau yêu cầu/chấm dứt;
- backup hết vòng đời trong tối đa 90 ngày;
- cung cấp deletion confirmation bằng văn bản;
- quy trình manual fallback của BQL được ghi trong exit runbook.

Trạng thái: `DRAFT_CONTROL`; cần test export/delete và duyệt điều khoản trước
11/10/2026.

## 2. Checklist Procurement mở rộng

| # | Câu hỏi | Evidence thỏa đáng | Trạng thái | Owner/deadline |
|---|---|---|---|---|
| 1 | AI sai thì ai chịu trách nhiệm? | Alert tiers, approval RACI, incident/escalation SLA | Partial — workflow có, RACI/SLA draft | Dương · 11/10/2026 |
| 2 | Accuracy/completion là bao nhiêu? | Eval report có dataset, mẫu số, CI và failure cases | Missing | Dương · 26/09/2026 |
| 3 | Dữ liệu có dùng train không? | Vendor policy + project config screenshot + contract wording | Partial | Dương · 11/10/2026 |
| 4 | Dữ liệu nào rời hệ thống? | Data-flow diagram theo field/vendor/retention | Missing | Dương · 11/10/2026 |
| 5 | Có dữ liệu cá nhân nào? | Data inventory, minimization và pseudonymization test | Draft | Dương · 11/10/2026 |
| 6 | Ai truy cập dữ liệu? | Role matrix, least privilege, access-log sample | Partial design | Dương · 11/10/2026 |
| 7 | Mã hóa và secret management? | TLS/storage/secret config evidence; rotation procedure | Missing evidence | Dương · 11/10/2026 |
| 8 | Incident được xử lý thế nào? | Severity matrix, contact, notification timeline, tabletop record | Draft | Dương · 11/10/2026 |
| 9 | Vendor hoặc AURA ngừng dịch vụ? | Export/delete test và fallback runbook | Missing | Dương · 11/10/2026 |
| 10 | Có chứng nhận bảo mật không? | Thành thật nêu chưa có; cung cấp minimum controls và remediation plan | No certification | Dương · trước Procurement review |

## 3. Minimum viable Evidence Pack trước Procurement

- Eval Results đã chạy và ký tên reviewer;
- data-flow diagram + subprocessor list;
- project configuration snapshot cho data sharing/retention;
- access-control và secret-management evidence;
- incident-response one-page + contact;
- export/delete test record;
- Pilot Report có incident và limitation, không chỉ có success rate.

SOC 2 chưa có không được che giấu. AURA phải trình bày control thực có, phạm vi
pilot hẹp, điều khoản dữ liệu rõ và remediation timeline thay vì dùng ngôn ngữ
chứng nhận mơ hồ.
