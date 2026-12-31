#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra một trang dual-read đã dựng xong (TÙY CHỌN, chỉ cần Python 3, không thư viện ngoài).

    python3 -I kiem-tra-anchor.py bao-cao.html

Trang đó phải là file do template-dual-read.html sinh ra: toàn văn bài báo nằm ngay
trong file, ở mảng `window.PAPER_PAGES = [ ... ]`. Script dùng ĐÚNG quy tắc chuẩn hóa
của engine (NFKD -> bỏ dấu tổ hợp -> đ/Đ->d -> thường -> bỏ khoảng trắng và gạch nối),
nên kết quả khớp với những gì trang web sẽ highlight.

Ba phép kiểm:
  1. CÓ THẬT   — mọi anchor `t` (và `e`) có thật sự nằm trong text của đúng trang `p`.
  2. PHỦ SỐ    — (quy tắc 10) mọi con số in ra trong một mục báo cáo đều phải nằm BÊN TRONG
                 một highlight của chính mục đó. Số nào không được phủ -> dòng `KHÔNG PHỦ`:
                 thêm anchor thứ hai cho mục đó, đừng để số trần.
                 Bỏ qua: số chỉ chỗ ("tr. 2", "Bảng 1", "Mục 2.3", "Hình 4") vì đó là chỉ dẫn
                 vị trí, không phải dữ liệu. Số bạn TỰ TÍNH (không có trong bài) thì đánh dấu
                 `data-nocov="tự tính: ..."` trên mục đó — script sẽ liệt kê ra để bạn tự chịu
                 trách nhiệm, chứ không coi là lỗi.
  3. TRANG     — mỗi trang trong PAPER_PAGES phải có text, và không được trông như bị cắt
                 giữa câu (cảnh báo, không phải lỗi).

Thoát mã 1 nếu còn anchor hỏng hoặc còn số không được phủ.
AI nào không chạy được code thì bỏ qua file này và tự kiểm bằng checklist-tu-kiem.md.
"""
import html as H
import json
import re
import sys
import unicodedata
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.category(c).startswith("M"))
    s = s.replace("đ", "d").replace("Đ", "d").lower()
    return re.sub(r"[\s\u00ad\u2010\u2011\u2012\u2013\u2014-]+", "", s)


def read_pages(src: str):
    """Lấy mảng PAPER_PAGES (các chuỗi template `...`) ra khỏi file HTML."""
    m = re.search(r"window\.PAPER_PAGES\s*=\s*\[", src)
    if not m:
        sys.exit("Không thấy window.PAPER_PAGES trong file. Đây có phải trang dual-read không?")
    i, depth, out, cur = m.end(), 1, [], None
    while i < len(src) and depth:
        ch = src[i]
        if cur is None:
            if ch == "`":
                cur, i = [], i + 1
                continue
            if ch == "]":
                depth -= 1
            elif ch == "[":
                depth += 1
            i += 1
            continue
        if ch == "\\" and i + 1 < len(src):          # \` \\ \$ ...
            cur.append(src[i + 1]); i += 2; continue
        if ch == "`":
            out.append("".join(cur)); cur = None; i += 1; continue
        cur.append(ch); i += 1
    return out


ANCHOR = re.compile(
    r'\{\s*"?p"?\s*:\s*(\d+)\s*,\s*"?t"?\s*:\s*"((?:[^"\\]|\\.)*)"'
    r'(?:\s*,\s*"?e"?\s*:\s*"((?:[^"\\]|\\.)*)")?'
)

# số: 18,4 · 0,998 · 10 · 2,5.3 — dấu phẩy thập phân kiểu Việt Nam được giữ nguyên
NUMBER = re.compile(r"\d+(?:[.,]\d+)*")
# số chỉ chỗ trong bài, không phải dữ liệu
LOCATOR = re.compile(
    r"(?:tr\.|trang|bảng|hình|biểu\s*đồ|sơ\s*đồ|mục|phần|chương|phụ\s*lục|"
    r"table|figure|fig\.|section|sec\.|appendix|eq\.?|phương\s*trình)\s*"
    r"\d+(?:[.,\u2010-\u2015-]\d+)*", re.I)


def locate(page_norm: str, t: str, e: str):
    if not t:
        return None
    a = page_norm.find(t)
    if a < 0:
        return None
    if not e:
        return (a, a + len(t))
    b = page_norm.find(e, a)
    return None if b < 0 else (a, b + len(e))


class Items(HTMLParser):
    """Gom mọi phần tử có data-refs: nhãn, danh sách anchor, và text nhìn thấy được."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items, self.stack, self.open = [], [], []

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        a = dict(attrs)
        self.stack.append(tag)
        if "data-refs" in a:
            self.open.append({
                "depth": len(self.stack),
                "label": (a.get("data-label") or "").strip(),
                "refs": a.get("data-refs") or "",
                "nocov": a.get("data-nocov"),
                "nocov_nums": bool(NUMBER.search(a.get("data-nocov") or "")),
                "text": [],
            })

    def handle_startendtag(self, tag, attrs):
        return

    def handle_endtag(self, tag):
        while self.open and self.open[-1]["depth"] > len(self.stack):
            self.items.append(self.open.pop())
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        elif tag in self.stack:                      # thẻ đóng lệch: tua về
            while self.stack and self.stack.pop() != tag:
                pass
        while self.open and self.open[-1]["depth"] > len(self.stack):
            self.items.append(self.open.pop())

    def handle_data(self, data):
        for it in self.open:
            it["text"].append(data)

    def close(self):
        super().close()
        while self.open:
            self.items.append(self.open.pop())


