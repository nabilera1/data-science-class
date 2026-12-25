"""docs의 HTML 화면과 판다스 20제(docs/quiz.json)를 만든다. 저장소 맨 위에서 python tools/pages.py"""

import ast
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
NAME, URL, KEY = "데이터 과학 교실", "https://nabilera1.github.io/data-science-class/", "scatter"
DESC = "넘파이와 판다스, 그래프, 회귀까지. 수업 10편과 연습 20문제, 판다스 20제를 브라우저에서 바로 실행합니다"


def page(name, title, body, scripts, desc=DESC):
    (DOCS / f"{name}.html").write_text(f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{URL}site/preview.png">
<link rel="icon" href="site/icon.svg" type="image/svg+xml">
<script>(function(){{var t;try{{t=localStorage.getItem('{KEY}-theme')}}catch(e){{}}document.documentElement.dataset.theme=t||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')}})()</script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/ibm-plex-sans-kr@5.3.1/500.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/ibm-plex-sans-kr@5.3.1/700.css">
<link rel="stylesheet" href="site/style.css">
</head>
<body data-page="{name if name != 'index' else 'home'}">
{body}
{"".join(f'<script src="site/{s}"></script>' + chr(10) for s in scripts)}</body>
</html>
""", encoding="utf-8")


def table(md):
    """출처.md의 표와 문단을 화면에 옮긴다"""
    out, rows = [], []

    def inline(s):
        s = html.escape(s, quote=False)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
        return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)

    def flush():
        if rows:
            cells = [[inline(c.strip()) for c in r.strip("|").split("|")] for r in rows]
            out.append('<div class="scroll"><table><thead><tr>' + "".join(f"<th>{c}</th>" for c in cells[0]) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in cells[2:]) + "</tbody></table></div>")
            rows.clear()
    for line in md.split("\n"):
        if line.startswith("|"):
            rows.append(line)
            continue
        flush()
        if line.startswith("#"):
            n = len(line) - len(line.lstrip("#"))
            out.append(f"<h{n}>{inline(line.lstrip('# '))}</h{n}>")
        elif line.strip():
            out.append(f"<p>{inline(line)}</p>")
    flush()
    return "\n".join(out)


# 문제는 퀴즈 노트북을 만드는 코드에 있는 것을 그대로 쓴다
code = ast.parse((ROOT / "퀴즈" / "캐글 대비 파이썬 판다스 퀴즈" / "2.py").read_text(encoding="utf-8"))
quiz = next(ast.literal_eval(n.value) for n in code.body if isinstance(n, ast.Assign) and n.targets[0].id == "problems")
for q in quiz:
    q["title"] = re.sub(r"^문제 \d+: ", "", q["title"]).replace(" (LaTeX 적용)", "")
    for k in ("desc", "explanation"):
        q[k] = q[k].replace("$\\text{log}(x+1)$", "log(x+1)").replace("$x$", "x")
(DOCS / "quiz.json").write_text(json.dumps(quiz, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
page("index", f"{NAME} | 점을 움직이며 배우는 데이터 과학", """<main id="main">
<section class="hero"><div class="wrap"><div><h1>점 하나를 옮기면 결론이 바뀐다</h1><p class="lead">점 하나는 매점의 하루입니다. 점을 끌어 보세요. 가장 알맞은 직선이 바로 따라 움직입니다.</p><p class="read" id="read" aria-live="polite"></p><div class="row"><button type="button" class="btn" id="odd">이상한 점 하나 넣기</button><button type="button" class="text" id="again">처음으로</button></div></div><div class="plot" id="plot"></div></div></section>
<section class="band wrap"><h2>수업 10편, 연습 20문제</h2><p class="lead">배열에서 시작해 표를 다듬고, 그래프로 묻고, 직선으로 예측하는 데까지 갑니다. 모든 코드는 이 화면에서 고쳐 실행할 수 있습니다.</p><ol class="less" id="less"></ol></section>
<section class="band wrap"><h2>판다스 20제</h2><p class="lead">교사 연수에서 쓴 연습 문제입니다. 자료가 미리 준비되어 있어 풀이만 쓰면 됩니다.</p><p><a class="btn line" href="quiz.html">문제 풀러 가기</a></p></section>
<section class="band wrap"><h2>한 학기 수업에 쓰는 방법</h2><div class="scroll"><table><thead><tr><th>주</th><th>수업</th><th>산출물</th></tr></thead><tbody>
<tr><td>1~3주</td><td>1~3편 배열, 축, 조건</td><td>우리 반 통학 시간을 배열로 요약하기</td></tr>
<tr><td>4~7주</td><td>4~6편 표, 묶기, 다듬기</td><td>공공데이터 하나를 골라 빈칸과 이상한 값 보고하기</td></tr>
<tr><td>8~11주</td><td>7~9편 그래프, 합치기, 직선</td><td>질문 하나에 그래프 하나로 답하기</td></tr>
<tr><td>12~16주</td><td>10편과 탐구 프로젝트</td><td>결론, 근거, 한계를 적은 보고서와 발표</td></tr></tbody></table></div></section>
</main>""", ["vendor/highlight.min.js", "config.js", "common.js", "home.js"])
page("quiz", f"판다스 20제 | {NAME}", '<main class="wrap page" id="main"><h1>판다스 20제</h1><p class="lead">자료를 만드는 코드가 미리 들어 있습니다. 그 아래에 풀이를 쓰고 실행해 보세요.</p><div id="list"></div></main>', ["vendor/marked.min.js", "vendor/highlight.min.js", "config.js", "py.js", "common.js", "quiz.js"])
page("lesson", f"수업 | {NAME}", '<div class="book wrap"><nav class="side" id="side" aria-label="수업 목록"></nav><main class="page" id="main"><p>불러오는 중입니다.</p></main></div>', ["vendor/marked.min.js", "vendor/highlight.min.js", "config.js", "py.js", "common.js", "lesson.js"])
page("source", f"출처와 이용 조건 | {NAME}", f'<main class="wrap page doc" id="main">{table((ROOT / "출처.md").read_text(encoding="utf-8"))}</main>', ["vendor/highlight.min.js", "config.js", "common.js"])
(DOCS / "404.html").write_text(f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>없는 주소입니다</title><style>body{{margin:0;min-height:100vh;display:grid;place-content:center;padding:24px;font:18px/1.7 "Malgun Gothic","Apple SD Gothic Neo",sans-serif;color:#12303b}}h1{{font-size:28px;margin:0 0 8px}}</style></head>
<body><main><h1>없는 주소입니다</h1><p><a href="{URL.split('github.io')[1]}">첫 화면으로 돌아가기</a></p></main></body></html>
""", encoding="utf-8")
print("화면과 판다스", len(quiz), "문제를 만들었습니다")
