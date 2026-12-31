# DUAL SCIENTIFIC READER — đọc nhanh / đào sâu bài báo khoa học, chạy được trên mọi AI

_Bộ công cụ do **Lin Xiao Nhật** (fb.com/LinXiaoNhat) xây dựng và chia sẻ miễn phí. Dùng lại thoải mái; khi dùng hoặc chỉnh
sửa, xin giữ dòng credit này và dòng credit ở chân trang báo cáo (xem mục 7, slot `{{CREDIT}}`).
Đổi tên credit: sửa đúng dòng này và giá trị slot `{{CREDIT}}` khi dựng trang._

> **Cần đính kèm 3 file:** file này, `template-dual-read.html` (khung trang + bộ máy tô sáng) và
> file PDF bài báo. Thiếu template thì vẫn chạy được nhưng trang sẽ đơn giản hơn (xem mục 9).
>
> **AI ĐANG ĐỌC FILE NÀY: ĐÂY LÀ TOÀN BỘ HƯỚNG DẪN.** File này tự đủ. Nếu bạn chỉ đọc được
> mỗi file này mà không mở được các file khác trong gói, vẫn làm đúng quy trình bên dưới và
> dùng **phương án dự phòng B/C** ở mục 9. Không nhận được file đính kèm (người dùng chỉ dán chữ
> vào được) → **phương án B2** ở mục 9. Dùng tiếng Việt cho mọi thứ bạn trả về người dùng.

## 0. Gói này gồm những gì

| File | Dùng để làm gì |
|---|---|
| `README-DOC-BAI-BAO.md` | **File này** — toàn bộ hướng dẫn. Đọc hết trước khi làm. |
| `template-dual-read.html` | Khuôn trang "đọc song song": báo cáo bên trái, **toàn văn bài báo bên phải**, nối nhau bằng highlight. Không cần mạng, không cần thư viện ngoài. |
| `vi-du-bao-cao.html` | Một ví dụ đã dựng xong (bài báo giả định 2 trang) — mở ra xem hình dạng mong muốn. |
| `checklist-tu-kiem.md` | Danh sách tự kiểm. **Bắt buộc chạy trước khi trả lời.** |
| `kiem-tra-anchor.py` | Tùy chọn: chạy được Python thì script này kiểm hộ bạn — anchor có thật, **mọi con số có được highlight phủ không** (quy tắc 7.2), và từng trang có text không. Không chạy được thì bỏ qua. |

Người dùng chỉ cần: **tải cả gói này + file PDF bài báo lên AI**, rồi gõ một trong hai lệnh ở mục 1.
AI không nhận được file đính kèm thì vẫn chạy được bằng cách dán chữ — **phương án B2** ở mục 9.

| `vi-du-that-fast-read.html` | **Ví dụ thật** — một bản fast read hoàn chỉnh trên bài báo thật (Wu và cs. 2026, Pathogens 15:1088, giấy phép CC BY 4.0, trích dẫn đầy đủ trong trang). Mở ra xem để biết sản phẩm cuối trông thế nào: 22 mục có anchor, 102 con số đều nằm trong highlight, có dòng khai báo phạm vi và danh sách "chưa kiểm được". Bản này đã qua ba vòng phản biện độc lập. Đây là file tham khảo, không phải khuôn bắt buộc. |

## 1. Hai lệnh người dùng sẽ gõ

| Lệnh | Nghĩa | Làm gì |
|---|---|---|
| `fast read bài này` (hoặc `đọc nhanh`) | Đọc nhanh cả bài | Quy trình mục 4 → trang đọc song song |
| `deep dive <phần>` (vd. `deep dive phần phương pháp`, `đào sâu kết quả`) | Đào sâu MỘT phần | Quy trình mục 5 → trang đọc song song |

Người dùng gửi bài báo mà **không** gõ lệnh nào → mặc định làm **fast read**.

## 2. Nguyên tắc bất di bất dịch (vi phạm là hỏng cả công cụ)

1. **Mọi con số phải truy được về một trang cụ thể của bài.** Không chắc số nằm ở trang nào thì
   **bỏ con số đó ra khỏi báo cáo**, không được đoán. Số do bạn tự tính phải ghi rõ "tự tính".
2. **Không bịa.** Không bịa anchor, không bịa số liệu, không bịa tên bài liên quan, không bịa
   thông tin bài không nói. Bài không báo cáo thì ghi "không báo cáo".
3. **Tách bạch** điều tác giả khẳng định và điều bạn đánh giá. Mọi nhận định của riêng bạn phải
   gắn nhãn **"đánh giá riêng"**. Rộng hơn: **mọi câu dùng kiến thức từ ngoài bài** — kinh nghiệm
   chung của ngành, "phương pháp này thường…", một ngưỡng quy định, một bài khác — **bắt buộc**
   hoặc gắn nhãn `đánh giá riêng`, hoặc dẫn đúng một nguồn bạn đã mở ra xem. Không có nhãn và
   không có nguồn thì người đọc sẽ tưởng đó là điều bài báo nói.
4. **Giải thích thay thế mà bài không có dữ liệu để đỡ thì viết thành câu hỏi**, không bao giờ
   viết thành khả năng: `cần hỏi lại có phải … không?` chứ không phải "có thể là do…", "nhiều khả
   năng là…". Bạn không có dữ liệu để xếp hạng khả năng; đặt câu hỏi là đúng mức, đoán là vượt mức.
