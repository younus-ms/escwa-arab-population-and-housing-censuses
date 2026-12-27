/* Analyses screen, sources & method screen, wiring and boot. */
function viewAnalyses() {
  const secs = DATA.analysesMeta.sections;
  const chips = `<button data-sec="all" aria-pressed="${state.anSection === "all"}">${esc(t("analyses_filter_all"))} (${DATA.analysesMeta.count})</button>` +
    secs.map(s => `<button data-sec="${s.id}" aria-pressed="${state.anSection === s.id}">${esc(s[state.lang])} (${s.count})</button>`).join("");
  const q = state.anQuery.trim().toLowerCase();
  const list = DATA.analyses.filter(a => {
    if (state.anSection !== "all" && a.section !== state.anSection) return false;
    if (!q) return true;
    const hay = [a.title.en, a.title.ar, a.conclusion.en, a.conclusion.ar, a.formula.en, a.formula.ar,
      a.country || "", a.id].join(" ").toLowerCase();
    return hay.indexOf(q) >= 0;
  });
  const cards = list.map(a => {
    const sec = secs.filter(s => s.id === a.section)[0] || { en: a.section, ar: a.section };
    const figs = a.figures.map(f => `<div class="f"><div class="fv" data-fig="${a.id}|${esc(f.k)}|${esc(f.v)}">${esc(f.v)}</div>
      <div class="fl">${esc(L(f.label))}</div><div class="fi">${esc(L(f.ind))} · ${esc(f.year)}</div></div>`).join("");
    return `<article class="an" data-an="${a.id}" data-section="${a.section}">
      <div class="hd"><span class="num">${a.n}</span><h4>${esc(L(a.title))}</h4>
        <span class="sec">${esc(sec[state.lang])}</span>${a.country ? `<span class="tag">${esc(state.lang === "ar" ? C[a.country].name_ar : a.country)}</span>` : ""}</div>
      <div class="figs">${figs}</div>
      <div class="row"><div class="k">${esc(t("analyses_formula"))}</div><div class="v mono">${esc(L(a.formula))}</div></div>
      <div class="row"><div class="k">${esc(t("analyses_assumption"))}</div><div class="v">${esc(L(a.assumption))}</div></div>
      <div class="row"><div class="k">${esc(t("analyses_conclusion"))}</div><div class="v">${esc(L(a.conclusion))}</div></div>
    </article>`;
  }).join("");
  return `<h2 class="sect">${esc(t("nav_analyses"))}</h2>
  <p class="lead">${esc(t("analyses_intro"))}</p>
  ${explain("exp_analyses")}
  <div class="controls" style="margin-top:12px"><input id="anSearch" type="search" placeholder="${esc(t("analyses_search"))}" value="${esc(state.anQuery)}">
    <span class="note"><b id="anCount">${list.length}</b> ${esc(t("analyses_count"))}</span></div>
  <div class="chips" id="anChips">${chips}</div>
  <div id="anList">${cards || `<p class="note">${esc(t("analyses_empty"))}</p>`}</div>`;
}

