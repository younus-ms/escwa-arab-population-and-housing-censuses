/* App shell, router, overview and series screens. */
const state = {
  lang: "en",
  screen: "overview",
  series: "Egypt",
  compare: ["Egypt", "Saudi Arabia", "Morocco"],
  measure: "rounds",
  anSection: "all",
  anQuery: "",
  sim: { projYear: 2030, revCountry: "Egypt", revYear: 2030, cycle: 10, docsPerRound: 1, ageN: 10, ageYear: 2030 }
};
window.__escwa = { errors: [], state: state, screens: ["overview", "series", "comparison", "simulation", "analyses", "sources"] };
window.addEventListener("error", function (e) {
  window.__escwa.errors.push(String(e.message || e.error || "error"));
});
window.addEventListener("unhandledrejection", function (e) {
  window.__escwa.errors.push("promise: " + String(e.reason));
});

const C = {};
DATA.countries.forEach(c => { C[c.name] = c; });

function t(k) { return I18N[state.lang][k]; }
function L(o) { return o ? (o[state.lang] || o.en) : ""; }
function cname(c) { return state.lang === "ar" ? c.name_ar : c.name; }
function cshort(c) {
  const m = { "Saudi Arabia": ["Saudi Arabia", "السعودية"], "Syrian Arab Republic": ["Syria", "سوريا"],
    "United Arab Emirates": ["UAE", "الإمارات"], "The Sudan": ["Sudan", "السودان"], "Palestine": ["Palestine", "فلسطين"] };
  return m[c.name] ? m[c.name][state.lang === "ar" ? 1 : 0] : cname(c);
}
function gname(g) { return GROUPS_I18N[g][state.lang]; }
function n1(v) { return v === null || v === undefined ? "—" : (Math.round(v * 10) / 10).toString(); }
function n2(v) { return v === null || v === undefined ? "—" : (Math.round(v * 100) / 100).toString(); }
function pct(a, b) { return b ? (Math.round(1000 * a / b) / 10) : 0; }

function explain(key) {
  const e = I18N[state.lang][key];
  if (!e) return "";
  return `<details class="explain"><summary>${state.lang === "ar" ? "شرح مبسط" : "Plain explanation"}</summary><div class="body">
    <p><b>${t("exp_what")}:</b> ${esc(e[0])}</p>
    <p><b>${t("exp_analogy")}:</b> ${esc(e[1])}</p>
    <p><b>${t("exp_source")}:</b> ${esc(e[2])}</p>
    <p><b>${t("exp_why")}:</b> ${esc(e[3])}</p></div></details>`;
}

function kpi(value, label, unit, fig) {
  return `<div class="kpi"><div class="v"${fig ? ` data-fig="${fig}"` : ""}>${value}</div><div class="l">${esc(label)}</div>${unit ? `<div class="u">${esc(unit)}</div>` : ""}</div>`;
}

function setLang(lang) {
  state.lang = lang;
  document.documentElement.lang = lang;
  document.documentElement.dir = I18N[lang].dir;
  document.title = I18N[lang].appTitle;
  const sel = document.getElementById("defaultLang");
  if (sel) sel.value = lang;
  document.querySelectorAll(".langtoggle button").forEach(b => {
    b.setAttribute("aria-pressed", String(b.dataset.lang === lang));
  });
  document.querySelectorAll("nav.tabs button").forEach(b => {
    b.textContent = t("nav_" + b.dataset.screen);
    b.setAttribute("aria-selected", String(b.dataset.screen === state.screen));
  });
  document.getElementById("brandTitle").textContent = t("appTitle");
  document.getElementById("brandSub").textContent = t("appSub");
  document.getElementById("langLabel").textContent = t("langLabel");
  document.getElementById("defaultLangLabel").textContent = t("defaultLang");
  document.getElementById("footText").textContent = t("footer");
  render();
}

function go(screen) {
  state.screen = screen;
  document.querySelectorAll("nav.tabs button").forEach(b => {
    b.setAttribute("aria-selected", String(b.dataset.screen === screen));
  });
  document.querySelectorAll(".screen").forEach(s => {
    s.classList.toggle("active", s.id === "screen-" + screen);
  });
  render();
}

function render() {
  const el = document.getElementById("screen-" + state.screen);
  if (!el) return;
  if (state.screen === "overview") el.innerHTML = viewOverview();
  else if (state.screen === "series") el.innerHTML = viewSeries();
  else if (state.screen === "comparison") el.innerHTML = viewComparison();
  else if (state.screen === "simulation") el.innerHTML = viewSimulation();
  else if (state.screen === "analyses") el.innerHTML = viewAnalyses();
  else if (state.screen === "sources") el.innerHTML = viewSources();
  wireScreen();
  if (window.wireMore) wireMore();
}

