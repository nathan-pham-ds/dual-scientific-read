# CHECKLIST TỰ KIỂM — chạy hết trước khi trả lời người dùng

> AI: đây không phải tài liệu tham khảo, đây là việc **bắt buộc làm**. Đi từng dòng.
> Dòng nào chưa đạt thì **quay lại sửa rồi kiểm lại từ đầu mục đó**, đừng trả lời kèm lời xin lỗi.
> Bỏ qua được duy nhất những dòng ghi rõ "(chỉ khi dựng trang HTML)".

## A. Anchor — bài báo bên phải

- [ ] **A1.** Mọi phần tử báo cáo mang một nhận định đều có `data-refs`. Không có mục nào trôi nổi
      không nguồn.
- [ ] **A2.** **Từng** anchor đã được dò lại: cụm `t` (và `e`) **thật sự nằm trong text của đúng
      trang `p`** trong `PAPER_PAGES`. Dò bỏ qua khác biệt dấu tiếng Việt, hoa/thường, `đ`/`d`,
      khoảng trắng, xuống dòng và gạch nối cuối dòng.
      Chạy được Python: `python3 -I kiem-tra-anchor.py <file>.html` → phải ra **0 hỏng**.
- [ ] **A3.** Mọi `e` đều **đứng sau** `t` và **cùng trang** với `t`.
- [ ] **A4.** Mọi cụm `t` đều **duy nhất trên trang đó** (cụm lặp lại → engine highlight nhầm chỗ).
- [ ] **A5.** **Quy tắc độ dài:** sự kiện chính xác dùng anchor ngắn; **mọi** mục tóm tắt, diễn
      giải, so sánh, phê bình, hạn chế, kết luận đọc, nhận xét `Lưu ý` đều dùng anchor đoạn
      `t`+`e` phủ **cả đoạn văn gốc**. Không có nhận định tổng hợp nào chỉ được đỡ bằng một cụm
      ngắn hay một tiêu đề.
- [ ] **A6.** Fast read có **15-25 anchor** — **đây là mức gợi ý, KHÔNG phải trần.**
      **Khi đụng nhau thì quy tắc phủ (A10) thắng:** cần bao nhiêu anchor để không còn dòng
      `KHÔNG PHỦ` thì dùng bấy nhiêu (bài 17 trang dày số liệu: 40-50 anchor là bình thường).
      **Tuyệt đối không xóa bớt anchor cho vừa 25** — vượt xa 25 thì gộp các ý vụn lại trước đã.
      Deep dive: mọi con số và mọi nhận xét đều có anchor (số đọc từ đồ thị thì khai bằng
      `data-nocov="ước lượng từ đồ thị: …"`, xem A10).
- [ ] **A7.** Phần tử có nhiều anchor: anchor đoạn đứng **trước** (vì trang cuộn tới anchor đầu).
- [ ] **A8.** Mở từng mục tổng hợp ra đọc lại **đối chiếu với đoạn nó trỏ tới**: đoạn đó có thật sự
      đỡ được nhận định không? (Script chỉ chứng minh chữ tồn tại, không chứng minh nó đỡ nhận định.)
- [ ] **A9.** Số trang `p` là **thứ tự trang trong file PDF, đếm từ 1**, không phải số trang in trên
      giấy.
- [ ] **A10. (phủ)** **Mọi con số và mọi tên riêng in ra trong một mục đều nằm BÊN TRONG một
      highlight của chính mục đó.** Còn số trần → **thêm anchor thứ hai** (hoặc kéo dài `e`), chứ
      không bỏ mặc. Số chỉ chỗ (`tr. 2`, `Bảng 1`, `Mục 2.3`) thì không cần phủ; số **tự tính** thì
      ghi "tự tính" và đánh dấu `data-nocov="tự tính: …"`.
      Chạy được Python: script phải ra **0 dòng `KHÔNG PHỦ`**. Tên riêng script không kiểm được → tự rà.
- [ ] **A10b.** Số nằm trong `<details>` con **vẫn tính cho phần tử cha**: anchor của cha phải phủ cả
      số trong nhận xét con, hoặc đưa con số đó ra khỏi `<details>`.