function viewSources() {
  const m = DATA.meta;
  const V = window.VERIFY || null;
  const vBlock = V ? `<table><tbody>
      <tr><td>${state.lang === "ar" ? "أرقام أُعيد حسابها" : "Figures recomputed"}</td><td class="num">${V.checked}</td></tr>
      <tr><td>${state.lang === "ar" ? "مطابقات" : "Matches"}</td><td class="num">${V.matches}</td></tr>
      <tr><td>${state.lang === "ar" ? "اختلافات" : "Mismatches"}</td><td class="num">${V.mismatches}</td></tr>
      <tr><td>${state.lang === "ar" ? "تاريخ التحقق" : "Verification date"}</td><td class="num">${esc(V.date)}</td></tr>
      <tr><td>${state.lang === "ar" ? "اختبار الواجهة" : "Self-test"}</td><td>${esc(V.selftest)}</td></tr>
    </tbody></table>` : `<p class="note">${esc(t("verify_none"))}</p>`;

  return `<h2 class="sect">${esc(t("nav_sources"))}</h2>
  ${explain("exp_sources")}
  <div class="grid g2" style="margin-top:12px">
    <div class="card"><h3>${esc(t("src_title"))}</h3>
      <table><tbody>
        <tr><td>${esc(t("src_url"))}</td><td class="src"><a href="${esc(m.source_url)}" target="_blank" rel="noopener">${esc(m.source_url)}</a></td></tr>
        <tr><td>${esc(t("src_title_field"))}</td><td>${esc(m.source_title)}</td></tr>
        <tr><td>${esc(t("src_updated"))}</td><td>${esc(m.source_last_updated_on_page)}</td></tr>
        <tr><td>${esc(t("src_captured"))}</td><td>${esc(m.captured_at)}</td></tr>
        <tr><td>${esc(t("src_path"))}</td><td>${esc(m.captured_via)}</td></tr>
        <tr><td>${esc(t("src_api"))}</td><td>${esc(t("src_api_none"))}</td></tr>
      </tbody></table></div>
    <div class="card"><h3>${esc(t("src_licence"))}</h3>
      <p class="note">${esc(t("src_licence_text"))}</p>
      <p class="note"><a href="${esc(m.licence_url)}" target="_blank" rel="noopener">${esc(m.licence_url)}</a></p>
      <div class="callout warn">${state.lang === "ar"
        ? "الاستخدام التجاري غير مسموح بهذه المواد دون إذن من الأمم المتحدة؛ وهذا التطبيق للاستخدام الخاص فقط."
        : "Commercial use of this material is not permitted without the UN's permission; this app is for private use only."}</div></div>
  </div>
  <div class="grid g2" style="margin-top:16px">
    <div class="card"><h3>${esc(t("method_title"))}</h3><ul class="tight">${I18N[state.lang].method_items.map(x => `<li>${esc(x)}</li>`).join("")}</ul></div>
    <div class="card"><h3>${esc(t("limits_title"))}</h3><ul class="tight">${I18N[state.lang].limits_items.map(x => `<li>${esc(x)}</li>`).join("")}</ul></div>
  </div>
  <div class="card" style="margin-top:16px"><h3>${esc(t("verify_title"))}</h3>${vBlock}
    <p class="note" style="margin-top:8px">${state.lang === "ar"
      ? "يعيد سكربت مستقل حساب " + (V ? V.checked : "") + " رقماً من ملفات البيانات الخام دون أي شيفرة مشتركة مع هذه الصفحة، ثم يقارنها بما تطبعه الصفحة في متصفح حقيقي."
      : "An independent script recomputes " + (V ? V.checked : "") + " figures from the raw data files with no code shared with this page, then compares them with what this page prints in a real browser."}</p></div>`;
}

function wireMore() {
  // comparison chips
  const chips = document.querySelectorAll("#cmpChips button");
  chips.forEach(b => {
    b.onclick = () => {
      const n = b.dataset.cmp;
      const i = state.compare.indexOf(n);
      if (i >= 0) { if (state.compare.length > 1) state.compare.splice(i, 1); }
      else { if (state.compare.length >= 3) state.compare.shift(); state.compare.push(n); }
      render();
    };
  });
  const ms = document.getElementById("measureSel");
  if (ms) ms.onchange = e => { state.measure = e.target.value; render(); };

  // simulation inputs
  const bind = (id, key, cast) => {
    const el = document.getElementById(id);
    if (el) el.onchange = e => { state.sim[key] = cast(e.target.value); render(); };
  };
  bind("projYear", "projYear", Number);
  bind("revYear", "revYear", Number);
  bind("revCountry", "revCountry", String);
  bind("cycle", "cycle", Number);
  bind("dpr", "docsPerRound", Number);
  bind("ageN", "ageN", Number);
  bind("ageYear", "ageYear", Number);

  // analyses filters
  const search = document.getElementById("anSearch");
  if (search) {
    search.oninput = e => {
      state.anQuery = e.target.value;
      const el = document.getElementById("screen-analyses");
      el.innerHTML = viewAnalyses();
      wireMore();
      const s2 = document.getElementById("anSearch");
      if (s2) { s2.focus(); s2.setSelectionRange(s2.value.length, s2.value.length); }
    };
  }
  document.querySelectorAll("#anChips button").forEach(b => {
    b.onclick = () => { state.anSection = b.dataset.sec; render(); };
  });
}

function boot() {
  document.querySelectorAll("nav.tabs button").forEach(b => {
    b.onclick = () => go(b.dataset.screen);
  });
  document.querySelectorAll(".langtoggle button").forEach(b => {
    b.onclick = () => setLang(b.dataset.lang);
  });
  const sel = document.getElementById("defaultLang");
  if (sel) sel.onchange = e => {
    try { localStorage.setItem("escwa_default_lang", e.target.value); } catch (err) {}
    setLang(e.target.value);
  };
  let lang = "en";
  try { lang = localStorage.getItem("escwa_default_lang") || "en"; } catch (err) {}
  if (lang !== "ar" && lang !== "en") lang = "en";
  setLang(lang);
  go("overview");
}
document.addEventListener("DOMContentLoaded", boot);