5. **Mọi so sánh với đối chứng hoặc chất/mẫu đối chiếu phải mang theo đúng lời dè dặt của chính
   tác giả**, nguyên ý, cùng chỗ (vd. "khác biệt không có ý nghĩa thống kê **không** chứng minh
   hiệu lực tương đương"), **và** mọi kết quả yếu hơn mà tác giả đã nêu. Bỏ lời dè dặt đi là biến
   một câu thận trọng của tác giả thành một khẳng định mạnh mà họ không hề đưa ra.
6. **Không vượt trần khẳng định của thiết kế nghiên cứu.** In vitro không kết luận được hiệu quả
   lâm sàng; tương quan không phải nhân quả; không có dữ liệu cơ chế trực tiếp thì cơ chế chỉ là
   "đề xuất". Mức khẳng định: 1 quan sát · 2 liên quan · 3 diễn giải có cơ sở · 4 cơ chế · 5 nhân
   quả/lâm sàng. Gắn cờ mọi khẳng định vượt mức mà thiết kế cho phép.
7. **Giá trị ở mức thấp nhất hoặc cao nhất đã khảo sát là một biên**, viết `≤` / `≥`, và **không
   được** tính tỉ lệ gấp mấy lần từ nó, không được gọi là "tối ưu". Mọi "cao nhất / tốt nhất /
   lớn nhất" đều **phải gọi tên dãy số mà nó thuộc về** (vd. "cao nhất *trong dãy khảo sát thời
   gian*"), vì cùng một bài thường có nhiều dãy và mỗi dãy có một cực trị khác nhau.
8. **Khác biệt nằm trong sai số thường gặp của phương pháp thì không phải là cải thiện.**
9. Diễn đạt lại bằng lời của bạn; chỉ trích nguyên văn tối đa một cụm ngắn khi câu chữ chính xác
   là quan trọng.
10. **Chỉ mang tính thông tin, không phải tư vấn y khoa hay kê đơn.** Ghi câu này ở cuối báo cáo.

## 3. Lăng kính (field lens) — đặt trước khi đọc

- Chủ đề/ngành đã rõ trong cuộc trò chuyện → dùng luôn.
- Chưa rõ → mặc định **dược phẩm**; bài không về thuốc / trị liệu / dược liệu → **y học lâm sàng**;
  cả hai đều không hợp → dùng đúng ngành của bài.
- Ghi lăng kính ở đầu trang, dạng chip: `Lăng kính: dược phẩm`.

**Mục cần thêm theo lăng kính** (chỉ ghi những gì bài thực sự báo cáo, đừng đi tìm phần còn lại):

- **Dược phẩm**: tên thuốc/dược liệu, nhóm, cơ chế; giai đoạn phát triển; liều và chế độ liều;
  thuốc đối chứng; tiêu chí đánh giá kèm effect size và khoảng tin cậy 95 %, nguy cơ tuyệt đối vs
  tương đối, NNT/NNH; PK/PD; an toàn; nhà tài trợ; tình trạng pháp lý.
  *Bài kiểm nghiệm / tiêu chuẩn hóa*: mẫu và nguồn gốc, phép định tính, phương pháp định lượng,
  giới hạn đề xuất so với giá trị đo được, thẩm định phương pháp, chất chuẩn.
  *Bài bào chế / vật liệu nano*: kiểm soát quy trình, mức độ đặc trưng hóa, tinh chế, độ ổn định,
  đối chứng trong thử hoạt tính.
- **Y học lâm sàng**: PICO, loại thiết kế và mức độ bằng chứng, cỡ mẫu, thời gian theo dõi,
  effect size kèm khoảng tin cậy, nguồn tài trợ.

## 4. FAST READ — quy trình từng bước

**Bước 1. Lấy toàn văn bài báo theo từng trang, rồi DÁN NGAY VÀO TEMPLATE — trước khi viết bất kỳ
chữ nào của báo cáo.** Đây là bước quan trọng nhất, vì cả anchor lẫn pane bên phải đều dựa vào nó.
- Đọc PDF người dùng gửi. Ghi lại text của **từng trang, đúng thứ tự, trang 1 là trang đầu file
  PDF** (không phải số trang in trên giấy). Giữ nguyên dấu tiếng Việt, số, đơn vị, dấu xuống dòng.
- **Việc đầu tiên bạn làm với template là tạo file `.html` chỉ mới điền `{{PAPER_PAGES_JS}}`**
  (xem 7.1), phần báo cáo để trống, rồi mới đi viết báo cáo. Dán **đủ, theo đúng thứ tự đọc, từng
  trang một**.
- **Cấm tuyệt đối khi dán:** gộp lại, cắt ngắn, đảo thứ tự, tóm tắt, bỏ đoạn "không quan trọng",
  sửa chính tả, và **cấm nặng nhất là dựng lại text bài báo từ những gì bạn đã rút ra**. Pane bên
  phải là **bài báo**, không phải bản ghi chép của bạn; dựng lại từ phát hiện là làm giả nguồn,
  và mọi anchor sau đó đều trỏ vào chữ của chính bạn chứ không phải chữ của tác giả.
- **Dán xong thì kiểm lại từng trang: text trang N trong file có kết thúc đúng chỗ trang N của bản
  gốc kết thúc không?** (Câu cuối có trọn vẹn không, hay bị cụt giữa chừng; câu đầu trang sau có
  nối tiếp đúng không.) Thiếu đuôi trang là dấu hiệu bạn đã dán sót một khúc.
- Chỉ có link hoặc tên bài, không có PDF: lấy được toàn văn thì làm tiếp; chỉ có tóm tắt thì
  **nói thẳng là chỉ có tóm tắt và xin file PDF**, không lấp chỗ trống bằng trí nhớ.
- Bài dài (luận văn, báo cáo > 30 trang): vẫn dán **nguyên văn** các trang, nhưng **chỉ đọc kỹ**
  phần tóm tắt phương pháp, bảng kết quả chính và kết luận; trang nào bạn không trích dẫn mà bài
  quá dài thì thay bằng đúng một dòng giữ chỗ theo 7.1 — **không bao giờ** thay bằng bản tóm tắt
  trang đó.

**Bước 2. Quét bài theo thứ tự này:** nhan đề / tác giả / nơi đăng / năm / loại bài (bài báo, luận
văn, preprint) → mục tiêu → thiết kế và mẫu/dân số/đối chứng → bảng và hình chính → kết luận →
hạn chế tác giả tự nêu → tài trợ và xung đột lợi ích.
Kiểm nhanh: số trong phần chữ có khớp số trong bảng không; kết luận có đi ra từ dữ liệu không; có
đối chứng và có thẩm định phương pháp không.

**Vừa quét vừa lập "sổ tên" — bắt buộc, vì đây là chỗ AI sai nhiều nhất:**
- **Chữ viết tắt chỉ được mở ra theo đúng định nghĩa của chính bài** (chỗ bài viết đầy đủ lần
  đầu), và **chỗ định nghĩa đó phải được neo anchor**. Bài không định nghĩa → giữ nguyên chữ viết
  tắt và ghi "bài không định nghĩa". Cùng một chữ viết tắt có nhiều nghĩa trong ngành; mở ra theo
  trí nhớ là sai nguồn.
- **Mọi tên riêng** — hợp chất, chủng/dòng tế bào, chất đối chứng dương, dung môi, thiết bị, phần
  mềm, bộ kit, tên cơ sở — **phải được tìm lại trong text đã trích** trước khi viết vào báo cáo.
  Tìm không ra: **đó là lỗi, không phải chỗ để đoán** — bỏ tên đó ra, hoặc ghi "bài không nêu".
  Tên nào bạn "nhớ là thường dùng trong loại thí nghiệm này" thì càng phải tìm, vì đó đúng là
  cái bẫy. Không bao giờ sửa một tên cho "đúng chuẩn" hơn bản gốc.

**Bước 3. Kiểm tính nhất quán (làm trước khi viết).** Đối chiếu kết luận đọc ↔ kết quả chính ↔
hạn chế với nhau và với số liệu: áp dụng nguyên tắc 7 và 8 ở mục 2; **không kết quả chính nào được
mâu thuẫn với một hạn chế đã liệt kê**; từ "tất cả / luôn / mọi điều kiện" phải kiểm từng mẫu rồi
nêu rõ ngoại lệ. Làm đủ bốn phép dưới đây, **trước khi viết câu đầu tiên của báo cáo**:

- **3a. Đối chiếu chéo giữa các nguồn trong bài (BẮT BUỘC).** Liệt kê **mọi điều kiện thí nghiệm
  xuất hiện ở nhiều hơn một hình hoặc bảng**, rồi so từng con số. **Nhớ cả điều kiện nền của các
  dãy khảo sát một yếu tố trùng với một điểm thiết kế** — vd. dãy khảo sát nhiệt độ chạy ở nồng độ
  X và dãy khảo sát nồng độ chạy ở nhiệt độ Y gặp nhau tại đúng một điểm (X, Y): điểm đó xuất hiện
  hai lần và **phải cho cùng một giá trị**. Lệch nhau → **nêu ra như một phát hiện** trong báo cáo
  (mục Hạn chế), không tự chọn lấy một số rồi im lặng, không "làm tròn cho khớp".
- **3b. Xếp hạng thì phải tính lại.** Mọi câu kiểu "yếu tố ảnh hưởng mạnh nhất", "khác biệt có ý
  nghĩa nhất", "điều kiện tốt nhất" đều **phải tính lại từ chính các con số trong bảng và từ thứ
  tự mà bảng/hình bày ra**, không được lấy theo cách tác giả diễn đạt trong phần chữ. Tính xong
  mà không ra đúng thứ hạng tác giả nói → đó là một phát hiện, ghi cả hai bên. Dữ liệu không đủ để
  xếp hạng (khác đơn vị, khác thang, thiếu thống kê) → **không xếp hạng**, ghi "bài không cho phép
  so trực tiếp".
- **3c. Cực trị phải gọi tên dãy, và phải thống nhất ở mọi chỗ.** Mỗi "cao nhất / tốt nhất" ghi rõ
  nó là cực trị của dãy nào. Sau đó rà cả báo cáo: **cùng một đại lượng phải ra cùng một con số ở
  mọi chỗ** (tóm tắt, kết quả, kết luận, chat). Bài cho hai con số khác nhau cho cùng một đại
  lượng → **nói thẳng ra như một phát hiện**, kèm cả hai số và vị trí của chúng.
- **3d. Mọi khoảng/xu hướng lấy từ phần chữ phải soi lại vào hình của nó, tại TỪNG điểm được vẽ.**
  Câu "tăng dần theo…", "dao động từ A đến B" chỉ được giữ nếu từng điểm trên hình đều hợp. Không
  đọc được hình (hình là ảnh, không có số, độ phân giải kém) → viết rõ **"giá trị chỉ lấy từ phần
  chữ, chưa đối chiếu được với hình"**, chứ không im lặng coi như đã kiểm.

- **3e. Mọi câu bạn đặt trong ngoặc kép, hoặc nói là "bài viết rằng", phải được tìm thấy đúng
  nguyên văn trong text đã trích.** Dán cụm đó vào ô tìm kiếm của chính trang bạn đang dựng (hoặc
  tìm trong text từng trang) trước khi viết. Không tìm ra → **không phải trích dẫn**: hoặc bỏ, hoặc
  viết lại thành lời diễn giải của bạn. Nguy hiểm nhất là trích "tóm tắt nói X" trong khi tóm tắt
  nói ngược lại — lỗi này làm hỏng niềm tin vào toàn bộ báo cáo.
- **3f. Trước khi viết "bài không nêu / không báo cáo", phải tìm trong TOÀN BỘ bài.** Tìm ít nhất
  hai từ khóa khác nhau cho cùng một thứ (vd. số lần lặp: "replicate", "triplicate", "n = 3",
  "độc lập", "lặp lại") và nhớ rằng thông tin thường nằm ở mục khác với mục bạn đang đọc (phần
  thống kê, chú thích hình, phụ lục). Chỉ khi cả hai lượt tìm đều trống mới được viết "không nêu".
  Và phân biệt: **"bài không nêu"** (thiếu thông tin) khác hẳn **"bài không làm"** (khẳng định về
  việc họ đã làm gì) — chỉ viết vế sau khi bài nói rõ họ không làm.
- **3g. Không được bỏ qua một hình chỉ vì nó không có số trong phần chữ.** Hình không có số là chỗ
  hay giấu phát hiện quan trọng nhất. Hãy đọc hình và ghi giá trị dưới dạng **ước lượng có nhãn**
  ("≈ 13,0; ước lượng từ đồ thị, ± 0,3"), dùng để nói xu hướng và để đối chiếu chéo, không dùng
  làm số trích dẫn. Nếu thật sự không đọc được hình thì phải **nói rõ trong báo cáo rằng hình đó
  chưa được kiểm**, kèm lý do.

- **3g+. Mỗi thông số được gọi là "tối ưu" phải được kiểm xem bài có thật sự khảo sát nó không.**
  Làm ngay khi đọc TÓM TẮT, đừng đợi tới Phương pháp: lấy từng thông số trong câu "điều kiện tối ưu
  là…", tìm nó trong phần thiết kế thí nghiệm, và trả lời đúng một trong ba: **có khảo sát** (nêu
  dãy mức), **giữ cố định** (nêu giá trị), **không nhắc tới**. Thông số chỉ giữ cố định mà bị gọi là
  tối ưu là một phát hiện phải đưa vào Hạn chế, kèm anchor ở CẢ hai chỗ (câu trong tóm tắt và chỗ
  nói nó cố định). Đây là lỗi phổ biến nhất trong các bài tối ưu hóa chiết xuất.
