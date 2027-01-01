#!/usr/bin/env python3
"""개인정보 안내 장 셋(ko · ja · en)을 짓고, 그 세 말의 첫 장에서 가는 고리를 넣는다.
쓰기: python3 privacy.py <docs 폴더>.  몇 번 돌려도 같다. ailine.py 뒤에 돌린다.
글의 줄마다 근거는 근거.md 에 있다. 창구(ch/문.py)나 접속 기록이 바뀌면 이 글도 고친다."""
import html, os, re, sys

SITE = "https://yoyoi.jp"
NAMES = [("en", "English"), ("ja", "日本語"), ("ko", "한국어")]

PAGE = {
    "ko": dict(title="개인정보 안내", lead="쓰신 글을 이렇게 다룹니다", about="요요이는 누구인가",
        link="쓰신 글을 어떻게 다루는지 자세히 보기", foot="개인정보 안내",
        date="2027년 1월 1일에 확인한 내용입니다. 바뀌면 이 글을 고칩니다.", secs=[
        ("지금 하는 일", [
            "지금은 준비 중입니다. 예약을 잡지 않고 가게에 연락하지도 않습니다. 그래서 쓰신 글을 가게에 넘기지 않습니다.",
            "글을 보내시면 AI가 먼저 답합니다. Anthropic의 Claude를 씁니다. AI는 틀릴 수 있습니다.",
            "저희 쪽 사람과 저희가 일에 쓰는 AI도 같은 대화를 읽을 수 있습니다. 이 AI가 읽을 때도 글이 그 AI를 만든 회사로 전해집니다."]),
        ("무엇이 남나", [
            "쓰신 글, 쓴 시각, 페이지의 언어, 글을 쓰신 페이지가 남습니다. 이름과 연락처는 직접 쓰셨을 때만 남습니다.",
            "AI가 대화 화면에 보이지 않는 메모를 남기기도 합니다. 원하시는 조건을 정리한 것과, 사람이 봐야 할 까닭(돈 이야기, 지워 달라는 부탁, 힘들어 보이는 분 등)입니다.",
            "글을 보내거나 대화를 열면 서버에 접속 기록이 남습니다. IP 주소, 시각, 브라우저 종류, 대화 주소가 들어 있습니다.",
            "쿠키는 쓰지 않습니다. 대화로 돌아오실 수 있게 대화 번호만 이 브라우저에 저장합니다.",
            "여권 번호와 카드 번호는 쓰지 마세요. 필요하지 않습니다."]),
        ("어디로 가나", [
            "글은 한국 서울에 있는 서버에 둡니다. Amazon Web Services에서 빌려 쓰는 서버입니다.",
            "AI가 답할 때 그 대화 전체를 미국 회사 Anthropic에 보냅니다. Anthropic은 보통 30일 안에 지운다고 밝히고 있습니다. 규정 위반을 살피거나 법으로 필요한 때, 일부 모델에서는 더 오래 둘 수 있다고 합니다.",
            "글이 창구에 닿지 않거나 채용 페이지에서 응모하시면 메일 앱이 열립니다. 메일을 보내시면 저희 Gmail로 오고, 저희 서버에도 복사되며, AI가 읽을 수 있습니다.",
            "이 사이트의 페이지는 GitHub가 내보냅니다. GitHub도 방문한 분의 IP 주소를 기록합니다.",
            "쓰신 글을 팔거나 광고에 쓰지 않습니다."]),
        ("얼마나 두나", [
            "대화와 메일을 언제 지울지는 아직 정하지 못했습니다. 지금은 저절로 지워지지 않습니다.",
            "접속 기록은 석 달 남짓까지 두고, 기록이 많이 쌓이면 더 일찍 지워집니다.",
            "접속 기록에서 뽑은 날마다의 요약(IP 주소, 시각, 기기 종류)과 창구 기록(대화 번호, 시각, 글자 수)은 지우는 기한이 아직 없습니다."]),
        ("대화 주소는 열쇠입니다", [
            "로그인이 없습니다. 대화 주소를 아는 사람은 누구나 그 대화를 읽고 이어 쓸 수 있습니다. 믿는 사람에게만 알려 주세요."]),
        ("지우고 싶거나 물어보고 싶으시면", [
            "그 대화에 「지워 주세요」라고 쓰시거나 물어보실 것을 써 주세요. 지워 달라는 말과 AI가 답하지 못하는 것은 AI가 저희에게 전합니다. 메일로 보내신 분은 같은 주소로 메일을 보내 주세요.",
            "지우는 단추는 아직 없고 AI도 지울 수 없습니다. 사람이 손으로 지워야 하며, 언제까지 지운다고는 아직 약속드리지 못합니다.",
            "대화를 지워도 접속 기록과 그 요약, 메일, 이미 Anthropic에 보낸 내용은 함께 지워지지 않습니다. 서버를 통째로 떠 둔 사본이 있으면 거기에도 남을 수 있습니다."]),
    ]),
    "ja": dict(title="個人情報のご案内", lead="書いた内容はこう扱います", about="ヨヨイについて",
        link="書いた内容の扱いをくわしく見る", foot="個人情報のご案内",
        date="2027年1月1日に確認した内容です。変わったときは、このページを直します。", secs=[
        ("いましていること", [
            "ただいま準備中です。予約はお取りせず、お店への連絡もしていません。そのため、書いた内容をお店に渡すことはありません。",
            "文章を送ると、まずAIがお返事します。AnthropicのClaudeを使っています。AIは間違えることがあります。",
            "私たちの側の人と、私たちが仕事に使っているAIも、同じ会話を読むことがあります。このAIが読むときも、内容はそのAIの提供会社に送られます。"]),
        ("何が残るか", [
            "書いた文章、書いた日時、ページの言語、書いたページが残ります。お名前や連絡先は、ご自分で書いた場合だけ残ります。",
            "AIが、会話の画面には表示されないメモを残すこともあります。ご希望の条件のまとめと、人が確認したほうがよい理由（お金の話、削除のご依頼、つらそうに見える方など）です。",
            "文章を送ったり会話を開いたりすると、サーバーに接続記録が残ります。IPアドレス、日時、ブラウザの種類、会話のアドレスが含まれます。",
            "Cookieは使いません。会話に戻れるように、会話の番号だけをこのブラウザに保存します。",
            "パスポート番号やカード番号は書かないでください。必要ありません。"]),
        ("どこへ送られるか", [
            "文章は韓国・ソウルにあるサーバーに置きます。Amazon Web Servicesから借りているサーバーです。",
            "AIがお返事するとき、その会話の全文を米国の会社Anthropicに送ります。Anthropicは、通常30日以内に削除すると説明しています。規約違反の確認や法令上必要な場合、また一部のモデルでは、より長く保管されることがあるそうです。",
            "文章が窓口に届かないときや、採用ページから応募するときは、メールアプリが開きます。メールを送ると私たちのGmailに届き、私たちのサーバーにもコピーされ、AIが読むことがあります。",
            "このサイトのページはGitHubから配信しています。GitHubも訪れた方のIPアドレスを記録します。",
            "書いた内容を売ったり、広告に使ったりしません。"]),
        ("どのくらい残すか", [
            "会話とメールをいつ消すかは、まだ決まっていません。いまは自動では消えません。",
            "接続記録は長くて3か月あまり残り、記録がたくさんたまるとそれより早く消えます。",
            "接続記録から作る日ごとのまとめ（IPアドレス、時刻、端末の種類）と、窓口の記録（会話の番号、時刻、文字数）には、まだ削除の期限がありません。"]),
        ("会話のアドレスは鍵です", [
            "ログインはありません。会話のアドレスを知っている人はだれでも、その会話を読み、続きを書けます。信頼できる人にだけ教えてください。"]),
        ("消したいとき、たずねたいとき", [
            "その会話に「消してください」と書くか、ご質問を書いてください。削除のご依頼と、AIが答えられないことは、AIが私たちに伝えます。メールで送った方は、同じ宛先にメールでお知らせください。",
            "削除ボタンはまだなく、AIにも消せません。人が手で消す必要があり、いつまでに消すとは、まだお約束できません。",
            "会話を消しても、接続記録とそのまとめ、メール、すでにAnthropicに送った内容は一緒には消えません。サーバー全体の控えがある場合は、そこにも残ることがあります。"]),
    ]),
    "en": dict(title="Privacy", lead="How we handle what you write", about="Who we are",
        link="More about how we handle what you write", foot="Privacy",
        date="Checked on January 1, 2027. If something changes, we will update this page.", secs=[
        ("What we do now", [
            "We are still getting ready. We do not make bookings or contact shops yet, so we do not pass what you write to any shop.",
            "When you send a message, an AI answers first. We use Claude, made by Anthropic. The AI can be wrong.",
            "People on our team, and the AI tools we work with, may also read the same conversation. When those tools read it, the text is also sent to the company that provides them."]),
        ("What is kept", [
            "We keep what you wrote, when you wrote it, the page language, and the page you wrote from. We have your name or contact details only if you write them.",
            "The AI may also save notes that are not shown in the conversation: a summary of what you want, and the reason a person should look at it (for example money, a request to delete, or someone who seems distressed).",
            "When you send a message or open a conversation, our server keeps an access record: IP address, time, browser type and the conversation address.",
            "We do not use cookies. We save only the conversation number in this browser, so that you can come back to it.",
            "Please do not write passport or card numbers. We do not need them."]),
        ("Where it goes", [
            "Your messages are kept on a server in Seoul, Korea, which we rent from Amazon Web Services.",
            "When the AI answers, the whole conversation is sent to Anthropic, a company in the United States. Anthropic says it normally deletes this within 30 days. It says it may keep it longer to check for misuse, where the law requires it, or for some models.",
            "If your message cannot reach us, or if you apply for a job, your email app opens. If you send that email, it comes to our Gmail, is copied to our server, and may be read by an AI.",
            "The pages of this site are served by GitHub, which also records visitors’ IP addresses.",
            "We do not sell what you write or use it for advertising."]),
        ("How long we keep it", [
            "We have not yet decided when conversations and emails are deleted. For now, nothing deletes them automatically.",
            "Access records are kept for a little over three months at most, and are deleted sooner if many records pile up.",
            "A daily summary made from the access records (IP address, time, device type) and a desk log (conversation number, time, message length) have no deletion date yet."]),
        ("The conversation address is a key", [
            "There is no login. Anyone who has the address of your conversation can read it and write in it. Share it only with people you trust."]),
        ("If you want it deleted, or have a question", [
            "Write “please delete this”, or your question, in the conversation. The AI passes on to us requests to delete and anything it cannot answer. If you wrote by email, please email the same address.",
            "There is no delete button yet and the AI cannot delete it. A person has to do it by hand, and we cannot yet promise by when.",
            "Deleting a conversation does not remove access records and their summary, emails, or anything already sent to Anthropic. If a copy of the whole server exists, it may remain there too."]),
    ]),
}