/* ---------------- overview ---------------- */
function viewOverview() {
  const cs = DATA.countries;
  const decades = {};
  cs.forEach(c => c.years.forEach(y => { const d = Math.floor(y / 10) * 10; decades[d] = (decades[d] || 0) + 1; }));
  const decData = Object.keys(decades).map(Number).sort((a, b) => a - b)
    .map(d => ({ label: d + "s", value: decades[d] }));
  const ageData = cs.slice().sort((a, b) => b.stale_years - a.stale_years)
    .map(c => ({ label: cshort(c), value: c.stale_years, color: c.stale_years > 10 ? "#a8412a" : "#0f6b63" }));
  const roundsData = cs.slice().sort((a, b) => b.n_rounds - a.n_rounds)
    .map(c => ({ label: cshort(c), value: c.n_rounds }));
  const rtl = state.lang === "ar";
  const documented = cs.reduce((s, c) => s + (c.n_rounds - c.rounds_without_doc.length), 0);

  let rows = cs.slice().sort((a, b) => b.n_rounds - a.n_rounds).map(c => `<tr>
    <td>${esc(cname(c))}</td><td><span class="tag plain">${esc(gname(c.group))}</span></td>
    <td class="num">${c.n_rounds}</td><td class="num">${c.first}</td><td class="num">${c.last}</td>
    <td class="num">${n1(c.mean_interval)}</td><td class="num">${c.stale_years}</td>
    <td class="num">${c.docs_total}</td><td class="num">${n1(pct(c.n_rounds - c.rounds_without_doc.length, c.n_rounds))}%</td>
    <td class="num">${c.rounds_with_link}</td></tr>`).join("");

  return `<h2 class="sect">${esc(t("nav_overview"))}</h2>
  <p class="lead">${esc(t("appSub"))}</p>
  <div class="grid g4">
    ${kpi(cs.length, t("kpi_countries"), t("kpi_countries_unit"), "KPI|n_countries|" + cs.length)}
    ${kpi(58, t("kpi_rounds"), t("kpi_rounds_unit"), "KPI|n_rounds|58")}
    ${kpi(61, t("kpi_docs"), t("kpi_docs_unit"), "KPI|n_docs|61")}
    ${kpi(6, t("kpi_age"), t("kpi_years_unit"), "KPI|median_age|6")}
    ${kpi("1932–2024", t("kpi_span"), "92 " + t("kpi_years_unit"), "KPI|span|92")}
    ${kpi(documented + "/58", t("kpi_documented"), n1(pct(documented, 58)) + "%", "KPI|documented|" + documented)}
  </div>
  ${explain("exp_overview")}
  <div class="grid g2" style="margin-top:16px">
    <div class="card"><h3>${esc(t("chart_decades"))}</h3><p class="cap">${esc(t("chart_decades_cap"))}</p>
      ${barChart(decData, { w: 720, h: 260, unit: "", rtl: rtl, title: t("chart_decades") })}
      ${explain("exp_decades")}</div>
    <div class="card"><h3>${esc(t("chart_rounds_country"))}</h3><p class="cap">${esc(t("chart_rounds_country_cap"))}</p>
      ${hBarChart(roundsData, { w: 720, rowH: 21, labelW: rtl ? 190 : 160, rtl: rtl, title: t("chart_rounds_country") })}
      ${explain("exp_rounds_country")}</div>
  </div>
  <div class="card" style="margin-top:16px"><h3>${esc(t("chart_ages"))}</h3><p class="cap">${esc(t("chart_ages_cap"))}</p>
    ${hBarChart(ageData, { w: 720, rowH: 23, labelW: rtl ? 200 : 160, rtl: rtl, unit: " " + t("kpi_years_unit"), title: t("chart_ages") })}
    <p class="note">${state.lang === "ar" ? "المقياس خطي، ومدخل لبنان (94 سنة) يحدد طوله، لذا تبدو بقية الأعمدة قصيرة." : "The scale is linear and set by Lebanon's 94-year entry, which is why the other bars look short."}</p>
    ${explain("exp_ages")}</div>
  <div class="card" style="margin-top:16px"><h3>${esc(t("table_countries"))}</h3><p class="cap">${esc(t("table_countries_cap"))}</p>
    <div class="tablewrap"><table><thead><tr>
      <th>${esc(t("col_country"))}</th><th>${esc(t("col_group"))}</th><th class="num">${esc(t("col_rounds"))}</th>
      <th class="num">${esc(t("col_first"))}</th><th class="num">${esc(t("col_last"))}</th><th class="num">${esc(t("col_mean"))}</th>
      <th class="num">${esc(t("col_age"))}</th><th class="num">${esc(t("col_docs"))}</th><th class="num">${esc(t("col_cov"))}</th>
      <th class="num">${esc(t("col_links"))}</th></tr></thead><tbody>${rows}</tbody></table></div>
    ${explain("exp_table")}</div>`;
}

