/* 첫 화면: 점을 끌면 직선이 따라 움직이는 그림과 수업 목록 */
(async () => {
  const W = 640, H = 430, L = 54, B = 384, T = 16, box = document.getElementById('plot'), read = document.getElementById('read');
  const X = (v) => L + ((v - 8) / 22) * (W - L - 14), Y = (v) => B - (v / 100) * (B - T), IX = (p) => 8 + ((p - L) / (W - L - 14)) * 22, IY = (p) => ((B - p) / (B - T)) * 100;
  const first = [[9.2, 8], [11.7, 22], [13.5, 40], [14.6, 34], [16.1, 37], [17.6, 60], [19.3, 48], [20.5, 54], [22.1, 72], [23.4, 64], [24.6, 80], [27.3, 92]]; let pts = first.map((p) => [...p]);
  const calc = () => { const n = pts.length, mx = pts.reduce((s, p) => s + p[0], 0) / n, my = pts.reduce((s, p) => s + p[1], 0) / n, sxy = pts.reduce((s, p) => s + (p[0] - mx) * (p[1] - my), 0), sxx = pts.reduce((s, p) => s + (p[0] - mx) ** 2, 0), a = sxx < 0.01 ? 0 : sxy / sxx, b = my - a * mx, e = pts.reduce((s, p) => s + (p[1] - a * p[0] - b) ** 2, 0), t = pts.reduce((s, p) => s + (p[1] - my) ** 2, 0); return { a, b, r: t ? 1 - e / t : 1 }; };
  box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="group" aria-label="기온과 아이스크림 판매량 산점도. 점마다 화살표 키로 움직일 수 있습니다"><defs><clipPath id="in"><rect x="${L}" y="${T}" width="${W - L - 8}" height="${B - T}"/></clipPath></defs>${[0, 25, 50, 75, 100].map((v) => `<text x="${L - 10}" y="${Y(v) + 5}" text-anchor="end">${v}</text>`).join('')}${[10, 15, 20, 25, 30].map((v) => `<text x="${X(v)}" y="${B + 22}" text-anchor="middle">${v}</text>`).join('')}<path class="ax" d="M${L} ${T}V${B}H${W - 8}" fill="none"/><text x="${W - 10}" y="${B + 42}" text-anchor="end">기온(도)</text><text x="${L + 10}" y="${T + 12}">아이스크림(개)</text><g id="errs" clip-path="url(#in)"></g><line class="fit" clip-path="url(#in)"/>${pts.map((_, i) => `<circle class="dot" r="11" tabindex="0" role="button" data-i="${i}"/>`).join('')}</svg>`;
  const svg = box.querySelector('svg'), line = box.querySelector('.fit'), dots = [...box.querySelectorAll('.dot')], errs = box.querySelector('#errs');
  const draw = () => {
    const { a, b, r } = calc();
    Object.entries({ x1: X(8), y1: Y(a * 8 + b), x2: X(30), y2: Y(a * 30 + b) }).forEach(([k, v]) => line.setAttribute(k, v));
    errs.innerHTML = pts.map(([x, y]) => `<line class="err" x1="${X(x)}" y1="${Y(y)}" x2="${X(x)}" y2="${Y(a * x + b)}"/>`).join('');
    dots.forEach((d, i) => { d.setAttribute('cx', X(pts[i][0])); d.setAttribute('cy', Y(pts[i][1])); d.setAttribute('aria-label', `기온 ${pts[i][0].toFixed(1)}도, ${Math.round(pts[i][1])}개`); });
    const s = Math.abs(a); read.innerHTML = `1도 오를 때 <b>${s.toFixed(1)}개</b> ${a >= 0 ? '늘고' : '줄고'}, 직선이 자료의 <b>${Math.max(0, Math.round(r * 100))}%</b>를 설명합니다.`;
  };
  const put = (i, x, y) => { pts[i] = [Math.max(8, Math.min(30, x)), Math.max(0, Math.min(100, y))]; draw(); };
  let hold = null;
  svg.addEventListener('pointerdown', (e) => { const d = e.target.closest('.dot'); if (d) { hold = +d.dataset.i; svg.setPointerCapture(e.pointerId); e.preventDefault(); d.focus({ preventScroll: true }); } });
  svg.addEventListener('pointermove', (e) => { if (hold === null) return; const q = new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.getScreenCTM().inverse()); put(hold, IX(q.x), IY(q.y)); });
  ['pointerup', 'pointercancel'].forEach((t) => svg.addEventListener(t, () => { hold = null; }));
  svg.addEventListener('keydown', (e) => { const d = e.target.closest('.dot'), m = { ArrowLeft: [-0.5, 0], ArrowRight: [0.5, 0], ArrowUp: [0, 3], ArrowDown: [0, -3] }[e.key]; if (d && m) { e.preventDefault(); const i = +d.dataset.i; put(i, pts[i][0] + m[0], pts[i][1] + m[1]); } });
  document.getElementById('odd').addEventListener('click', () => { pts = first.map((p) => [...p]); pts[11] = [28.5, 6]; draw(); });
  document.getElementById('again').addEventListener('click', () => { pts = first.map((p) => [...p]); draw(); });
  draw();
  const all = await fetch('lessons.json').then((r) => r.json());
  document.getElementById('less').innerHTML = all.map((x) => { const t = x.parts.map((p, i) => [p, i]).filter(([p]) => p.k === 'task').map(([, i]) => isDone(`${x.id}-${i}`)), n = t.filter(Boolean).length; return `<li><a href="lesson.html?n=${x.id}"><b>${+x.id}. ${esc(x.title)}</b><div class="dots" role="img" aria-label="연습 ${t.length}개 가운데 ${n}개 풀었음">${t.map((d) => `<i class="${d ? 'on' : ''}"></i>`).join('')}</div><span>${esc(x.lead)}</span></a></li>`; }).join('');
})();