def coverage(items, pages, errors):
    """Quy tắc 10: mọi con số trong một mục phải nằm trong một highlight của chính mục đó."""
    skipped, checked_nums = [], 0
    for it in items:
        label = it["label"] or " ".join("".join(it["text"]).split())[:40] or "(không nhãn)"
        body = " ".join("".join(it["text"]).split())
        if it["nocov"] is not None and not it.get("nocov_nums"):
            if NUMBER.search(LOCATOR.sub(" ", body)):
                skipped.append(f'  {label}: {it["nocov"] or "(không ghi lý do)"}')
            continue
        nums = NUMBER.findall(LOCATOR.sub(" ", body))
        # data-nocov liệt kê số cụ thể ("tự tính: 15.5, 13.0") -> chỉ bỏ qua đúng những số đó
        declared = set(NUMBER.findall(it["nocov"] or "")) if it.get("nocov_nums") else set()
        if declared:
            nums = [n for n in nums if n not in declared]
        if not nums:
            continue
        try:
            refs = json.loads(it["refs"]) or []
        except Exception:
            errors.append(f"KHÔNG ĐỌC ĐƯỢC data-refs [{label}]: {it['refs'][:60]}")
            continue
        spans = []
        for ref in refs:
            if not isinstance(ref, dict):
                continue
            pg = pages.get(ref.get("p"), "")
            hit = locate(pg, norm(str(ref.get("t", ""))), norm(str(ref.get("e") or "")))
            if hit:
                spans.append(pg[hit[0]:hit[1]])
        for n in nums:
            checked_nums += 1
            nn = norm(n)
            if not any(nn in sp for sp in spans):
                errors.append(f'KHÔNG PHỦ [{label}]: số "{n}" không nằm trong highlight nào '
                              "của mục này — thêm một anchor phủ nó")
    if skipped:
        print("BỎ QUA PHỦ SỐ (data-nocov — bạn phải tự chịu trách nhiệm, số tự tính "
              'phải ghi "tự tính" trong báo cáo):\n' + "\n".join(skipped))
    return checked_nums


END_OK = tuple('.!?…:;)]"»”’\'')
TAIL_FOOTER = re.compile(r"(https?://\S+|www\.\S+|doi\.org/\S+)\s*$", re.I)