/* ---------------- series ---------------- */
function viewSeries() {
  const c = C[state.series];
  const opts = DATA.countries.map(x => `<option value="${esc(x.name)}"${x.name === state.series ? " selected" : ""}>${esc(cname(x))}</option>`).join("");
  const ints = c.intervals.map((g, i) => `<tr><td class="num">${c.years[i]}</td><td class="num">${c.years[i + 1]}</td>
     <td class="num">${g}</td><td>${g > 15 ? `<span class="tag warn">${state.lang === "ar" ? "فاصل طويل" : "long gap"}</span>` : g < 5 ? `<span class="tag warn">${state.lang === "ar" ? "فاصل قصير" : "short gap"}</span>` : ""}</td></tr>`).join("");
  const docs = c.docs.length ? c.docs.map(d => `<tr><td>${esc(d.label)}</td><td class="num">${d.year}</td>
     <td>${d.langs.length ? d.langs.map(l => `<span class="tag">${l}</span>`).join("") : `<span class="tag plain">${state.lang === "ar" ? "غير موسومة" : "untagged"}</span>`}</td>
     <td class="src"><a href="${esc(d.url)}" target="_blank" rel="noopener">${d.escwa_hosted ? "unescwa.org" : esc(d.url.split("/")[2])}</a></td></tr>`).join("")
    : `<tr><td colspan="4" class="note">${esc(t("series_none"))}</td></tr>`;
  const links = c.rounds.filter(r => r.has_link).map(r => `<li>${r.year} — <a href="${esc(r.link)}" target="_blank" rel="noopener" class="src">${esc(r.link)}</a></li>`).join("");
  const cov = pct(c.n_rounds - c.rounds_without_doc.length, c.n_rounds);

  return `<h2 class="sect">${esc(t("nav_series"))}</h2>
  <div class="controls"><label for="seriesSel">${esc(t("series_pick"))}</label>
    <select id="seriesSel">${opts}</select>
    <span class="note">${esc(t("series_producer"))}: ${esc(c.producer)}</span></div>
  <div class="grid g4">
    ${kpi(c.n_rounds, t("col_rounds"), c.first + "–" + c.last, "SER|n_rounds|" + c.n_rounds)}
    ${kpi(n1(c.mean_interval), t("col_mean"), t("kpi_years_unit"), "SER|mean_interval|" + n1(c.mean_interval))}
    ${kpi(c.stale_years, t("col_age"), "2026", "SER|stale|" + c.stale_years)}
    ${kpi(c.docs_total, t("col_docs"), n1(cov) + "% " + t("col_cov"), "SER|docs_total|" + c.docs_total)}
  </div>
  <div class="card" style="margin-top:16px"><h3>${esc(t("series_timeline"))}</h3><p class="cap">${esc(t("series_timeline_cap"))}</p>
    ${timeline(c.years, { w: 760, h: 170, rtl: state.lang === "ar", title: t("series_timeline"), gapSuffix: state.lang === "ar" ? "س" : "y" })}
    ${explain("exp_series")}</div>
  <div class="grid g2" style="margin-top:16px">
    <div class="card"><h3>${esc(t("series_intervals"))}</h3>
      <table><thead><tr><th class="num">${state.lang === "ar" ? "من" : "From"}</th><th class="num">${state.lang === "ar" ? "إلى" : "To"}</th>
      <th class="num">${state.lang === "ar" ? "الفاصل (سنوات)" : "Gap (years)"}</th><th></th></tr></thead>
      <tbody>${ints || `<tr><td colspan="4" class="note">${esc(t("series_none"))}</td></tr>`}</tbody></table>
      ${explain("exp_intervals")}</div>
    <div class="card"><h3>${esc(t("series_links"))}</h3>
      ${links ? `<ul class="tight">${links}</ul>` : `<p class="note">${esc(t("series_none"))}</p>`}
      <p class="note" style="margin-top:8px">${state.lang === "ar" ? "الروابط تفتح صفحات المصدر نفسها؛ والتطبيق لا يجري أي طلب شبكة." : "Links open the source's own pages; the app itself makes no network request."}</p>
      </div>
  </div>
  <div class="card" style="margin-top:16px"><h3>${esc(t("series_docs"))}</h3>
    <div class="tablewrap"><table><thead><tr><th>${state.lang === "ar" ? "الوثيقة" : "Document"}</th>
    <th class="num">${state.lang === "ar" ? "السنة" : "Year"}</th><th>${state.lang === "ar" ? "اللغة" : "Language"}</th>
    <th>${state.lang === "ar" ? "الاستضافة" : "Host"}</th></tr></thead><tbody>${docs}</tbody></table></div>
    ${explain("exp_docs")}</div>`;
}

function wireScreen() {
  const sel = document.getElementById("seriesSel");
  if (sel) sel.onchange = e => { state.series = e.target.value; render(); };
}