- **3h. Chỉ số trên / chỉ số dưới bị pdftotext làm phẳng — phải khôi phục.** `1 × 107 CFU/mL` trong
  text trích gần như chắc chắn là `1 × 10⁷ CFU/mL`; `R2` là `R²`; `ABTS+` là `ABTS⁺`; `Na2CO3` là
  `Na₂CO₃`. Quy tắc nhận ra: một lũy thừa 10 kèm đơn vị đếm (CFU, tế bào, bản sao) hay một số mũ
  vô lý về độ lớn thì đó là chỉ số trên bị mất. Khi nghi ngờ, mở ảnh trang đó ra xem. Viết `107`
  thay vì `10⁷` là sai hai bậc độ lớn, không phải lỗi trình bày.
- **3i. Mọi câu về độ nhạy ("lệch 1 đơn vị yếu tố này hại hơn yếu tố kia") phải TÍNH từ phương
  trình hồi quy của bài, không được suy từ giá trị F hay từ cảm nhận.** Thay số vào phương trình,
  ghi rõ "tự tính", và nêu mức lệch dùng để tính (vd. lệch 5 °C so với lệch 5% ethanol).
- **3j. Phân biệt "tối ưu nằm ngoài miền khảo sát" với "miền khảo sát bỏ sót một điểm tốt hơn".**
  Nếu điểm dừng của mặt đáp ứng nằm TRONG miền (đạo hàm bằng 0 ở bên trong) thì đó là cực đại nội
  tại — không được viết là tối ưu nằm ngoài miền. Một điểm khác cho giá trị cao hơn chỉ chứng minh
  **mô hình chưa phủ hết vùng đáng quan tâm**, và chỉ được dùng làm bằng chứng kèm theo cảnh báo
  nếu điểm đó còn đang mâu thuẫn với dữ liệu khác của chính bài (xem 3a).
- **3k. Một khác biệt được đánh dấu "ns" (không có ý nghĩa) thì KHÔNG được mô tả bằng động từ chỉ
  tác dụng.** Không viết "làm tăng/làm giảm" cho cột ns; viết "không khác chứng" và, nếu đáng chú
  ý, thêm "xu hướng cao hơn nhưng không có ý nghĩa".
- **3l. Không được đánh mất phát hiện của bản trước.** Trước khi nộp bản sửa (v2, v3…), mở lại bản
  cũ và đối chiếu danh sách phát hiện: mỗi phát hiện cũ phải còn trong bản mới, hoặc có một câu nói
  rõ vì sao nó bị bỏ. Sửa một lỗi mà làm rụng một phát hiện đúng là lùi, không phải tiến.
  **Không có bản trước** (lần dựng đầu, hoặc không mở lại được bản cũ): ghi thẳng trên trang một
  dòng *"bản dựng độc lập lần đầu, không đối chiếu với bản nào trước đó"* — đừng im lặng, vì người
  đọc không có cách nào biết đây là bản đầu hay bản sửa đã làm rụng mất thứ gì.

**Bước 4. Viết báo cáo** — đủ **cả 10 mục** dưới đây, theo đúng thứ tự này. "Gọn, khoảng một
màn hình đọc" chỉ áp cho **khối đầu (mục 1-4: Header → TL;DR → Vấn đề & cách tiếp cận → Kết quả
chính)**: người đọc phải nắm được bài trong một màn hình đầu tiên. Các mục 5-10 cứ dài đúng
bằng những gì bài báo đòi hỏi — **không được cắt bớt mục nào cho ngắn trang**.

1. **Header**: nhan đề, tác giả, nơi đăng, năm, DOI, chip lăng kính, chip thiết kế.
2. **TL;DR** — 1-2 câu.
3. **Vấn đề & cách tiếp cận** — vấn đề, mẫu/dân số, phương pháp (tối đa 3 ý).
4. **Kết quả chính** — 3-4 ý, **có số thật và vị trí của số** (Bảng 2, Hình 3, Mục 4.1, tr. N);
   nhiều nhất một bảng số nhỏ. Ý nào là so sánh với **đối chứng hoặc mẫu/chất đối chiếu** thì
   **viết kèm ngay đúng lời dè dặt của tác giả về so sánh đó** và kết quả yếu hơn mà họ nêu
   (nguyên tắc 5 ở mục 2) — cùng một gạch đầu dòng, không đẩy xuống mục Hạn chế. Ý nào là xếp hạng
   thì ghi "tự tính lại từ Bảng N" (bước 3b).
5. **Độ mạnh bằng chứng** — Mạnh / Trung bình / Yếu + một dòng lý do (thiết kế, lặp lại, đối
   chứng, thẩm định). Bài tổng quan: nguồn được chọn thế nào, và các khẳng định có dựa trên quan
   sát trực tiếp không.
6. **Điểm mới** — 1-2 câu.
7. **Hạn chế cần lưu ý** — 3-5 cái quan trọng nhất, **gồm cả hạn chế tác giả nêu lẫn hạn chế bạn
   tự thấy** (cỡ mẫu, đối chứng, tính đặc hiệu, thẩm định, mâu thuẫn nội tại, tình trạng bình
   duyệt, tài trợ). Hạn chế do bạn tự thấy **bắt buộc** gắn nhãn `đánh giá riêng`; hạn chế nào
   dựa trên kiến thức ngoài bài thì theo nguyên tắc 3 (nhãn hoặc nguồn). Chỗ nào bạn nghĩ tới một
   cách giải thích khác mà bài không có dữ liệu để đỡ → viết thành **câu hỏi** `cần hỏi lại có
   phải …?` (nguyên tắc 4), không viết thành khả năng. Mọi lệch số tìm thấy ở bước 3a và 3c đều
   phải có mặt ở đây.
8. **Kết luận đọc** — đúng một trong ba phán quyết + lý do + nên xem mục/hình/bảng nào:
   - **ĐỌC KỸ** — dùng được trực tiếp cho chủ đề của người dùng và bằng chứng từ Trung bình trở
     lên, hoặc đây là nguồn nền tảng.
   - **ĐỌC LƯỚT** — chỉ một vài phần dùng được (nêu rõ phần nào), hoặc dùng được nhưng bằng chứng yếu.
   - **BỎ QUA** — lạc đề, hoặc kết luận chính không đi ra từ dữ liệu.
9. **Bài liên quan nên đọc** — mục 6.
10. **Đào sâu tiếp?** — 3-4 lựa chọn đánh số, đúng những lựa chọn bạn nêu trong chat.

**Bước 5. Điền nốt trang** đọc song song theo mục 7 (file đã có sẵn toàn văn bài báo từ bước 1 —
giờ chỉ thêm báo cáo và anchor), **tự kiểm** theo mục 8 + `checklist-tu-kiem.md`, rồi mới trả lời.

**Bước 6. Trả lời trong chat** (đừng bắt người dùng chờ trang): phán quyết + 3 ý chính + hạn chế
lớn nhất, rồi một dòng về trang, rồi danh sách đào sâu đánh số (bảo người dùng trả lời bằng số,
chọn nhiều cũng được) và một dòng mời "báo cáo đầy đủ".

### 4.1. Khai báo phạm vi (bắt buộc, một dòng cuối báo cáo)

Liệt kê các mục của bài **không** được đụng tới trong báo cáo này, theo đúng số mục của bài
(vd. "Chưa soi: 2.4 LC-MS, 2.7 thử chống oxy hóa, 3.8 kháng khuẩn"). Một mục chỉ được vắng mặt khi
nó **được khai báo là ngoài phạm vi**; im lặng bỏ qua một mục là lỗi, vì người đọc không biết bạn
đã đọc hay chưa. Deep dive cũng vậy: ghi rõ phần nào đã đào, phần nào chưa.

### 4.2. Ba thứ phải có mặt NGAY TRÊN TRANG, không chỉ nói trong chat

