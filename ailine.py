#!/usr/bin/env python3
# 글 칸 밑의 한 줄: AI가 먼저 답하고, 쓴 글이 어디로 가는가
#   쓰기: python3 ailine.py <docs 폴더>   (두 번 돌려도 같다 · 글을 고치고 다시 돌리면 줄이 바뀐다)
#   build.py 의 맨 끝에서도 부른다. 사실이 바뀌면(답하는 이 · 보내는 곳) 이 글부터 고친다.
import json
import os
import re
import sys

LINE = {
    "ko": "먼저 AI(Claude)가 답합니다. 쓰신 글은 서울에 있는 서버에 남고, AI가 답할 때 미국 회사 Anthropic으로 전해집니다. 저희 쪽 사람도 읽을 수 있습니다. 여권 번호와 카드 번호는 쓰지 마세요.",
    "ja": "最初にお返事するのはAI（Claude）です。書いた文章はソウルにあるサーバーに残り、AIがお返事するときに米国の会社Anthropicへ送られます。スタッフが読むこともあります。パスポート番号やカード番号は書かないでください。",
    "en": "An AI (Claude) answers first. What you write is kept on a server in Seoul and, when the AI answers, is sent to Anthropic, a company in the United States. Someone on our team may also read it. Please do not write passport or card numbers.",
    "zh-hant": "最先回覆您的是 AI（Claude）。您寫的內容會保存在首爾的伺服器上，AI 回覆時會傳送給美國公司 Anthropic。我們的人員也可能閱讀。請不要寫護照號碼或信用卡等卡號。",
    "zh-hans": "最先回复您的是 AI（Claude）。您写的内容会保存在首尔的服务器上，AI 回复时会发送给美国公司 Anthropic。我们的人员也可能阅读。请不要写护照号码或信用卡等卡号。",
    "th": "AI (Claude) จะเป็นผู้ตอบก่อน ข้อความที่คุณเขียนจะเก็บไว้บนเซิร์ฟเวอร์ในกรุงโซล และเมื่อ AI ตอบ ข้อความจะถูกส่งไปยัง Anthropic บริษัทในสหรัฐอเมริกา เจ้าหน้าที่ของเราอาจอ่านข้อความด้วย กรุณาอย่าเขียนหมายเลขหนังสือเดินทางหรือหมายเลขบัตรเครดิต/เดบิต",
}
MARK = 'class="note ai"'
OLD = re.compile(r'\n<p class="note ai"[^>]*>.*?</p>')
VAR = re.compile(r"var AI=\{.*?\};\n")
SET = "$('ai').textContent=AI[lang];\n  "
BTNS = re.compile(r'(<textarea id="q".*?<div class="btns">.*?</div>)', re.S)


def put(s, lang):
    if 'id="q"' not in s:
        return s
    if lang in LINE:
        s = OLD.sub("", s)
        return BTNS.sub(lambda m: "%s\n<p %s>%s</p>" % (m.group(1), MARK, LINE[lang]), s, count=1)
    if "var T={" in s and "$('home').textContent=L.home;" in s:      # 대화 장: 말은 대화를 읽은 뒤에 정해진다
        s = VAR.sub("", OLD.sub("", s)).replace(SET, "")
        s = BTNS.sub(lambda m: '%s\n<p %s id="ai"></p>' % (m.group(1), MARK), s, count=1)
        s = s.replace("var T={", "var AI=%s;\nvar T={" % json.dumps(LINE, ensure_ascii=False), 1)
        return s.replace("$('home').textContent=L.home;", SET + "$('home').textContent=L.home;", 1)
    return s


def main(docs):
    n, miss = 0, []
    for root, _, files in os.walk(docs):
        if "index.html" not in files:
            continue
        p = os.path.join(root, "index.html")
        with open(p, encoding="utf-8", newline="") as h:
            s = h.read()
        t = put(s, os.path.relpath(p, docs).split(os.sep)[0])
        if 'id="q"' in t and t.count(MARK) != 1:
            miss.append(p)
        if t != s:
            with open(p, "w", encoding="utf-8", newline="") as h:
                h.write(t)
            n += 1
    print("줄을 얹은 장 %d" % n)
    if miss:
        sys.exit("글 칸이 있는데 줄이 없는 장: %s" % miss)


if __name__ == "__main__":
    main(sys.argv[1])