- [ ] **A10c.** `data-nocov` chỉ dùng đúng **bốn** lý do, và phải ghi rõ lý do + liệt kê đúng các số
      được miễn: **tự tính** · **ước lượng từ đồ thị** · **nguồn ngoài bài** (năm/tập/số trang của bài
      liên quan) · **mã chỉ chỗ script không nhận** (`Run 10`, `Figure S1`, mã khối `B4`). Lý do nào
      khác là đang tự che lỗi.
- [ ] **A10d.** Nhớ rằng phép phủ chỉ là **so chuỗi sau chuẩn hóa**: `4` có thể "được phủ" nhờ nằm
      trong `14.53`. Script sạch **không** chứng minh con số có nguồn — vẫn phải tự nhìn lại từng số
      quan trọng xem nó thật sự nằm ở đâu trong bài.

## B. Con số và nguồn

- [ ] **B1.** **Mọi** con số trong báo cáo đều có trang kèm theo. Số nào không chỉ được ra trang thì
      đã **bị xóa khỏi báo cáo**, không phải để đó kèm chữ "khoảng".
- [ ] **B2.** Số bạn tự tính đều ghi **"tự tính"**. Số đọc từ đồ thị đều ghi **"ước lượng từ đồ thị"**
      kèm sai số đọc, và chỉ dùng để nói xu hướng.
- [ ] **B3.** Số trong báo cáo khớp số trong bài (chữ ↔ bảng ↔ tóm tắt). Chỗ nào bài tự mâu thuẫn
      thì đã nêu ra như một hạn chế.
- [ ] **B4.** Không có số, mức, chủng, cỡ mẫu nào do bạn nghĩ ra. Bài không nói → ghi "không báo cáo"
      hoặc một nhận xét `Thiếu`.
- [ ] **B5. (đối chiếu chéo — bắt buộc, làm TRƯỚC khi viết)** Đã liệt kê **mọi điều kiện thí nghiệm
      xuất hiện ở nhiều hơn một hình/bảng**, **kể cả điều kiện nền của dãy khảo sát một yếu tố trùng
      với một điểm thiết kế** (hai dãy một yếu tố luôn gặp nhau tại một điểm chung), và đã so từng
      con số. Chỗ nào lệch → **đã nêu ra như một phát hiện** trong báo cáo, không im lặng chọn một số.
- [ ] **B6. (xếp hạng)** Mọi "yếu tố ảnh hưởng mạnh nhất / khác biệt có ý nghĩa nhất / điều kiện tốt
      nhất" đều được **tính lại từ chính các con số trong bảng và thứ tự bảng/hình bày ra**, không lấy
      theo cách tác giả diễn đạt. Tính ra khác tác giả → đã ghi cả hai. Dữ liệu không cho phép so trực
      tiếp → **không xếp hạng**.
- [ ] **B7. (cực trị)** Mỗi "cao nhất / tốt nhất / lớn nhất" đã **gọi tên dãy số mà nó thuộc về**
      (vd. "cao nhất trong dãy khảo sát thời gian"). Và **cùng một đại lượng cho cùng một con số ở mọi
      chỗ** trong báo cáo lẫn trong chat; bài tự cho hai số khác nhau cho cùng một đại lượng → **đã nói
      thẳng ra như một phát hiện**, kèm cả hai số và vị trí.
- [ ] **B8. (hình)** Mọi khoảng/xu hướng chép từ phần chữ đã được **soi lại vào hình của nó tại TỪNG
      điểm được vẽ**. Không đọc được hình → đã ghi rõ **"giá trị chỉ lấy từ phần chữ, chưa đối chiếu
      được với hình"**.

## B+. Trích dẫn, chỗ thiếu, hình (bổ sung)

