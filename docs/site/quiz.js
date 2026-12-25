/* 판다스 20제: 자료를 만드는 코드가 미리 들어 있고, 이어서 풀이를 쓴다 */
(async () => {
  const list = document.getElementById('list'), Q = await fetch('quiz.json').then((r) => r.json()).catch(() => null);
  if (!Q) { list.innerHTML = '<p>문제를 불러오지 못했습니다. 새로 고침 해 주세요.</p>'; return; }
  Q.forEach((q, i) => {
    const s = document.createElement('section'); s.className = 'q'; s.id = 'q' + (i + 1);
    s.innerHTML = `<h2>${i + 1}. ${esc(q.title)}</h2><div class="doc">${marked.parse(q.desc)}</div><div></div><div class="row"><button type="button" class="text h">힌트</button><button type="button" class="text a">정답과 해설</button></div><div class="more"></div>`;
    list.append(s); const [, , run, , more] = s.children;
    cell(run, { code: `import pandas as pd\nimport numpy as np\n\n${q.setup}\n\n# 이어서 풀이를 쓰세요\n` }, s.id);
    s.querySelector('.h').addEventListener('click', () => { more.innerHTML = `<p class="tip">${marked.parseInline(q.hint)}</p>`; });
    s.querySelector('.a').addEventListener('click', () => { more.innerHTML = `<pre class="io">${color(q.solution)}</pre><p class="tip">${marked.parseInline(q.explanation)}</p>`; });
  });
})();
