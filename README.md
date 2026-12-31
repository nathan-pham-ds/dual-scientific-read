# Dual Scientific Reader

Bộ công cụ đọc bài báo khoa học bằng AI, do **Lin Xiao Nhật** xây dựng và chia sẻ miễn phí.

Bạn đưa cho AI một bài báo (PDF) và gõ một câu. AI trả lại **một trang HTML tự chứa**: bên trái là
báo cáo, bên phải là chính bài báo, và **bấm vào một ý trong báo cáo thì bài báo tự cuộn tới và tô
sáng đúng đoạn đã dựng nên ý đó**. Không ý nào được phép đứng một mình mà không chỉ được nguồn.

Hai chức năng:

| Gõ câu này | Bạn nhận được |
|---|---|
| `fast read bài này` | Đọc nhanh: TL;DR, vấn đề và cách tiếp cận, kết quả chính kèm số liệu, độ mạnh bằng chứng, điểm mới, hạn chế (cả hạn chế tác giả nêu lẫn hạn chế người đọc tự thấy), kết luận nên ĐỌC KỸ / ĐỌC LƯỚT / BỎ QUA, 3 bài liên quan nên đọc |
| `deep dive phần phương pháp` | Đào sâu một phần: Phương pháp thành sơ đồ từng bước đủ thông số để lặp lại, Kết quả thành bảng/biểu đồ mỗi phát hiện một thẻ, nhận xét nằm trong mục thu gọn |

## Cách dùng

1. Tải về và **giải nén** (Gemini không đọc được nội dung bên trong file zip, đã thử thật).
2. Mở một cuộc trò chuyện mới với Claude, ChatGPT hoặc Gemini.
3. **Đính kèm 3 file**: `README-DOC-BAI-BAO.md` + `template-dual-read.html` + file PDF bài báo của bạn.
4. Gõ `fast read bài này` (hoặc `deep dive phần phương pháp`).
5. AI trả về một file `.html`. Nếu nó không tạo được file, nó sẽ in cả khối code — bạn dán vào một
   file đặt tên `bao-cao.html` rồi mở bằng trình duyệt.

Trang chạy hoàn toàn ngoại tuyến: không CDN, không font ngoài, mở bằng nháy đúp là xong.

## Các file

| File | Việc của nó |
|---|---|
| `README-DOC-BAI-BAO.md` | **Toàn bộ hướng dẫn cho AI.** Tự đủ: quy trình từng bước, hơn 30 quy tắc bắt buộc, cách dựng trang, các phương án dự phòng |
| `template-dual-read.html` | Khung trang đọc song song + bộ máy tô sáng (không cần mạng) |
| `checklist-tu-kiem.md` | Bảng tự kiểm AI phải chạy trước khi trả lời |
| `kiem-tra-anchor.py` | Trình kiểm: anchor có thật trên đúng trang chưa, mọi con số có nằm trong vùng tô sáng của chính nó chưa (chỉ cần Python, không cần thư viện) |
| `vi-du-that-fast-read.html` | **Ví dụ thật**: một bản đọc nhanh hoàn chỉnh trên bài báo thật, đã qua ba vòng phản biện độc lập |
| `vi-du-bao-cao.html` | Ví dụ tối giản trên một bài giả định, để xem cấu trúc |
| `dual-scientific-reader.zip` | Cả 6 file trên, đóng gói sẵn |

## Vì sao lại cần nhiều quy tắc đến vậy

Bộ quy tắc này không viết sẵn từ đầu. Nó là kết quả của ba vòng “người làm – người phản biện” trên
một bài báo thật: mỗi lỗi mà người phản biện bắt được đều được chuyển thành **một quy tắc chung
trong hướng dẫn**, rồi quy trình được chạy lại từ đầu bởi một tác nhân mới chỉ có bộ công cụ và bài
báo, không được xem bản cũ. Vài ví dụ về loại lỗi đã thành quy tắc:

- viết tắt chỉ được mở rộng theo đúng định nghĩa của bài (một lần `Car` bị đoán nhầm thành carvacrol
  trong khi bài định nghĩa là carbenicillin);
- mọi xếp hạng (“yếu tố ảnh hưởng mạnh nhất”) phải tính lại từ chính bảng số, không lấy theo câu chữ;
- mọi khoảng/xu hướng lấy từ phần chữ phải soi lại vào hình, tại từng điểm được vẽ;
- điều kiện nào xuất hiện ở nhiều hình/bảng thì phải đối chiếu các giá trị với nhau;
- cột đánh dấu “ns” không được mô tả bằng động từ chỉ tác dụng;
- mỗi thông số được gọi là “tối ưu” phải kiểm xem bài có thật sự khảo sát nó không;
- chỉ số trên bị pdftotext làm phẳng (`107` ↔ `10⁷`) phải khôi phục;
- và: **không được đánh mất phát hiện của bản trước**.

## Giới hạn, nói thẳng

- Trình kiểm chỉ chứng minh một con số **không vắng mặt** trong đoạn được tô sáng — nó không chứng
  minh con số đúng nguồn, càng không chứng minh đoạn đó **đỡ được** nhận định. Trang báo cáo bắt
  buộc phải tự ghi câu này.
- AI không chạy được code thì thực tế chỉ tới được mức báo cáo Markdown có số trang và câu trích;
  hướng dẫn có phần “kiểm tay 6 bước” cho trường hợp đó.
- Khung bên phải hiển thị **văn bản** bài báo theo từng trang, không phải ảnh trang PDF: hình và
  bảng gốc không hiện. Mọi giá trị đọc từ hình phải ghi rõ là ước lượng.
- Đã thử thật: ChatGPT và Gemini đều viết được trang hai cột có tô sáng; Gemini mặc định kéo
  Tailwind từ mạng nên hướng dẫn bắt mọi CSS/JS phải nằm trong file. Việc hai AI đó có tự trích được
  text **theo từng trang đúng thứ tự** từ PDF đính kèm hay không thì chưa kiểm được hết.

## Ghi công

Ví dụ thật (`vi-du-that-fast-read.html`) chứa toàn văn một bài báo mở:
Wu L, Liu B, Yao J, Li S. *Optimization of Extraction Process and Antioxidant and Antibacterial
Activities of Total Phenolics from Thalictrum baicalense Turcz.* **Pathogens** 2026, 15, 1088.
DOI [10.3390/pathogens15101088](https://doi.org/10.3390/pathogens15101088) — giấy phép
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), được phép chia sẻ lại khi ghi nguồn.

Phần còn lại của bộ công cụ: **Lin Xiao Nhật** · [fb.com/LinXiaoNhat](https://www.facebook.com/LinXiaoNhat). Kho này chưa chọn giấy phép — nếu muốn người khác
dùng lại và sửa đổi hợp pháp, hãy thêm một file `LICENSE` (ví dụ MIT hoặc CC BY 4.0).

Có ý tưởng muốn tự động hóa công việc của bạn bằng AI? Nhắn cho Nhật qua [fb.com/LinXiaoNhat](https://www.facebook.com/LinXiaoNhat).
