# Ngày 1 — Bài Tập & Phản Ánh
## Nền Tảng LLM API | Phiếu Thực Hành

**Thời lượng:** 1:30 giờ  
**Cấu trúc:** Lập trình cốt lõi (60 phút) → Bài tập mở rộng (30 phút)

---

## Phần 1 — Lập Trình Cốt Lõi (0:00–1:00)

Chạy các ví dụ trong Google Colab tại: https://colab.research.google.com/drive/172zCiXpLr1FEXMRCAbmZoqTrKiSkUERm?usp=sharing

Triển khai tất cả TODO trong `template.py`. Chạy `pytest tests/` để kiểm tra tiến độ.

**Điểm kiểm tra:** Sau khi hoàn thành 4 nhiệm vụ, chạy:
```bash
python template.py
```
Bạn sẽ thấy output so sánh phản hồi của GPT-4o và GPT-4o-mini.

---

## Phần 2 — Bài Tập Mở Rộng (1:00–1:30)

### Bài tập 2.1 — Độ Nhạy Của Temperature
Gọi `call_openai` với các giá trị temperature 0.0, 0.5, 1.0 và 1.5 sử dụng prompt **"Hãy kể cho tôi một sự thật thú vị về Việt Nam."**

============================================================                                                    
Temperature: 0.0
Latency: 3.95s
Một sự thật thú vị về Việt Nam là đất nước này có một hệ thống hang động lớn nhất thế giới, đó là hang Sơn Đoòng. Hang Sơn Đoòng nằm trong Vườn quốc gia Phong Nha-Kẻ Bàng, tỉnh Quảng Bình. Hang động này được phát hiện vào năm 1991 bởi một người dân địa phương tên là Hồ Khanh, nhưng mãi đến năm 2009 mới được công bố rộng rãi sau khi một đoàn thám hiểm người Anh tiến hành khảo sát. Hang Sơn Đoòng có kích thước khổng lồ, với chiều dài khoảng 9 km, chiều cao có nơi lên đến 200 mét và rộng 150 mét. Bên trong hang có cả một hệ sinh thái riêng biệt, với rừng cây, sông ngầm và các loài động thực vật độc đáo.

============================================================
Temperature: 0.5
Latency: 4.06s
Một sự thật thú vị về Việt Nam là đất nước này có một trong những hệ thống hang động lớn nhất thế giới, đó là hang Sơn Đoòng. Hang Sơn Đoòng nằm trong Vườn quốc gia Phong Nha-Kẻ Bàng, tỉnh Quảng Bình. Được phát hiện vào năm 1991 và chính thức công nhận vào năm 2009, hang Sơn Đoòng có kích thước khổng lồ với chiều cao có thể chứa một tòa nhà chọc trời 40 tầng và chiều rộng đủ để chứa một chiếc máy bay Boeing 747. Bên trong hang còn có cả rừng rậm và hệ sinh thái riêng biệt, tạo nên một cảnh quan thiên nhiên kỳ vĩ và độc đáo.

============================================================
Temperature: 1.0
Latency: 3.73s
Một sự thật thú vị về Việt Nam là quốc gia này là quê hương của cây cà phê Robusta, và là nước xuất khẩu cà phê lớn thứ hai trên thế giới, chỉ sau Brazil. Cà phê là một phần quan trọng của văn hóa Việt Nam, và bạn có thể dễ dàng bắt gặp các quán cà phê ở khắp mọi nơi, từ các thành phố lớn đến các vùng quê. Đặc biệt, cà phê trứng là một loại thức uống độc đáo của Việt Nam, được làm từ cà phê, lòng đỏ trứng gà, sữa đặc và đường, tạo nên một hương vị béo ngậy và thơm ngon.

============================================================
Temperature: 1.5
Latency: 2.93s
Một sự thật thú vị về Việt Nam là nước này có hang động tự nhiên lớn nhất thế giới, đó là hang Sơn Đoòng. Hang này nằm ở vườn quốc gia Phong Nha - Kẻ Bàng, tỉnh Quảng Bình. Được khám phá vào năm 2009, hang Sơn Đoòng có một hệ sinh thái riêng biệt, với rừng mưa nhiệt đới bên trong và cả sông ngầm. Chiều cao của hang đủ để chứa một tòa nhà chọc trời 40 tầng, tạo nên một khung cảnh hùng vĩ và ấn tượng. Hang động này đã thu hút rất nhiều du khách và các nhà khoa học đến thăm quan và nghiên cứu.