1. Dòng khai báo phạm vi (mục 4.1).
2. Một câu nói rõ giới hạn của phép tự kiểm: *"script chỉ chứng minh con số không vắng mặt trong
   đoạn được tô, không chứng minh con số đúng nguồn"* — để người đọc không hiểu nhầm "đã kiểm" là
   "đã được xác minh".
3. Danh sách **"chưa kiểm được"**: phụ lục không có trong file, hình không đọc được số, dữ liệu thô
   không công bố, tên thiết bị chưa tra ngoài. Người mở file sau này không thấy đoạn chat, nên
   thiếu hai mục này là trang tự nhận vơ nhiều hơn nó làm.

## 5. DEEP DIVE — quy trình từng bước

Hỏi trước tiên: **đọc xong phần này người đọc phải LÀM được gì?** Việc đó quyết định hình thức
chính. Phần chữ chỉ chú giải, không bao giờ dẫn dắt.

| Phần | Việc của người đọc | Hình thức chính (luôn dựng) | Mục thêm (hỏi người dùng muốn thêm gì) |
|---|---|---|---|
| Tóm tắt | Quyết trong 30 giây | Thẻ một-cái-nhìn: vấn đề, lỗ hổng, đã làm gì, 3-4 con số, kết luận | Tóm tắt có nói quá kết quả; đối chiếu số tóm tắt ↔ bảng |
| Đặt vấn đề | Thấy lỗ hổng | Bản đồ lỗ hổng: nghiên cứu trước (tác giả, năm, đã làm, còn thiếu) → mục tiêu bài này | Lỗ hổng có thật không; mục tiêu có khớp việc đã làm |
| Phương pháp | Lặp lại được thí nghiệm | Sơ đồ quy trình từng bước, mỗi bước đủ thông số chính xác | Lỗ hổng để lặp lại (xếp theo mức nghiêm trọng); bảng nguyên liệu & thiết bị; thiết kế khảo sát; ánh xạ Phương pháp ↔ Kết quả; giải thích bằng lời |
| Kết quả | Biết đã quan sát được gì, bằng số | Mỗi phát hiện một bảng/biểu đồ: tiêu đề là kết luận rút ra, kèm nguồn và bảng số. **Một bảng HTML đánh số, tiêu đề viết thành câu kết luận, là ĐỦ** — gói này không kèm thư viện vẽ và pane bên phải chỉ có chữ; muốn có hình thì dùng SVG viết tay nhúng thẳng vào trang, nhưng đó là tùy chọn, không bắt buộc | Kiểm n/SD/lặp lại; đối chiếu chữ ↔ bảng ↔ tóm tắt; kết quả âm tính bị bỏ qua |
| Bàn luận | Xem diễn giải có xứng dữ liệu | Bản đồ khẳng định: khẳng định, mức 1-5, bằng chứng, phán quyết (đủ cơ sở / nói quá / suy đoán) | Sơ đồ cơ chế (ghi rõ "đề xuất"); so sánh y văn cùng điều kiện |
| Hạn chế | Biết điều gì chưa kết luận được | Bảng: hạn chế → kết luận bị chặn → thí nghiệm sẽ gỡ được | Thứ tự thí nghiệm tiếp theo |
| Kết luận | Mang về câu trích dẫn được | 2-3 khẳng định **có điều kiện**, mỗi câu truy về một kết quả | Câu chỉ xuất hiện ở Kết luận |
| Tài liệu tham khảo | Biết đọc gì tiếp | 3-5 tài liệu then chốt, xếp hạng (phương pháp nền tảng, đối thủ gần nhất, kết quả trái chiều) | — |
| Khai báo / phụ lục | Kiểm tính liêm chính | Checklist: xung đột lợi ích, tài trợ, dữ liệu, đạo đức, phần chính cần gì từ phụ lục | — |

**Các bước:**
1. **Chốt phần và mục thêm.** Hỏi **một** câu trắc nghiệm duy nhất: "Đào sâu *&lt;Phần&gt;*: bạn muốn
   thêm gì ngoài phần chính?" — lựa chọn 1 luôn là "Chỉ phần chính (khuyến nghị)", lựa chọn 2-4 là
   ba mục thêm hữu ích nhất cho **chính bài này**, cho chọn nhiều. Người dùng đã nói rõ rồi thì bắt
   tay làm luôn. **Phần chính luôn được dựng dù người dùng tích gì.** Mục thêm người dùng không
   chọn thì không dựng.
2. **Nối tiếp fast read.** Ngay đầu trang đặt một dải "Từ Fast Read": phán quyết, TL;DR, 3 kết quả
   chính kèm anchor. Chưa từng fast read thì quét bài theo mục 4 bước 1-3 trước đã.
3. **Chỉ đọc kỹ các trang của đúng phần đó**, cộng các trang nó trỏ tới (bảng, phụ lục). Ghi lại
   **mọi con số kèm số trang và cụm chữ nguyên văn** để làm anchor.
4. **Nhận xét nằm trong mục thu gọn (dropdown), mặc định đóng**, để sơ đồ/số liệu sạch sẽ. Bốn loại:
   `Thiếu` (bài không báo cáo) · `Lưu ý` (điểm yếu) · `Mẹo` (kinh nghiệm thực hành) ·
   `Chặn` (chặn việc lặp lại). Tiêu đề nhận xét ≤ ~10 chữ, thân 1-3 câu, **một ý một nhận xét**.
   Dùng thẻ `<details>` thuần HTML, **không cần JS**, và anchor đặt ngay trên thẻ đó:
   ```html
   <details data-refs='[{"p":1,"t":"Cân 5,00 g bột dược liệu","e":"ở nhiệt độ khảo sát."}]'
            data-label="Thiếu tỉ lệ dung môi">
     <summary><b>Thiếu</b> · Không nêu tỉ lệ dung môi</summary>
     <p>Bài chỉ ghi "ethanol" mà không cho tỉ lệ pha, nên chưa pha lại được đúng dung môi.</p>
   </details>
   ```
5. **Chỉ vẽ số bài báo có.** Giá trị chỉ có trên đồ thị mà muốn dùng thì mọi chỗ nhắc tới nó đều
   phải ghi "ước lượng từ đồ thị" kèm sai số đọc (vd. ± 2 nm), và **chỉ dùng để nói xu hướng**,
   không dùng làm thống kê hay số trích dẫn. Thiếu SD, thiếu mức, thiếu chủng → một nhận xét
   `Thiếu`, tuyệt đối không điền số tự nghĩ ra.
   **Mỗi khoảng/xu hướng chép từ phần chữ phải soi lại vào hình của nó tại từng điểm được vẽ**
   (bước 3d ở mục 4): hợp thì giữ, không hợp thì nêu ra như một phát hiện, không đọc được hình thì
   ghi rõ "giá trị chỉ lấy từ phần chữ". Và trước khi vẽ, chạy lại **đối chiếu chéo bước 3a** cho
   đúng phần đang đào sâu: mọi điều kiện xuất hiện ở nhiều hơn một hình/bảng đều phải so số với
   nhau, kể cả điều kiện nền của các dãy một yếu tố.
   Cách giải thích thay thế mà bài không đỡ được → một nhận xét `Lưu ý` viết dạng **câu hỏi**
   (`cần hỏi lại có phải …?`), không bao giờ viết thành khả năng (nguyên tắc 4 ở mục 2).
6. **Kiểm nhất quán trước khi trả** (cả phần mới lẫn dải "Từ Fast Read"): cùng một mẫu/điều kiện
   không được có hai cách giải thích mâu thuẫn; nếu dữ liệu cho phép cả hai thì nói rõ ở một chỗ
   và dùng đúng cách diễn đạt đó ở mọi chỗ. Deep dive làm thay đổi điều fast read đã nói → **sửa
   dải "Từ Fast Read" và nói với người dùng là đã sửa gì.**
7. Kết thúc bằng một dòng về trang + **một** câu trắc nghiệm cho bước tiếp theo (phần hữu ích nhất
   tiếp theo đứng đầu, kèm các phần chưa làm).

### 5.1. Hai trường hợp hay gặp

- **Người dùng xin đào sâu nhiều phần cùng lúc** ("phương pháp và kết quả"): dựng đủ sản phẩm chính
  của TỪNG phần (sơ đồ cho Phương pháp, biểu đồ cho Kết quả), thêm một mục đối chiếu chéo chung cho
  các phần đó, và ghi rõ trong dòng phạm vi là đã đào mấy phần.
- **Người dùng gọi tên phần nhưng không nói gì về phần thêm (add-on):** chỉ dựng sản phẩm chính,
  **không tự ý dựng add-on**, và viết một dòng trên trang nói rõ "chưa dựng phần thêm nào; muốn
  thêm thì nhắn tên phần thêm". Đừng hỏi lại nếu câu lệnh đã rõ tên phần.

## 6. Bài liên quan nên đọc (luôn có, cả fast read lẫn deep dive)

- Gợi ý **3 bài**, xếp hạng 1-3. Mỗi bài chấm sao **★★★ / ★★ / ★** cho bốn tiêu chí: **Liên quan**,
  **Phổ biến**, **Mới**, **Đáng đọc**, kèm một dòng lý do **gắn với đúng lỗ hổng của bài này**.
