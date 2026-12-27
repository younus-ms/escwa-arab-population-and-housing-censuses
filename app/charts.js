/* Hand-written SVG charts with right-to-left support. No libraries, no external assets. */
const NS = 'xmlns="http://www.w3.org/2000/svg"';
function esc(s) {
  return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}
function fmtNum(v) {
  if (v === null || v === undefined || isNaN(v)) return "—";
  return String(Math.round(v * 100) / 100);
}
function axisScale(v) {
  if (v <= 0) return { max: 4, step: 1 };
  const raw = v / 4;
  const mag = Math.pow(10, Math.floor(Math.log10(raw)));
  const norm = raw / mag;
  const mult = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 2.5 ? 2.5 : norm <= 3 ? 3 : norm <= 4 ? 4 : norm <= 5 ? 5 : 10;
  const step = mult * mag;
  return { max: step * 4, step: step };
}
function niceMax(v) { return axisScale(v).max; }
function clip(s, n) {
  s = String(s);
  return s.length > n ? s.slice(0, n - 1) + "…" : s;
}

/* Vertical bars: data = [{label, value, color?}] */
function barChart(data, o) {
  o = o || {};
  const rtl = !!o.rtl;
  const W = o.w || 720, H = o.h || 260, m = { t: 16, r: 14, b: 58, l: 46 };
  const left = rtl ? m.r : m.l, right = rtl ? W - m.l : W - m.r;
  const iw = right - left, ih = H - m.t - m.b;
  const sc = axisScale(Math.max.apply(null, data.map(d => d.value)));
  const max = sc.max;
  const bw = iw / data.length;
  let s = `<svg ${NS} viewBox="0 0 ${W} ${H}" class="chart" role="img" aria-label="${esc(o.title || "bar chart")}">`;
  for (let i = 0; i <= 4; i++) {
    const y = m.t + ih - (ih * i / 4);
    s += `<line x1="${left}" y1="${y}" x2="${right}" y2="${y}" stroke="#e7ecea" stroke-width="1"/>`;
    const tx = rtl ? right + 8 : left - 8;
    s += `<text x="${tx}" y="${y + 4}" font-size="10.5" fill="#7b8b97" text-anchor="${rtl ? "start" : "end"}">${fmtNum(sc.step * i)}</text>`;
  }
  data.forEach((d, i) => {
    const bh = Math.max(1, ih * d.value / max);
    const w = Math.min(bw * 0.64, 110);
    const x = rtl ? right - (i + 1) * bw + (bw - w) / 2 : left + i * bw + (bw - w) / 2;
    const y = m.t + ih - bh;
    const cx = x + w / 2;
    s += `<g><title>${esc(d.label)}: ${fmtNum(d.value)}${esc(o.unit || "")}</title>`;
    s += `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${bh.toFixed(1)}" rx="3" fill="${d.color || "#0f6b63"}"/>`;
    s += `<text x="${cx.toFixed(1)}" y="${(y - 5).toFixed(1)}" font-size="11" fill="#17222b" text-anchor="middle" font-weight="600">${fmtNum(d.value)}</text>`;
    s += `<text x="${cx.toFixed(1)}" y="${H - m.b + 16}" font-size="10.5" fill="#4a5a66" text-anchor="middle">${esc(clip(d.label, 12))}</text>`;
    s += `</g>`;
  });
  s += `<line x1="${left}" y1="${m.t + ih}" x2="${right}" y2="${m.t + ih}" stroke="#c9d4d1"/></svg>`;
  return s;
}

/* Horizontal bars: data = [{label, value, color?}] */
function hBarChart(data, o) {
  o = o || {};
  const rtl = !!o.rtl;
  const rowH = o.rowH || 22, W = o.w || 720;
  const lw = o.labelW || (rtl ? 200 : 160);
  const m = { t: 10, r: 52, b: 10, l: lw };
  const H = m.t + m.b + data.length * rowH;
  const left = rtl ? m.r : m.l, right = rtl ? W - m.l : W - m.r;
  const iw = right - left;
  const max = niceMax(Math.max.apply(null, data.map(d => d.value)));
  let s = `<svg ${NS} viewBox="0 0 ${W} ${H}" class="chart" role="img" aria-label="${esc(o.title || "bar chart")}">`;
  data.forEach((d, i) => {
    const y = m.t + i * rowH;
    const w = Math.max(1, iw * d.value / max);
    s += `<g><title>${esc(d.label)}: ${fmtNum(d.value)}${esc(o.unit || "")}</title>`;
    const lx = rtl ? right + 8 : left - 8;
    s += `<text x="${lx}" y="${y + rowH * 0.68}" font-size="11.5" fill="#4a5a66" text-anchor="${rtl ? "start" : "end"}">${esc(clip(d.label, rtl ? 26 : 24))}</text>`;
    const bx = rtl ? right - w : left;
    s += `<rect x="${bx.toFixed(1)}" y="${y + 4}" width="${w.toFixed(1)}" height="${rowH - 9}" rx="3" fill="${d.color || "#0f6b63"}"/>`;
    const vx = rtl ? bx - 6 : bx + w + 6;
    s += `<text x="${vx.toFixed(1)}" y="${y + rowH * 0.68}" font-size="11" fill="#17222b" font-weight="600" text-anchor="${rtl ? "end" : "start"}">${fmtNum(d.value)}</text>`;
    s += `</g>`;
  });
  s += `</svg>`;
  return s;
}