**Bạn nhận thấy quy luật gì qua bốn phản hồi?** (2–3 câu)
> Khi temperature thấp như 0.0 và 0.5, câu trả lời ổn định hơn, khá giống nhau về nội dung, cách diễn đạt và mức độ an toàn. Khi tăng lên 1.0 và 1.5, phản hồi đa dạng và sáng tạo hơn, thay đổi chủ đề rõ hơn, nhưng cũng dễ xuất hiện chi tiết kém nhất quán hoặc kém chính xác hơn. Nói ngắn gọn, temperature càng cao thì mô hình càng dễ rời khỏi câu trả lời mình mong muốn, còn càng thấp thì càng đều và dễ kiểm soát.

**Bạn sẽ đặt temperature bao nhiêu cho chatbot hỗ trợ khách hàng, và tại sao?**
> Tôi sẽ đặt temperature khoảng 0.2 đến 0.3. Mức này giúp chatbot trả lời ổn định, rõ ràng và nhất quán hơn, đồng thời giảm nguy cơ trả lời lan man hoặc bịa thêm thông tin, điều rất quan trọng trong bối cảnh hỗ trợ khách hàng.

---

### Bài tập 2.2 — Đánh Đổi Chi Phí
Xem xét kịch bản: 10.000 người dùng hoạt động mỗi ngày, mỗi người thực hiện 3 lần gọi API, mỗi lần trung bình ~350 token.

**Ước tính xem GPT-4o đắt hơn GPT-4o-mini bao nhiêu lần cho workload này:**

Dựa trên đơn giá trong file bài tập, GPT-4o có chi phí $0.010 cho mỗi 1.000 output tokens,
còn GPT-4o-mini là $0.0006 cho mỗi 1.000 output tokens.

Với 10.000 người dùng hoạt động mỗi ngày, mỗi người thực hiện 3 lần gọi API, mỗi lần trung bình 350 token:
- Tổng số calls/ngày = 10,000 x 3 = 30,000
- Tổng số token/ngày = 30,000 x 350 = 10,500,000 tokens

Chi phí ước tính mỗi ngày:
- GPT-4o = 10,500,000 / 1,000 x 0.010 = $105.00/ngày
- GPT-4o-mini = 10,500,000 / 1,000 x 0.0006 = $6.30/ngày

Vì vậy, GPT-4o đắt hơn khoảng 16.7 lần so với GPT-4o-mini cho workload này.

**Mô tả một trường hợp mà chi phí cao hơn của GPT-4o là xứng đáng, và một trường hợp GPT-4o-mini là lựa chọn tốt hơn:**
> Một trường hợp mà chi phí cao hơn của GPT-4o là xứng đáng là khi hệ thống cần chất lượng phản hồi cao, khả năng suy luận tốt và độ chính xác lớn, ví dụ như trợ lý xử lý các câu hỏi phức tạp của khách hàng hoặc phân tích nội dung quan trọng.

> Ngược lại, GPT-4o-mini là lựa chọn tốt hơn cho các tác vụ đơn giản, số lượng lớn và cần tối ưu chi phí,
ví dụ như chatbot FAQ, phân loại câu hỏi, tóm tắt ngắn hoặc trả lời các truy vấn lặp lại.

---

### Bài tập 2.3 — Trải Nghiệm Người Dùng với Streaming
**Streaming quan trọng nhất trong trường hợp nào, và khi nào thì non-streaming lại phù hợp hơn?** (1 đoạn văn)
> Streaming quan trọng nhất trong các ứng dụng chatbot hoặc trợ lý AI, nơi người dùng mong muốn thấy phản hồi ngay lập tức và có thể đọc câu trả lời dần trong khi hệ thống vẫn đang tạo nội dung. Điều này đặc biệt hữu ích với các câu trả lời dài vì giúp giảm cảm giác chờ đợi. Trong khi đó, non-streaming phù hợp hơn với các tác vụ ngắn hoặc xử lý nền như phân loại, trích xuất dữ liệu và các trường hợp cần nhận toàn bộ kết quả hoàn chỉnh trong một lần.


## Danh Sách Kiểm Tra Nộp Bài
- [ ] Tất cả tests pass: `pytest tests/ -v`
- [ ] `call_openai` đã triển khai và kiểm thử
- [ ] `call_openai_mini` đã triển khai và kiểm thử
- [ ] `compare_models` đã triển khai và kiểm thử
- [ ] `streaming_chatbot` đã triển khai và kiểm thử
- [ ] `retry_with_backoff` đã triển khai và kiểm thử
- [ ] `batch_compare` đã triển khai và kiểm thử
- [ ] `format_comparison_table` đã triển khai và kiểm thử
- [ ] `exercises.md` đã điền đầy đủ
- [ ] Sao chép bài làm vào folder `solution` và đặt tên theo quy định 