def page_checks(raw_pages):
    """Cảnh báo (không phải lỗi): trang rỗng, hoặc text trang có vẻ bị cắt giữa câu."""
    warn = []
    for i, t in enumerate(raw_pages, 1):
        s = (t or "").strip()
        if not s:
            warn.append(f"CẢNH BÁO trang {i}: không có text — dán thiếu trang này?")
            continue
        if re.fullmatch(r"\[[^\]]*\]", s):           # dòng giữ chỗ "[trang N — không trích dẫn]"
            continue
        s = TAIL_FOOTER.sub("", s).strip() or s   # bỏ footer URL/DOI chạy chân trang
        if not s.endswith(END_OK):
            warn.append(f'CẢNH BÁO trang {i}: text kết thúc bằng "…{s[-38:]}" — có vẻ bị cắt '
                        "giữa câu; kiểm lại xem có dán hết trang nguồn không")
    return warn


def main() -> int:
    path = sys.argv[1] if len(sys.argv) > 1 else "bao-cao.html"
    raw = open(path, encoding="utf-8").read()
    raw_pages = read_pages(raw)
    pages = {i + 1: norm(t) for i, t in enumerate(raw_pages)}
    if not pages:
        sys.exit("PAPER_PAGES rỗng: chưa dán toàn văn bài báo vào trang.")

    src = H.unescape(raw)
    anchors = ANCHOR.findall(src)
    bad = long_ = 0
    passages = 0
    short_no_num = []
    for p, t, e in anchors:
        t_n = norm(json.loads('"%s"' % t))
        e_n = norm(json.loads('"%s"' % e)) if e else ""
        passages += bool(e)
        hit = locate(pages.get(int(p), ""), t_n, e_n)
        if not hit:
            bad += 1
            elsewhere = [q for q in pages if locate(pages[q], t_n, e_n)]
            print(f'HỎNG tr.{p}: "{t}"' + (f' ... "{e}"' if e else "")
                  + f"  -> thực ra nằm ở {elsewhere or 'không trang nào'}")
        elif e and hit[1] - hit[0] > 1800:
            long_ += 1
            print(f'DÀI tr.{p}: "{t}" ... "{e}" phủ {hit[1]-hit[0]} ký tự; '
                  "chỉ giữ đúng đoạn mà nhận định dùng tới")
        elif not e and not re.search(r"\d", t):
            short_no_num.append(f'tr.{p}: "{t}"')
    if short_no_num:
        print("ANCHOR NGẮN KHÔNG CÓ SỐ — chỉ là NHẮC, không phải lỗi (tiêu đề, tên tác giả, "
              "tên phương pháp và CÂU TRÍCH NGUYÊN VĂN thì dùng anchor ngắn là đúng, nhất là khi nó "
              "đứng sau một anchor đoạn trong cùng một mục; chỉ NHẬN ĐỊNH TỔNG HỢP mới bắt buộc "
              'dùng anchor đoạn có "e"):\n  ' + "\n  ".join(short_no_num))

    # --- phủ số (quy tắc 10) ---
    parser = Items()
    parser.feed(raw)
    parser.close()
    uncovered = []
    nnum = coverage(parser.items, pages, uncovered)
    for line in uncovered:
        print(line)

    # --- kiểm từng trang ---
    for line in page_checks(raw_pages):
        print(line)

    print(f"\n{len(pages)} trang · {len(parser.items)} mục có anchor · đã kiểm {len(anchors)} anchor "
          f"({passages} anchor đoạn, {len(anchors)-passages} anchor ngắn) · {bad} hỏng, {long_} quá dài "
          f"· đã kiểm {nnum} con số, {len(uncovered)} không phủ")
    if len(anchors) < 15:
        print("CẢNH BÁO: dưới 15 anchor — fast read cần 15-25 anchor.")
    if passages == 0 and anchors:
        print('CẢNH BÁO: không có anchor đoạn nào ("e") — mọi nhận định tổng hợp đang thiếu ngữ cảnh.')
    return 1 if (bad or uncovered) else 0


if __name__ == "__main__":
    sys.exit(main())