- [ ] B9. Mọi cụm trong ngoặc kép / mọi câu "bài nói rằng" đã được tìm thấy nguyên văn trong text đã trích (3e).
- [ ] B10. Mọi câu "không nêu / không báo cáo" đã tìm bằng ≥ 2 từ khóa trên toàn bài, kể cả mục thống kê và chú thích hình (3f).
- [ ] B11. Phân biệt "bài không nêu" với "bài không làm"; chỉ viết vế sau khi bài nói rõ (3f).
- [ ] B12. Không hình nào bị bỏ qua không lý do; hình không có số thì đọc thành ước lượng có nhãn, hoặc khai báo là chưa kiểm được (3g).
- [ ] B13. Báo cáo có dòng khai báo phạm vi: mục nào của bài chưa được soi (4.1).

- [ ] B13b. **Từng thông số được gọi là "tối ưu" (đọc từ TÓM TẮT trước) đã được kiểm: có khảo sát / giữ cố định / không nhắc tới.** Thông số cố định mà bị gọi là tối ưu → đưa vào Hạn chế, neo cả hai chỗ (3g+).
- [ ] B14. Chỉ số trên/dưới đã khôi phục: 10⁷ chứ không phải 107, R², ABTS⁺, Na₂CO₃ (3h).
- [ ] B15. Mọi câu về độ nhạy đã tính từ phương trình hồi quy, ghi "tự tính", nêu mức lệch (3i).
- [ ] B16. Không nhầm "tối ưu ngoài miền" với "miền bỏ sót điểm tốt hơn"; điểm dừng nội tại gọi đúng tên (3j).
- [ ] B17. Không mô tả cột "ns" bằng động từ chỉ tác dụng (3k).
- [ ] B18. Đã đối chiếu với bản trước: không phát hiện đúng nào bị rụng (3l).
- [ ] B19. Bài liên quan đủ mới và cùng đối tượng, hoặc nói rõ vì sao vẫn đáng đọc (mục 6).

## C. Trần khẳng định

- [ ] **C1.** Không nhận định nào vượt quá mức thiết kế cho phép (in vitro ≠ hiệu quả lâm sàng;
      tương quan ≠ nhân quả; không có dữ liệu cơ chế trực tiếp → cơ chế chỉ là "đề xuất").
- [ ] **C2.** Giá trị ở mức **thấp nhất / cao nhất đã khảo sát** được viết là biên (`≤` / `≥`),
      **không** gọi là "tối ưu", **không** dùng để tính gấp mấy lần.
- [ ] **C3.** Khác biệt nằm trong sai số thường gặp của phương pháp **không** được gọi là cải thiện.
- [ ] **C4.** Từ "tất cả / luôn / mọi điều kiện": đã kiểm từng mẫu và đã nêu rõ ngoại lệ.
- [ ] **C5.** Điều tác giả khẳng định và điều bạn đánh giá được tách bạch; **mọi** nhận định riêng
      của bạn có nhãn **"đánh giá riêng"**. **Mọi câu dùng kiến thức từ ngoài bài** (kinh nghiệm ngành,
      "phương pháp này thường…", một ngưỡng quy định, một bài khác) đều **hoặc** có nhãn
      `đánh giá riêng`, **hoặc** dẫn đúng một nguồn bạn đã mở ra xem — không có cái nào trôi nổi.