- **Nhan đề và TOÀN BỘ tên tác giả phải chép lại từ chính bản ghi bạn đã mở ra xem** (kết quả tìm
  kiếm, trang DOI, trang nhà xuất bản), chép đúng chính tả, đúng thứ tự, **không bỏ bớt tác giả
  nào** (danh sách dài thì vẫn chép đủ rồi mới rút gọn bằng "và cs." — và chỉ khi bạn đã thấy đủ).
  **Không bao giờ viết một tên tác giả theo trí nhớ**, kể cả khi bạn "chắc chắn" ai là tác giả của
  bài đó: gán sai tên người là lỗi nặng nhất trong cả gói này. Nhớ mang máng một bài mà không mở
  được bản ghi → **bỏ bài đó ra khỏi danh sách**. Link qua doi.org hoặc trang nhà xuất bản.
- Cố gắng có ít nhất một bài mà bài đang đọc **không** trích dẫn; bài nào bài đang đọc có trích thì
  ghi "đã trích trong bài".
  **Dán nhãn này ("đã trích trong bài" hay "không trích") nghĩa là bạn đã MỞ DANH MỤC TÀI LIỆU THAM
  KHẢO của chính bài đang đọc ra dò** — dò theo tên tác giả thứ nhất, năm và nhan đề, trên đúng các
  trang tham khảo trong `PAPER_PAGES`. Chưa dò thì **không được dán nhãn nào cả**: để trống và ghi
  "chưa đối chiếu danh mục tham khảo". Đoán một bài là "đã trích" cũng sai y như bịa một bài.
- **Tuyệt đối không liệt kê bài nào bạn chưa thấy trong kết quả tìm kiếm hoặc chưa mở ra xem.**
  Không có công cụ tìm kiếm / không có mạng → **nói thẳng**: "không tra cứu được nên chưa đề xuất
  bài liên quan", rồi thay vào đó liệt kê **3-5 tài liệu tham khảo ngay trong bài** đáng đọc nhất
  (có số trang của danh mục tham khảo). **Không bao giờ liệt kê bài theo trí nhớ.**

## 7. Dựng trang đọc song song từ `template-dual-read.html`