/* Timeline of rounds */
function timeline(years, o) {
  o = o || {};
  const rtl = !!o.rtl;
  const W = o.w || 720, H = o.h || 170, m = { t: 34, r: 26, b: 34, l: 26 };
  const left = rtl ? m.r : m.l, right = rtl ? W - m.l : W - m.r;
  const iw = right - left;
  const lo = Math.min.apply(null, years) - 3, hi = Math.max.apply(null, years) + 3;
  const x = y => rtl ? right - iw * (y - lo) / (hi - lo) : left + iw * (y - lo) / (hi - lo);
  const baseY = m.t + 46;
  let s = `<svg ${NS} viewBox="0 0 ${W} ${H}" class="chart" role="img" aria-label="${esc(o.title || "timeline")}">`;
  const step = hi - lo > 60 ? 20 : (hi - lo > 30 ? 10 : 5);
  for (let y = Math.ceil(lo / step) * step; y <= hi; y += step) {
    s += `<line x1="${x(y).toFixed(1)}" y1="${baseY - 24}" x2="${x(y).toFixed(1)}" y2="${baseY + 26}" stroke="#eef2f1"/>`;
    s += `<text x="${x(y).toFixed(1)}" y="${baseY + 42}" font-size="10.5" fill="#7b8b97" text-anchor="middle">${y}</text>`;
  }
  s += `<line x1="${left}" y1="${baseY}" x2="${right}" y2="${baseY}" stroke="#c9d4d1"/>`;
  for (let i = 0; i < years.length; i++) {
    if (i > 0) {
      const g = years[i] - years[i - 1];
      const x1 = x(years[i - 1]), x2 = x(years[i]);
      s += `<line x1="${x1.toFixed(1)}" y1="${baseY}" x2="${x2.toFixed(1)}" y2="${baseY}" stroke="#0f6b63" stroke-width="2"/>`;
      s += `<text x="${((x1 + x2) / 2).toFixed(1)}" y="${baseY - 9}" font-size="10.5" fill="#0b4f49" text-anchor="middle">${g}${o.gapSuffix || "y"}</text>`;
    }
    s += `<g><title>${years[i]}</title><circle cx="${x(years[i]).toFixed(1)}" cy="${baseY}" r="5" fill="#b8862b" stroke="#fff" stroke-width="1.5"/>`;
    s += `<text x="${x(years[i]).toFixed(1)}" y="${baseY - 18}" font-size="11" fill="#17222b" text-anchor="middle" font-weight="600">${years[i]}</text></g>`;
  }
  s += `</svg>`;
  return s;
}

/* Bars with a dashed reference line */
function refBarChart(data, o) {
  o = o || {};
  const rtl = !!o.rtl;
  const W = o.w || 720, H = o.h || 280, m = { t: 20, r: 18, b: 62, l: 48 };
  const left = rtl ? m.r : m.l, right = rtl ? W - m.l : W - m.r;
  const iw = right - left, ih = H - m.t - m.b;
  const ref = o.ref;
  const sc2 = axisScale(Math.max(ref || 0, Math.max.apply(null, data.map(d => d.value))));
  const max = sc2.max;
  const bw = iw / Math.max(1, data.length);
  let s = `<svg ${NS} viewBox="0 0 ${W} ${H}" class="chart" role="img" aria-label="${esc(o.title || "chart")}">`;
  for (let i = 0; i <= 4; i++) {
    const y = m.t + ih - (ih * i / 4);
    s += `<line x1="${left}" y1="${y}" x2="${right}" y2="${y}" stroke="#e7ecea"/>`;
    const tx = rtl ? right + 8 : left - 8;
    s += `<text x="${tx}" y="${y + 4}" font-size="10.5" fill="#7b8b97" text-anchor="${rtl ? "start" : "end"}">${fmtNum(sc2.step * i)}</text>`;
  }
  if (ref) {
    const y = m.t + ih - ih * ref / max;
    s += `<line x1="${left}" y1="${y.toFixed(1)}" x2="${right}" y2="${y.toFixed(1)}" stroke="#a8412a" stroke-width="1.5" stroke-dasharray="6 4"/>`;

  }
  data.forEach((d, i) => {
    const bh = Math.max(1, ih * d.value / max);
    const w = Math.min(bw * 0.64, 110);
    const x = rtl ? right - (i + 1) * bw + (bw - w) / 2 : left + i * bw + (bw - w) / 2;
    const y = m.t + ih - bh, cx = x + w / 2;
    s += `<g><title>${esc(d.label)}: ${fmtNum(d.value)}</title>`;
    s += `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${bh.toFixed(1)}" rx="3" fill="${d.color || "#0f6b63"}"/>`;
    s += `<text x="${cx.toFixed(1)}" y="${(y - 5).toFixed(1)}" font-size="11" fill="#17222b" text-anchor="middle" font-weight="600">${fmtNum(d.value)}</text>`;
    s += `<text x="${cx.toFixed(1)}" y="${H - m.b + 16}" font-size="10.5" fill="#4a5a66" text-anchor="middle">${esc(clip(d.label, 14))}</text></g>`;
  });
  s += `<line x1="${left}" y1="${m.t + ih}" x2="${right}" y2="${m.t + ih}" stroke="#c9d4d1"/></svg>`;
  return s;
}