- [ ] **C6.** Cùng một mẫu/điều kiện không có hai cách giải thích mâu thuẫn ở hai chỗ khác nhau.
- [ ] **C7.** Không kết quả chính nào mâu thuẫn với một hạn chế đã liệt kê.
- [ ] **C8. (so với đối chứng)** Mỗi chỗ bài so với **đối chứng hoặc mẫu/chất đối chiếu**, báo cáo đã
      **mang theo đúng lời dè dặt của chính tác giả** về so sánh đó (vd. "khác biệt không có ý nghĩa
      thống kê **không** chứng minh hiệu lực tương đương") **và** kết quả yếu hơn mà tác giả nêu — nằm
      ngay cùng chỗ với con số, không bị đẩy đi nơi khác, không bị lược đi.
- [ ] **C9. (giải thích thay thế)** Cách giải thích mà bài **không** có dữ liệu để đỡ được viết thành
      **câu hỏi** (`cần hỏi lại có phải …?`), **không** viết thành khả năng ("có thể do…", "nhiều khả
      năng là…"). Không có câu nào xếp hạng khả năng mà không có dữ liệu.
- [ ] **C10. (tên riêng & viết tắt)** **Từng** chữ viết tắt chỉ được mở ra theo **đúng định nghĩa của
      chính bài**, và chỗ định nghĩa đó **đã được neo anchor**; bài không định nghĩa → giữ nguyên chữ
      viết tắt. **Từng** tên riêng (hợp chất, chủng/dòng tế bào, chất đối chứng dương, dung môi, thiết
      bị, phần mềm, bộ kit, cơ sở) đã được **tìm lại trong text đã trích**. Tìm không ra → **bỏ ra khỏi
      báo cáo hoặc ghi "bài không nêu"**, tuyệt đối không đoán và không "sửa cho đúng chuẩn".

## D. Đủ mục

- [ ] **D1.** Có chip **lăng kính** ở đầu trang.
- [ ] **D2.** **Phán quyết** có mặt và đúng một trong ba: **ĐỌC KỸ / ĐỌC LƯỚT / BỎ QUA**, kèm lý do
      và chỉ rõ nên xem mục/hình/bảng nào.
- [ ] **D3.** **Hạn chế** có 3-5 mục, gồm **cả** hạn chế tác giả nêu **lẫn** hạn chế bạn tự thấy
      (mục của bạn có nhãn "đánh giá riêng").
- [ ] **D4.** Có **Độ mạnh bằng chứng** (Mạnh / Trung bình / Yếu) kèm một dòng lý do.
- [ ] **D5.** Có **TL;DR**, **Vấn đề & cách tiếp cận**, **Kết quả chính** (3-4 ý có số và vị trí),
      **Điểm mới**.
- [ ] **D6.** Có **Đào sâu tiếp?** với 3-4 lựa chọn đánh số, giống hệt danh sách bạn nêu trong chat.
- [ ] **D7.** Có dòng "Chỉ mang tính thông tin, không phải tư vấn y khoa hay kê đơn."
- [ ] **D8.** (Deep dive) Hình thức **chính** của phần đó đã dựng và luôn hiển thị; nhận xét nằm
      trong mục thu gọn, mặc định đóng; mục thêm người dùng **không** chọn thì **không** dựng.
- [ ] **D9.** (Deep dive) Dải "Từ Fast Read" khớp với fast read; có gì đổi thì đã sửa **và** đã nói
      với người dùng là đổi gì.

## E. Bài liên quan

- [ ] **E1.** Đúng **3 bài**, xếp hạng 1-3, mỗi bài đủ **4 cột sao** (Liên quan, Phổ biến, Mới,
      Đáng đọc) + một dòng lý do gắn với lỗ hổng của bài này, + tác giả và năm.
- [ ] **E2.** **Từng bài đều đã thấy trong kết quả tìm kiếm hoặc đã mở ra xem.** Không có bài nào
      viết ra từ trí nhớ. Bài nào bài đang đọc có trích thì ghi "đã trích trong bài".
- [ ] **E2b.** **Nhan đề và TOÀN BỘ tên tác giả được chép lại từ chính bản ghi bạn đã mở**, đúng chính
      tả, đúng thứ tự, **không bỏ sót tác giả nào**. **Không một tên tác giả nào viết theo trí nhớ.**
      Nhớ mang máng mà không mở được bản ghi → **đã bỏ bài đó ra khỏi danh sách**.
- [ ] **E3.** Không tra cứu được → đã **nói thẳng** là không đề xuất được, và thay bằng 3-5 tài liệu
      tham khảo **ngay trong bài**. (Thà thiếu còn hơn bịa — một tên bài bịa là hỏng cả công cụ.)

## F. File trả về (chỉ khi dựng trang HTML)

- [ ] **F1.** Không còn chỗ `{{...}}` nào chưa thay — tìm `{{` trong file, phải không còn kết quả.
- [ ] **F2.** `PAPER_PAGES` **không rỗng**, số phần tử đúng bằng số trang bạn dán, **phần tử đầu
      tiên là trang 1**, không lệch trang. **Từng** phần tử đều có text (không phần tử rỗng).
- [ ] **F2b. (dán trước, nguyên văn)** Toàn văn bài báo đã được dán vào template **TRƯỚC** khi viết báo
      cáo, **đủ, theo đúng thứ tự đọc, từng trang một**: **không gộp, không cắt ngắn, không đảo thứ tự,
      không tóm tắt, và không dựng lại từ những gì bạn đã rút ra.** (Trang không trích dẫn trong bài quá
      dài → đúng một dòng giữ chỗ `[trang N — không trích dẫn trong báo cáo]`, **không** phải bản tóm tắt.)
- [ ] **F2c. (đuôi trang)** Đã đọc lại từng trang trong file: text trang N **kết thúc đúng chỗ trang N
      của bản gốc kết thúc** (câu cuối trọn vẹn, câu đầu trang N+1 nối tiếp được). Cụt giữa câu → dán sót,
      đã quay lại dán bù.
- [ ] **F3.** Text dán vào `PAPER_PAGES` đã escape đúng bốn thứ: `\` → `\\`, `` ` `` → `` \` ``,
      `${` → `\${`, `</script` → `<\/script`.
- [ ] **F4.** Chỉ **một** file `.html`, **không** tham chiếu ra mạng (tìm `http://` và `https://`
      trong file — chỉ được còn trong link DOI của phần bài liên quan, trong báo cáo, **không**
      được có trong `<script src>` hay `<link href>`).
- [ ] **F5.** CSS riêng chỉ dùng token màu của template, không sửa `.dr-*` và bố cục
      `#dr-left/#dr-right`. Render lại `#dr-left` thì có gọi `DualRead.rescan()`.
- [ ] **F6.** Nói cho người dùng biết tên file và cách mở (nháy đúp, không cần mạng).

## G. Nếu không tạo được file

- [ ] **G1.** Đã in **toàn bộ** HTML trong **một** khối code, không cắt khúc, không có `...`,
      kèm dòng hướng dẫn lưu thành `bao-cao.html`.
- [ ] **G1b. (chỉ dán chữ được, không nhận file)** Đã hướng dẫn người dùng đường B2 mục 9 bằng lời
      **ngắn để họ dán lại được**: dán file hướng dẫn trước → dán bài báo **từng phần, mở đầu bằng
      `TRANG N:`** → gõ `hết bài — fast read` → AI trả **một khối code duy nhất** ở cuối. Và đã **không
      phân tích gì về nội dung trước khi nhận đủ bài**, chỉ đáp "đã nhận trang N".
- [ ] **G2.** Cả khối code cũng không in nổi → đã trả báo cáo **Markdown** đủ mọi mục, **mỗi nhận
      định kèm số trang + câu trích nguyên văn** dạng `(tr. 2: "…")`, và đã nói rõ vì sao chưa dựng
      được trang.

## H. Vòng lặp tự kiểm (mục 8.1 của README)

- [ ] **H1.** Đã chạy hết checklist này **và** script (nếu chạy được code), đã **sửa rồi chạy lại** từ
      đầu mục vừa sửa, cho tới khi không còn dòng nào chưa đạt.
- [ ] **H2.** Trong chat đã **nói ra mình kiểm những gì**, 2-4 dòng, **gọi tên từng phép kiểm và kết
      quả** (vd. "dò lại 22 anchor: 0 hỏng · đối chiếu Bảng 1 ↔ Bảng 2 tại điểm chung: khớp · tính lại
      thứ hạng hai yếu tố từ Bảng 1-2"). "Đã kiểm kỹ" không tính.
- [ ] **H3.** Đã **nói thẳng những gì KHÔNG kiểm được**, thành danh sách riêng: hình không đọc được
      bằng số · trang chưa có text · tên riêng không tra lại được · không có công cụ tìm kiếm · số chỉ
      có trong phần chữ. Không giấu trong câu chữ, không bỏ qua.