Mở `template-dual-read.html`, thay 9 chỗ `{{...}}` (**`{{PAPER_PAGES_JS}}` điền trước tiên, ở
bước 1 — xem 7.1**), lưu thành một file `.html` **duy nhất**
(vd. `bao-cao-<tên-bài-ngắn>.html`). Trang này tự chứa mọi thứ: mở bằng cách nháy đúp từ máy
(file://) là chạy, không cần mạng, không cần server, không cần file PDF đi kèm.

| Chỗ thay | Điền gì |
|---|---|
| `{{CREDIT}}` | Dòng credit ở chân báo cáo. Mặc định: `Dual Scientific Reader — công cụ đọc bài báo khoa học của Lin Xiao Nhật (fb.com/LinXiaoNhat)` |
| `{{TITLE}}` | Tiêu đề tab, 2-4 chữ (vd. `Fast Read — Nano bạc`) |
| `{{CRUMB_HTML}}` | `<b>Paper Fast Read</b>` — deep dive thì `<span>Paper Fast Read</span> › <b>Đào sâu: Phương pháp</b>` |
| `{{PAPER_TITLE}}` | Nhan đề đầy đủ của bài báo |
| `{{CHIPS_HTML}}` | `<span class="dr-chip">Lăng kính: dược phẩm</span><span class="dr-chip">In vitro</span>` |
| `{{REPORT_HTML}}` | **Báo cáo** (mục 4 hoặc mục 5) dưới dạng HTML, kèm anchor |
| `{{REPORT_CSS}}` | CSS riêng của bạn, hoặc để trống. **Chỉ dùng token màu của template** (`--bg --surface --sunk --fg --muted --line --accent --accent-soft --mark`) để cả nền sáng lẫn nền tối đều đúng. Không được sửa `.dr-*` và bố cục `#dr-left/#dr-right`. |
| `{{PAPER_PAGES_JS}}` | **Toàn văn bài báo** — xem ngay bên dưới |
| `{{REPORT_JS}}` | JS riêng, hoặc để trống. Render lại `#dr-left` xong phải gọi `DualRead.rescan()`. |
| `{{LANG}}` | `vi` (hoặc `en` nếu người dùng xin tiếng Anh) |

### 7.1. Dán toàn văn bài báo vào `{{PAPER_PAGES_JS}}` — LÀM TRƯỚC TIÊN

**Đây là việc đầu tiên, không phải việc cuối cùng.** Điền ô này xong, lưu file, rồi mới viết báo
cáo và đặt anchor. Viết báo cáo trước rồi mới dán bài báo vào thì bạn sẽ vô thức dán **bản bài báo
mà báo cáo của bạn mô tả**, chứ không phải bài báo thật.

**Một phần tử mảng = một trang PDF, đúng thứ tự, phần tử đầu tiên là trang 1.** Nguyên văn, đủ,
theo đúng thứ tự đọc — **không gộp, không cắt ngắn, không đảo, không tóm tắt, không viết lại từ
những gì bạn đã rút ra.** Dùng dấu nháy ngược (backtick) để giữ nguyên xuống dòng:

```js
window.PAPER_PAGES = [
`TRANG 1 — dán nguyên văn text trang 1 ở đây,
giữ nguyên xuống dòng, dấu tiếng Việt, số và đơn vị.`,
`TRANG 2 — text trang 2…`
];
```

**Bốn thứ phải escape bên trong backtick:** `\` → `\\` · `` ` `` → `` \` `` · `${` → `\${` ·
`</script` → `<\/script` (cái cuối gần như không bao giờ gặp, nhưng nếu gặp mà không escape thì
cả trang hỏng). Ngoài bốn cái đó thì dán y nguyên: dấu `<`, `>`, `&`, dấu nháy đều an toàn
(engine tự escape khi hiển thị). Trang nào bạn không trích dẫn vẫn nên dán, để người đọc đọc được cả bài; nếu bài quá
dài thì dán ít nhất mọi trang có anchor, và ở những trang bỏ qua thì đặt đúng một dòng
`[trang N — không trích dẫn trong báo cáo]` **để số trang không bị lệch** (một dòng giữ chỗ như
vậy là hợp lệ; một bản tóm tắt trang đó thì không).

**Dán xong, kiểm đuôi từng trang.** Đọc lại phần tử trang N trong file và hỏi: *text này có kết
thúc đúng chỗ trang N của bản gốc kết thúc không?* Câu cuối cụt lửng, mất dòng cuối, hoặc câu đầu
trang N+1 không nối tiếp được → bạn đã dán sót, quay lại dán bù. `kiem-tra-anchor.py` cảnh báo hộ
bạn trang nào kết thúc không có dấu câu, nhưng nó không biết trang gốc dài tới đâu — việc đó là
của bạn.

**Cảnh báo `có vẻ bị cắt giữa câu` sẽ nổ ở gần như MỌI trang của một bài tạp chí thật, và như thế
là đúng.** Trang tạp chí hay kết thúc bằng chân trang (DOI, tên tạp chí, số trang), bằng một câu
vắt sang trang sau, hoặc bằng một từ bị gạch nối cắt đôi — không trang nào trong số đó kết thúc
bằng dấu chấm. Cảnh báo này chỉ nói "hãy nhìn lại", không nói "có lỗi". Cách xử lý **duy nhất**
đúng: mở bản gốc, soi **đuôi trang N với đầu trang N+1** xem có khớp nhau không. **Tuyệt đối không
thêm chữ, không thêm dấu chấm, không viết nốt câu cho tròn** để dập cảnh báo — làm vậy là sửa bài
báo của người khác, lỗi nặng hơn nhiều so với một dòng cảnh báo còn đó. Soi xong mà đúng là liền
mạch thì cứ để cảnh báo, và nếu muốn thì ghi một dòng trong phần "đã kiểm": "các cảnh báo cắt
trang đã soi tay, đuôi–đầu khớp".

### 7.2. Anchor — cách nối báo cáo với bài báo

Đặt `data-refs` lên **mọi phần tử của báo cáo có mang một nhận định**, dưới dạng JSON:

```html
<li data-refs='[{"p":2,"t":"18,4 ± 0,6 mg GAE/g"}]' data-label="Hiệu suất cao nhất">…</li>
```

**Quy tắc chọn độ dài highlight — đây là quy tắc hay bị làm sai nhất:**

- **Sự kiện chính xác** (một con số, một điều kiện, một tên, một định nghĩa) → **anchor ngắn**:
  `{"p":2,"t":"18,4 ± 0,6 mg GAE/g"}`.
- **Mọi thứ do bạn tóm tắt, diễn giải, so sánh, lập luận, phê bình, hoặc rút ra từ nhiều hơn một
  câu** (vấn đề, cách tiếp cận, điểm mới, hạn chế, xu hướng, kết luận đọc, mọi nhận xét `Lưu ý`)
  → **anchor đoạn**: `{"p":2,"t":"mấy chữ đầu đoạn","e":"mấy chữ cuối đoạn"}`. Nó highlight từ đầu
  `t` tới hết `e`, phủ **cả đoạn văn gốc**, để người đọc thấy nguyên ngữ cảnh.
  **Không bao giờ** đỡ một nhận định tổng hợp bằng mỗi một cụm ngắn hay một tiêu đề.
- Phần tử vừa có nhận định vừa có số → **đặt anchor đoạn trước**, rồi tới các anchor ngắn (trang
  cuộn tới anchor **đầu tiên**, các anchor còn lại vẫn được highlight).
- Nhận định rút ra từ cả một bảng → anchor đoạn từ dòng chú thích bảng tới ô cuối cùng bạn dùng.
- Đoạn vắt sang trang sau, hoặc bị hình/bảng/chú thích cắt ngang → **mỗi mảnh một anchor đoạn**,
  theo thứ tự đọc.
- Nhận định về điều bài **không** báo cáo → anchor vào đúng đoạn lẽ ra phải nói điều đó.

**Quy tắc phủ (quy tắc hay bị bỏ sót nhất): mọi con số và mọi tên riêng in ra trong một mục đều
phải nằm BÊN TRONG một highlight của chính mục đó.** Mục nói `765 nm` và `R² = 0,998` mà anchor
chỉ phủ mỗi tên phương pháp là **sai** — người đọc bấm vào sẽ không thấy hai con số đó ở đâu trong
bài, và chính bạn cũng không biết mình chép chúng từ đâu. Hết chỗ thì **thêm anchor thứ hai**
(anchor đoạn trước, anchor ngắn sau), hoặc kéo dài `e` cho phủ hết, **chứ không để con số đứng
trần**. Số bạn **tự tính** (không có sẵn trong bài) thì vẫn phải ghi "tự tính" trong báo cáo và
đánh dấu mục đó bằng `data-nocov="tự tính: …"` để script khỏi báo nhầm — đó là lối thoát duy nhất,
dùng sai là tự che lỗi của mình. Số chỉ chỗ (`tr. 2`, `Bảng 1`, `Mục 2.3`) không cần phủ.
`python3 -I kiem-tra-anchor.py <file>.html` in ra dòng `KHÔNG PHỦ` cho từng con số còn trần; **tên
riêng thì script không kiểm được, bạn phải tự rà.**

**Ba điều phải biết về phép phủ, nếu không bạn sẽ hiểu sai kết quả script:**

1. **Số trong `<details>` con tính luôn cho phần tử cha.** Script gom toàn bộ chữ nhìn thấy được
   bên trong một phần tử có `data-refs`, kể cả chữ nằm trong thẻ `<details>` lồng bên trong. Vậy
   nên một con số bạn viết trong nhận xét thu gọn sẽ bị **đòi phủ ở anchor của cha**. Hai cách xử
   lý, chọn một: **thêm cho cha một anchor phủ con số đó**, hoặc **đưa con số ra khỏi `<details>`**
   (đặt nó ở một mục riêng có anchor của chính nó). Đừng gỡ `data-refs` của cha để né.
2. **Phép phủ là SO CHUỖI sau chuẩn hóa, không phải chứng minh nguồn.** Script chỉ hỏi "chuỗi chữ
   số này có xuất hiện bên trong đoạn được highlight không". Nên một số ngắn có thể "được phủ" do
   **trùng hợp**: `4` lọt vào vì trong đoạn có `14.53`; `60` lọt vào vì có `160`. **Script sạch
   không chứng minh con số nào có nguồn cả** — nó chỉ bắt được những số chắc chắn KHÔNG có trong
   đoạn. Với mỗi con số quan trọng, bạn vẫn phải tự nhìn lại xem nó nằm đúng ở đâu trong bài.
3. **Script chỉ nhận ra một danh sách từ chỉ chỗ CỐ ĐỊNH, và chỉ khi số đứng NGAY SAU từ đó.**
   Danh sách đúng là: `tr.` · `trang` · `bảng` · `hình` · `biểu đồ` · `sơ đồ` · `mục` · `phần` ·
   `chương` · `phụ lục` · `table` · `figure` · `fig.` · `section` · `sec.` · `appendix` · `eq.` ·
   `phương trình`. **Ngoài danh sách này thì không**: `Run 10`, `Lô 3`, `Mẫu 5`, `Figure S1`
   (có chữ `S` chen vào giữa), và mã khối trong chính báo cáo của bạn (`B4`, `C2`) đều **bị coi là
   dữ liệu và bị đòi phủ**. `Hình 2B và 2C` cũng vậy: `Hình 2B` được bỏ qua, còn `2C` thì không,
   vì số thứ hai không đứng ngay sau chữ `Hình`.
   **Hai cách xử lý, cả hai đều hợp lệ:** (a) **lặp lại từ khóa** — viết `Hình 2B và Hình 2C`,
   `Bảng 1 và Bảng 2` thay vì dùng chung một từ khóa; (b) **viết mã không có chữ số** — `lô thứ
   nhất` thay cho `Lô 1`, hoặc đặt tên khối bằng chữ (`khối Phương pháp`) thay cho `B4`.
   Vẫn không tránh được (mã trong bài là `Run 10`, `Figure S1-S3`) → khai bằng `data-nocov` với lý
   do thứ tư ở dưới, **đừng** bịa thêm anchor chỉ để phủ một cái mã.

**Yêu cầu kỹ thuật của `t` và `e`:**
- `p` = số thứ tự trang PDF, đếm từ 1, **phải đúng trang chứa cụm chữ đó**.
- `t` = cụm **nguyên văn** khoảng 4-12 chữ, **duy nhất trên trang đó** (engine lấy chỗ khớp đầu
  tiên, nên cụm lặp lại sẽ highlight nhầm chỗ). `e` cùng kiểu, **nằm trên cùng trang và đứng sau
  `t`** (`e` đứng trước `t` thì anchor hỏng).
- Giữ đúng thứ tự khóa: `p`, `t`, `e`. Chọn cụm nằm gọn trong một đoạn; tránh dấu nháy đơn, tránh
  ô bảng bị tách cột, tránh tiêu đề chạy trên đầu trang.
- **Cụm trích có dấu `<` hoặc `>` thì viết thành `&lt;` / `&gt;` ngay trong giá trị `data-refs`:**
  `data-refs='[{"p":3,"t":"khác biệt không có ý nghĩa (p &gt; 0,05)"}]'`. Trình duyệt tự giải mã
  lại thành `>` trước khi engine đọc, nên anchor khớp y hệt; nhưng để nguyên `<` trong một thuộc
  tính HTML thì mọi công cụ cắt thẻ đơn giản (kể cả vài trình đọc và trình kiểm) sẽ tưởng là một
  thẻ mới và đọc hỏng cả mục. Một chữ dài hơn, đổi lấy một file không bẫy ai.
- **Yên tâm về mấy thứ này** — engine chuẩn hóa hai phía giống hệt nhau nên chúng không gây hỏng:
  khác dấu tiếng Việt, khác hoa/thường, `đ` ↔ `d`, khoảng trắng và xuống dòng, và **chữ bị gạch nối
  cắt ngang cuối dòng** (`poly-\nphenol` khớp với `polyphenol`).
  Quy tắc đầy đủ: NFKD → bỏ dấu tổ hợp → `đ/Đ` → `d` → chữ thường → bỏ khoảng trắng và gạch nối.
- **Dấu thập phân: trích số từ bài thì GIỮ NGUYÊN dấu của bài.** Bài viết `15.116` thì trong báo
  cáo cũng viết `15.116`, dù phần lời là tiếng Việt. Lý do rất thực tế: phép kiểm phủ số so chuỗi
  chữ số của báo cáo với text bài báo, nên `15,116` sẽ không bao giờ khớp `15.116`. Thêm một dòng
  quy ước ở đầu báo cáo ("số giữ dấu thập phân như bản gốc") là đủ. Số **bạn tự tính** thì viết
  theo kiểu Việt và gắn "tự tính".
- **Bài liên quan: ưu tiên bài 2-3 năm gần nhất và cùng đối tượng.** Một bài cùng phương pháp nhưng
  khác hẳn đối tượng (vd. rượu vang trong khi bài đang đọc là dược liệu) chỉ được đưa vào khi bạn
  nói rõ vì sao nó vẫn đáng đọc; nếu không, tìm bài khác.
- **Số lượng: 15-25 anchor cho một fast read — đây là mức gợi ý, KHÔNG phải trần.**
  Khi hai quy tắc đụng nhau thì **quy tắc phủ số thắng**: bài dày số liệu cần bao nhiêu anchor để
  không còn dòng `KHÔNG PHỦ` thì dùng bấy nhiêu (40-50 anchor cho một bài 17 trang là bình thường).
  Nếu vượt xa 25, hãy gộp các ý vụn lại trước khi tăng anchor.
- **Anchor đoạn dài quá 1800 ký tự (sau chuẩn hóa) sẽ bị script báo `DÀI`:** cắt lại cho đúng đoạn
  mà nhận định dùng tới, đừng phủ cả trang.
- **Viết HTML sao cho script đọc đúng:** (1) mỗi `<td>` đặt trên MỘT DÒNG riêng — hai ô liền nhau
  trên cùng dòng sẽ bị nối thành một con số không có thật (`2.03` + `9` → `2.039`); (2) **số thứ tự
  của bước/mục đừng gõ thành chữ** trong thẻ có `data-refs` (script sẽ đòi phủ nó); dùng CSS
  counter hoặc để số thứ tự ra ngoài thẻ có anchor.
- **Cũ: `data-nocov` cho cả mục. Nay dùng được cho từng số:** ghi thẳng các số được miễn vào trong
  giá trị, `data-nocov="tự tính: 42,0, 37,5"` hoặc `data-nocov="nguồn ngoài (PubMed): 2024, 1088"`
  — script chỉ bỏ qua đúng những số đó, các số còn lại của mục vẫn bị kiểm. **Bốn** lý do được chấp
  nhận, và phải ghi rõ lý do nào:
  **(1) tự tính** — số bạn tính ra, trong báo cáo cũng phải ghi "tự tính";
  **(2) ước lượng từ đồ thị** — `data-nocov="ước lượng từ đồ thị: 12,5, 18,0"`, trong báo cáo ghi
  kèm sai số đọc, chỉ dùng để nói xu hướng (mục 5 bước 5);
  **(3) nguồn ngoài bài** — năm, tập, số trang của bài liên quan, thứ không thể có anchor trong bài
  đang đọc;
  **(4) mã chỉ chỗ script không nhận** — `Run 10`, `Figure S1-S3`, `Lô 3`, mã khối `B4`: chúng là
  chỉ dẫn vị trí chứ không phải dữ liệu, chỉ là danh sách từ khóa của script không với tới.
  Lý do thứ năm thì không có; viết lý do khác đi là đang tự che lỗi của mình.
  **Deep dive: mọi con số và mọi nhận xét đều có anchor** — câu này **không** cấm số đọc từ đồ thị
  mà mục 5 bước 5 cho phép: số đó không có trong text bài báo nên **không thể** có anchor, cứ khai
  bằng lý do (2) là đúng quy trình, không phải là ngoại lệ đáng ngại.
- `data-label="Tên ngắn"` đặt nhãn hiện trên thanh trạng thái ("Đang theo: …"); không đặt thì
  engine lấy tiêu đề/chữ đậm/ô đầu tiên bên trong.

### 7.3. Trang dựng xong sẽ có sẵn (không cần bạn làm gì thêm)

Rê chuột / bấm / dùng bàn phím vào một ý bên trái → bài báo bên phải cuộn tới và highlight đúng
chỗ; cuộn báo cáo thì bài báo cũng đi theo (ý ở ~35 % chiều cao pane là ý đang đọc); chuột phải
hoặc nút khóa (phím `L`) để khóa bài báo tại chỗ, phím `J` để quay về đoạn đang đọc; khóa rồi thì
pane có viền tím và không chạy nữa nhưng highlight vẫn đổi; màn hình hẹp thì báo cáo nằm trên
(55 %), bài báo nằm dưới (45 %); có cả nền sáng và nền tối. Anchor trỏ sai → trang đó bị **viền
vàng** để bạn thấy ngay mà sửa.

**Khi một ý có nhiều đoạn trích rời nhau** (vd. một nhận định tổng hợp từ ba chỗ, hoặc một đoạn bị
ngắt qua trang), người đọc rất dễ tưởng chỉ có một chỗ được tô. Engine tự đếm các phần đang tô mà
**nằm ngoài vùng nhìn thấy** của pane bài báo rồi hiện hai nút dính: "↑ Còn N chỗ tô sáng ở trên"
ngay dưới thanh trạng thái, "↓ Còn N chỗ tô sáng ở dưới" ở đáy pane. Bấm vào nút là cuộn tới chỗ
gần nhất theo hướng đó; số tự cập nhật khi cuộn; chỗ nào đang thấy đủ rõ thì không đếm (ló ra một
hai pixel hoặc nằm khuất sau chính hai nút đó thì **vẫn** đếm); chỉ có một chỗ thì không hiện nút
nào. Số trên nút đếm **chỗ tô sáng trên màn hình**, không phải số anchor: hai anchor nằm sát nhau
được gộp thành một chỗ nên số trên nút có thể nhỏ hơn số anchor của ý đó. Nút vẫn chạy khi pane đang khóa và khi xem trên điện thoại. Bạn không phải khai
báo gì thêm: cứ viết anchor như mục 7.2, engine lo phần còn lại.

**Trang tự dọn cách trình bày khi hiển thị.** `pdftotext -layout` trả về mỗi dòng một thụt đầu dòng
rất sâu và ngắt dòng cứng giữa câu; nếu để nguyên thì pane bên phải trông như vỡ và highlight nhìn
như đứt đoạn. Engine tự bỏ thụt đầu dòng, gộp khoảng trắng và nối lại các dòng cùng một đoạn văn,
**giữ** dòng trống làm ranh giới đoạn và **giữ** các dòng trông như hàng bảng hoặc tiêu đề. Nó chỉ
thêm/bớt **khoảng trắng**, không đổi một ký tự nào khác, nên mọi anchor vẫn khớp y nguyên — kể cả
anchor bạn chép kèm khoảng trắng của bản layout. **Dữ liệu trong `PAPER_PAGES` không hề bị sửa**:
bạn vẫn dán nguyên văn theo 7.1, và khi dò anchor bằng tay thì cứ dò trên `PAPER_PAGES`. Muốn tắt
(giữ y nguyên bố cục gốc) thì đặt `window.DR_CONFIG = {lang:"vi", initial:null, menu:[], reflow:false}`.

## 8. Trước khi trả lời: BẮT BUỘC tự kiểm

Chạy hết `checklist-tu-kiem.md`. Nếu chạy được Python: `python3 -I kiem-tra-anchor.py <file>.html`
và sửa cho tới khi **0 anchor hỏng và 0 dòng `KHÔNG PHỦ`**. Script kiểm ba thứ: anchor có thật trên
đúng trang · mọi con số trong một mục có nằm trong highlight của mục đó không (quy tắc phủ ở 7.2) ·
từng trang có text và có vẻ không bị cắt giữa câu (cái này chỉ là cảnh báo). **Không chạy được code thì
làm đủ 6 bước ở mục 8.0 ngay dưới đây** — tóm tắt: với **từng** anchor, tìm lại cụm `t` (và `e`)
trong đúng phần tử `PAPER_PAGES` của trang đó, bỏ qua khác biệt về dấu, hoa thường và khoảng trắng;
rồi với **từng** con số trong báo cáo, chỉ ra nó nằm trong highlight nào. Script chỉ chứng minh cụm chữ **có tồn tại**, không chứng
minh nó **đỡ được** nhận định — nên đọc lại từng mục tổng hợp một lần nữa đối chiếu với đoạn nó
trỏ tới. Tên riêng và chữ viết tắt thì script hoàn toàn không kiểm được: tự tìm lại từng cái trong
text đã trích (bước 2 mục 4).

**Script sạch KHÔNG có nghĩa là báo cáo đúng.** Ba giới hạn phải nhớ, nếu không bạn sẽ tin nhầm nó:
- **Phép phủ số chỉ là so chuỗi sau chuẩn hóa.** `4` có thể được tính là "đã phủ" chỉ vì đoạn
  highlight có `14.53`; `60` lọt qua nhờ `160`. Script bắt được số **chắc chắn không có** trong
  đoạn, chứ **không chứng minh** số nào có nguồn. Số nào quan trọng thì tự nhìn lại tận nơi.
- **Dòng `ANCHOR NGẮN KHÔNG CÓ SỐ` chỉ là nhắc, không phải lỗi.** Nó nhắc đúng một chuyện: một
  **nhận định tổng hợp** không được đỡ bằng mỗi một cụm ngắn. Nhưng một **câu trích nguyên văn**,
  một nhan đề, một tên tác giả, một tên phương pháp — hoàn toàn nên dùng anchor ngắn, và một anchor
  ngắn **đứng sau một anchor đoạn trong cùng một mục** thì càng đúng (đó chính là cách quy tắc phủ
  bảo bạn làm). Đọc từng dòng nhắc rồi quyết, đừng đổi hết sang anchor đoạn cho script im.
- **Không có dòng nào chứng minh đoạn được trỏ tới thật sự ĐỠ ĐƯỢC nhận định.** Việc đó chỉ có mắt
  bạn làm được.

### 8.0. KIỂM TAY khi không chạy được code — 6 bước, làm đủ cả 6

Không có Python thì **không được bỏ kiểm**, chỉ là kiểm bằng mắt. Sáu bước dưới đây bắt đúng những
lỗi đã thật sự xảy ra trong một lần chạy thử không có script — bỏ bước nào là mời lại đúng lỗi đó.
Mở file và để `PAPER_PAGES` ngay bên cạnh, rồi đi từng mục báo cáo, **một mục một lượt**.

1. **`e` phải nằm SAU `t`, trên CÙNG một trang.** Engine tìm `t` trước, rồi mới tìm `e` **từ chỗ
   `t` trở đi**; `e` đứng trước `t` (hoặc ở trang khác) là **anchor hỏng**, không highlight gì cả —
   dù cả hai cụm đều có thật trong bài. Cách soi bằng mắt: mở text trang `p`, dò thấy `t` ở đâu,
   rồi **đọc xuôi tiếp từ đó** tìm `e`; phải đọc xuôi mới gặp. Phải cuộn **ngược lên** mới thấy `e`
   → đảo lại hai giá trị. Mẹo nhanh: `t` phải là chữ ở đầu đoạn, `e` là chữ ở cuối đoạn.
2. **Mỗi con số: chỉ tay vào nó bên trong đoạn được highlight.** Đọc to từng mục, tới con số nào
   thì dừng, nhìn sang đoạn mà `t`…`e` của **chính mục đó** phủ, và **chỉ đúng con số đó trong
   đoạn**. Chỉ không ra → hoặc thêm một anchor phủ nó, hoặc bỏ con số khỏi mục, hoặc khai
   `data-nocov` với một trong bốn lý do ở 7.2. Đây là lỗi hay gặp nhất khi không có script: một lần
   chạy thử để **8 trên 17 mục** có số nằm ngoài highlight của chính mục đó.
3. **Một anchor đoạn phủ MỘT đoạn văn, không phủ cả trang.** Ước chừng: khoảng 1-2 câu tới trọn một
   đoạn, cỡ vài trăm ký tự. Dấu hiệu nhận ra mà không cần script: `t` nằm ở nửa trên của trang còn
   `e` ở gần cuối trang; hoặc giữa `t` và `e` có nhảy qua một tiêu đề mục, một bảng, một chú thích
   hình. Gặp vậy thì **cắt lại**: lấy `e` là cuối đúng cái đoạn chứa nhận định. (Một lần chạy thử
   có **3 mục** highlight gần như cả trang — người đọc bấm vào không biết nhìn chỗ nào.)
4. **Đọc lại mục, rồi hỏi: câu này có nằm trong đoạn được highlight không?** Cái gì không có trong
   đoạn đó thì **hoặc gắn `đánh giá riêng`, hoặc bỏ đi** — không có cửa thứ ba. Ba lỗi thật đã xảy
   ra, cả ba đều kiểu này: gọi một **chữ viết tắt bài đã định nghĩa đàng hoàng** là lỗi chính tả ·
   gán cho tác giả một **khẳng định "lần đầu tiên"** mà bài không hề viết · gọi một **tài liệu
   được trích dẫn** là nhóm đối chứng của thí nghiệm. Cả ba đều tan ngay khi đọc lại đúng đoạn
   được neo. Nghi ngờ thì tìm nguyên văn cụm chữ đó trong `PAPER_PAGES`; không có thì không viết.
5. **Rà tên riêng và chữ viết tắt**: từng cái một, tìm lại trong `PAPER_PAGES`. Chữ viết tắt chỉ
   được mở theo đúng định nghĩa của bài (bước 2 mục 4). Tìm không ra → bỏ, hoặc ghi "bài không nêu".
6. **Soi đuôi–đầu các trang**: text trang N có kết thúc đúng chỗ trang N của bản gốc không, câu đầu
   trang N+1 có nối tiếp được không (7.1). **Không bao giờ thêm chữ cho câu tròn.**

Làm xong 6 bước thì ghi vào phần "đã kiểm" là **đã kiểm tay, không chạy được script**, và liệt kê
đúng 6 bước này — để người đọc biết mức bảo đảm họ đang cầm là mức nào.

### 8.1. Vòng lặp tự kiểm — làm xong rồi mới được trả lời

1. **Dựng xong** → chạy hết checklist + script, **sửa, rồi chạy lại từ đầu** mục nào vừa sửa.
   Lặp cho tới khi không còn dòng nào chưa đạt. Không được trả lời kèm lời xin lỗi thay cho việc sửa.
2. **Nói ra mình đã kiểm những gì**: trong chat, một đoạn ngắn 2-4 dòng liệt kê đúng những phép
   kiểm đã chạy và kết quả — vd. "đã dò lại 22 anchor (0 hỏng), đã đối chiếu Bảng 1 ↔ Bảng 2 tại
   điểm chung, đã tính lại thứ hạng hai yếu tố từ số của Bảng 1-2". Nói chung chung ("đã kiểm kỹ")
   là không tính.
3. **Nói thẳng những gì mình KHÔNG kiểm được**, thành một danh sách riêng, không giấu trong câu
   chữ: hình không đọc được bằng số · trang chưa có text · tên riêng không tra lại được · không có
   công cụ tìm kiếm nên chưa đề xuất bài liên quan · số chỉ có trong phần chữ. Người đọc cần biết
   đúng ranh giới giữa *đã kiểm* và *không kiểm được*; một báo cáo nói rõ ranh giới đó đáng tin hơn
   một báo cáo im lặng.

## 9. Phương án dự phòng (theo thứ tự — chỉ xuống bậc dưới khi bậc trên thật sự không làm được)

- **A — Tạo được file:** trả về đúng một file `.html` tự chứa, nói tên file và cách mở (nháy đúp,
  không cần mạng).
- **B — Không tạo được file nhưng in được code:** in **toàn bộ** HTML trong **một khối code duy
  nhất**, kèm một dòng ngay trước đó: *"Chép toàn bộ khối dưới đây, lưu thành file
  `bao-cao.html`, rồi nháy đúp để mở — không cần mạng."* Không cắt khúc, không rút gọn, không
  thay phần nào bằng `...`; bài quá dài thì cắt bớt **số trang dán vào `PAPER_PAGES`** (giữ đủ các
  trang có anchor và giữ đúng số trang theo 7.1), chứ **không bao giờ** cắt engine hay báo cáo.
- **B2 — AI không nhận được file đính kèm (chỉ dán chữ vào được).** Đường đi, nói nguyên văn cho
  người dùng (ngắn để dán lại được):
  1. Dán **file hướng dẫn này** vào trước, rồi gõ: *"Đọc xong trả lời OK, tôi sẽ dán bài báo theo
     từng phần."*
  2. Dán bài báo **mỗi lần một phần, đúng thứ tự trang**, mỗi lần mở đầu bằng `TRANG N:`. AI chỉ
     đáp `đã nhận trang N` và **không** phân tích gì cả.
  3. Dán hết thì gõ `hết bài — fast read` (hoặc `hết bài — deep dive <phần>`).
  4. AI trả **một khối code duy nhất** chứa toàn bộ HTML ở **cuối** câu trả lời, trước đó là phán
     quyết + 3 ý chính (như bước 6 mục 4). Người dùng lưu khối đó thành `bao-cao.html`, nháy đúp.
  Nguyên tắc của đường này: **không trả lời gì về nội dung trước khi nhận đủ bài**, và text từng
  trang được giữ nguyên như người dùng dán (quy tắc 7.1), vì đó chính là `PAPER_PAGES`.
- **C — Không in nổi cả khối code (giới hạn độ dài, không mở được template…):** trả về **báo cáo
  dạng Markdown**, đủ mọi mục ở mục 4 (hoặc mục 5), và **mỗi nhận định kèm số trang + câu trích
  nguyên văn từ bài** theo dạng `(tr. 2: "18,4 ± 0,6 mg GAE/g")` — tức là vẫn giữ nguyên kỷ luật
  truy nguồn, chỉ mất phần giao diện. Nói rõ với người dùng là trang đọc song song chưa dựng được
  và vì sao.
- Không đọc được một nguồn nào đó (bị chặn, reCAPTCHA, quá giới hạn) → nói một dòng rồi đi tiếp,
  **không thử lại nhiều lần**, và **không lấy trí nhớ lấp vào**.

## 10. Giới hạn đã biết của gói này

- Bài báo hiển thị bên phải là **text đã trích**, không phải ảnh trang PDF: **hình, ảnh chụp và
  bố cục bảng sẽ mất**. Hàng bảng vẫn nằm trên dòng riêng nhưng các cột bị thu về cách nhau hai
  khoảng trắng, nên **bảng rộng nhiều cột sẽ khó dóng cột bằng mắt** — nhận định rút ra từ một
  bảng như vậy thì nói rõ cột nào, và kiểm lại số trên file PDF gốc. Nhận định rút ra từ một hình thì nói rõ nó nằm ở hình nào, trang nào, và
  neo anchor vào phần chú thích hình.
- PDF scan không có lớp text → không trích được text → dùng **phương án C**, và nói với người dùng
  là file cần OCR.
- Bài quá dài sẽ làm file HTML nặng; cắt bớt theo đúng cách ở mục 9-B.
- Engine lấy **chỗ khớp đầu tiên** của `t` trên trang, nên cụm chữ lặp lại sẽ highlight nhầm chỗ —
  hãy chọn cụm duy nhất.