def page(lang, like):
    """꼴(css)과 발은 그 말의 첫 장에서 그대로 가져온다. 스크립트는 없다."""
    p, e = PAGE[lang], lambda s: html.escape(s, quote=False)
    css = re.search(r"<style>.*?</style>", like, re.S).group(0)
    foot = re.search(r"<footer>.*?</footer>", like, re.S).group(0)
    url = lambda k: "%s/%s/privacy/" % (SITE, k)
    nav = "".join('<a href="%s"%s>%s</a>' % (url(k), ' aria-current="page"' if k == lang else "", n) for k, n in NAMES)
    alt = "\n".join('<link rel="alternate" hreflang="%s" href="%s">' % (k, url(k)) for k, _ in NAMES)
    alt += '\n<link rel="alternate" hreflang="x-default" href="%s">' % url("en")
    body = "".join('<h2 class="sec">%s</h2>\n<ul class="dl">\n%s\n</ul>\n' % (
        e(t), "\n".join("<li>%s</li>" % e(x) for x in xs)) for t, xs in p["secs"])
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p['title'])} — ヨヨイ Yoyoi</title>
<meta name="description" content="{html.escape(p['lead'])}">
<link rel="canonical" href="{url(lang)}">
{alt}
{css}
<style>ul.dl li{{border-color:var(--line)}}</style>
</head>
<body>
<header><div class="wrap"><div class="hrow">
<a class="logo" href="{SITE}/{lang}/">ヨヨイ<span>.</span></a>
<nav class="langs">{nav}</nav>
</div></div></header>
<main class="wrap"{' style="word-break:keep-all;overflow-wrap:anywhere"' if lang == 'ko' else ''}>
<h1 class="lead">{e(p['lead']).replace("こう扱います", '<span style="white-space:nowrap">こう扱います</span>')}</h1>
{body}<p><a style="color:inherit" href="{SITE}/{lang}/about/">{e(p['about'])} →</a></p>
<p class="note" style="font-size:.95rem">{e(p['date'])}</p>
</main>
{foot}
</body>
</html>
"""


def link(lang, s):
    """첫 장에 고리 둘: AI 한 줄 바로 밑, 그리고 발."""
    p, url = PAGE[lang], "%s/%s/privacy/" % (SITE, lang)
    s = re.sub(r'\n<p class="note pv">.*?</p>', "", s)
    s = s.replace(' · <a style="white-space:nowrap" href="%s">%s</a>' % (url, p["foot"]), "")
    s, a = re.subn(r'(<p class="note ai"[^>]*>.*?</p>)',
        lambda m: m.group(1) + '\n<p class="note pv"><a style="color:inherit" href="%s">%s →</a></p>' % (url, p["link"]), s, count=1, flags=re.S)
    s, b = re.subn(r'(<footer>.*?/recruit/">[^<]*</a>)',
        lambda m: m.group(1) + ' · <a style="white-space:nowrap" href="%s">%s</a>' % (url, p["foot"]), s, count=1, flags=re.S)
    if (a, b) != (1, 1):
        raise SystemExit("첫 장 꼴이 달라 고리를 못 넣었다: %s %s" % (lang, (a, b)))
    return s


def main(docs):
    made = {}
    for lang, _ in NAMES:                       # 셋 다 되는지 먼저 보고, 그다음에 적는다
        f = os.path.join(docs, lang, "index.html")
        with open(f, encoding="utf-8", newline="") as h:
            made[f] = link(lang, h.read())
        made[os.path.join(docs, lang, "privacy", "index.html")] = page(lang, made[f])
    for f, s in made.items():
        os.makedirs(os.path.dirname(f), exist_ok=True)
        with open(f, "w", encoding="utf-8", newline="") as h:
            h.write(s)
    m = os.path.join(docs, "sitemap.xml")
    if os.path.exists(m):
        with open(m, encoding="utf-8", newline="") as h:
            s = h.read()
        for lang, _ in NAMES:
            u = "<url><loc>%s/%s/privacy/</loc></url>\n" % (SITE, lang)
            if u not in s:
                s = s.replace("</urlset>", u + "</urlset>")
        with open(m, "w", encoding="utf-8", newline="") as h:
            h.write(s)
    print("개인정보 안내: 장 %d · 첫 장 고리 %d" % (len(NAMES), len(NAMES)))


if __name__ == "__main__":
    main(sys.argv[1])
