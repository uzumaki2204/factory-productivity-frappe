# Workflow quy tắc cho Agents
- Luôn chạy test/lint sau khi sửa code và báo cáo đầy đủ lệnh đã chạy + kết quả.
- Khi làm việc đa agent:
  - Agent Code chỉ sửa mã nguồn trong phạm vi được giao.
  - Agent Test chỉ thêm/chạy test và báo cáo lỗi kèm file/dòng liên quan.
  - Agent Fix chỉ sửa các lỗi được xác nhận từ test/log, không đổi hành vi ngoài phạm vi.
- Không chỉnh sửa file cấu hình môi trường hoặc secret nếu không được yêu cầu.