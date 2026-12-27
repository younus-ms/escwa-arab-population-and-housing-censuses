/* Comparison and simulation screens. */
function medianOf(a) {
  const s = a.slice().sort((x, y) => x - y);
  const n = s.length;
  return n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2;
}

function viewComparison() {
  const chips = DATA.countries.map(c => `<button data-cmp="${esc(c.name)}" aria-pressed="${state.compare.indexOf(c.name) >= 0}">${esc(cname(c))}</button>`).join("");
  const picked = state.compare.map(n => C[n]);
  const chartData = picked.map(c => ({ label: cshort(c), value: c.mean_interval || 0, color: c.mean_interval ? "#0f6b63" : "#c9d4d1" }));
  const rows = [
    ["col_rounds", c => c.n_rounds],
    ["col_first", c => c.first],
    ["col_last", c => c.last],
    ["col_mean", c => n1(c.mean_interval)],
    ["col_age", c => c.stale_years],
    ["col_docs", c => c.docs_total],
    [null, c => n2(c.docs_per_round) + " " + (state.lang === "ar" ? "وثيقة/جولة" : "docs/round")],
    [null, c => n1(pct(c.n_rounds - c.rounds_without_doc.length, c.n_rounds)) + "% " + t("col_cov")],
    ["col_links", c => c.rounds_with_link]
  ];
  const table = `<table><thead><tr><th>${esc(t("cmp_measure"))}</th>${picked.map(c => `<th class="num">${esc(cname(c))}</th>`).join("")}</tr></thead><tbody>
    ${rows.map(r => `<tr><td>${r[0] ? esc(t(r[0])) : ""}</td>${picked.map(c => `<td class="num">${esc(String(r[1](c)))}</td>`).join("")}</tr>`).join("")}
  </tbody></table>`;

  const measures = [
    ["rounds", c => c.n_rounds, t("measure_rounds")],
    ["mean", c => c.mean_interval, t("measure_mean")],
    ["age", c => c.stale_years, t("measure_age")],
    ["docs", c => c.docs_per_round, t("measure_docs")],
    ["cov", c => pct(c.n_rounds - c.rounds_without_doc.length, c.n_rounds), t("measure_doc_cov")]
  ];
  const cur = measures.filter(m => m[0] === state.measure)[0] || measures[0];
  const ranked = DATA.countries.slice().filter(c => cur[1](c) !== null).sort((a, b) => cur[1](b) - cur[1](a));
  const rankRows = ranked.map((c, i) => `<tr><td class="num">${i + 1}</td><td>${esc(cname(c))}</td>
    <td class="num">${n1(cur[1](c))}</td><td><span class="tag plain">${esc(gname(c.group))}</span></td></tr>`).join("");
  const rankChart = hBarChart(ranked.map(c => ({ label: cshort(c), value: cur[1](c) })), { w: 760, rowH: 20, labelW: state.lang === "ar" ? 190 : 160, rtl: state.lang === "ar", title: cur[2] });

  return `<h2 class="sect">${esc(t("nav_comparison"))}</h2>
  <p class="lead">${esc(t("cmp_pick"))}</p>
  <div class="chips" id="cmpChips">${chips}</div>
  <div class="card"><h3>${esc(t("cmp_chart"))}</h3><p class="cap">${esc(t("cmp_chart_cap"))}</p>
    ${refBarChart(chartData, { w: 720, h: 280, rtl: state.lang === "ar", ref: 10, title: t("cmp_chart") })}
    <div class="legend"><span><i style="background:#0f6b63"></i>${state.lang === "ar" ? "متوسط الفاصل (سنوات)" : "mean interval (years)"}</span>
      <span><i style="background:#a8412a"></i>${state.lang === "ar" ? "المرجع: 10 سنوات" : "reference: 10 years"}</span></div>
    ${explain("exp_comparison")}</div>
  <div class="card" style="margin-top:16px"><h3>${esc(t("cmp_table"))}</h3>${table}</div>
  <div class="card" style="margin-top:16px"><h3>${esc(t("cmp_rank"))}</h3><p class="cap">${esc(t("cmp_rank_cap"))}</p>
    <div class="controls"><label for="measureSel">${esc(t("cmp_measure"))}</label>
      <select id="measureSel">${measures.map(m => `<option value="${m[0]}"${m[0] === state.measure ? " selected" : ""}>${esc(m[2])}</option>`).join("")}</select></div>
    ${rankChart}
    <div class="tablewrap" style="margin-top:10px"><table><thead><tr><th class="num">#</th><th>${esc(t("col_country"))}</th>
      <th class="num">${esc(cur[2])}</th><th>${esc(t("col_group"))}</th></tr></thead><tbody>${rankRows}</tbody></table></div>
    ${explain("exp_rank")}</div>`;
}

function viewSimulation() {
  const s = state.sim;
  const withCadence = DATA.countries.filter(c => c.mean_interval !== null);
  const due = withCadence.filter(c => Math.round(c.last + c.mean_interval) <= s.projYear);
  const dueList = due.slice().sort((a, b) => (a.last + a.mean_interval) - (b.last + b.mean_interval))
    .map(c => `<li>${esc(cname(c))} — ${c.last} + ${n1(c.mean_interval)} = <b>${Math.round(c.last + c.mean_interval)}</b></li>`).join("");

  const rc = C[s.revCountry];
  const need = s.revYear - rc.last;
  const gap = need - (rc.mean_interval || 0);

  let model = 0, actual = 0;
  DATA.countries.forEach(c => {
    for (let k = 0; k < 40; k++) {
      const y = c.first + k * s.cycle;
      if (y >= 1990 && y <= 2024) model++;
    }
    actual += c.years.filter(y => y >= 1990 && y <= 2024).length;
  });

  const undoc = 58 - 35;
  const docsNeeded = undoc * s.docsPerRound;
  const covNow = pct(35, 58);
  const covAfter = pct(35 + Math.min(undoc, Math.floor(docsNeeded / Math.max(1, s.docsPerRound))), 58);

  const ages = DATA.countries.map(c => c.stale_years).sort((a, b) => b - a);
  const refreshed = ages.map((a, i) => i < s.ageN ? (s.ageYear - 2026) : a);
  const medNow = medianOf(ages), medAfter = medianOf(refreshed);

  const meas = `<span class="tag ok">${esc(t("sim_label_measured"))}</span>`;
  const proj = `<span class="tag warn">${esc(t("sim_label_projected"))}</span>`;

  return `<h2 class="sect">${esc(t("nav_simulation"))}</h2>
  <p class="lead">${esc(t("sim_proj_help"))}</p>
  ${explain("exp_simulation")}

  <div class="card" style="margin-top:14px"><h3>${esc(t("sim_proj_title"))}</h3>
    <div class="controls"><label for="projYear">${esc(t("sim_year"))}</label>
      <input id="projYear" type="number" min="2027" max="2040" value="${s.projYear}">${proj}</div>
    <div class="simout">
      <div class="box"><div class="v" data-fig="SIM1|due|${due.length}">${due.length}</div><div class="l">${esc(t("sim_due"))} ${s.projYear}</div></div>
      <div class="box"><div class="v">${withCadence.length - due.length}</div><div class="l">${state.lang === "ar" ? "دول إسقاطها بعد الهدف" : "countries due after the target"}</div></div>
      <div class="box"><div class="v">${withCadence.length}</div><div class="l">${state.lang === "ar" ? "دول لها إيقاع مقيس" : "countries with a measured cadence"}</div></div>
    </div>
    <div class="formula">projected next = last year + mean interval${"\n"}e.g. Egypt 2017 + ${n1(C["Egypt"].mean_interval)} = ${Math.round(C["Egypt"].last + C["Egypt"].mean_interval)}; target = ${s.projYear}</div>
    <ul class="tight">${dueList || `<li>${esc(t("series_none"))}</li>`}</ul></div>

  <div class="card" style="margin-top:14px"><h3>${esc(t("sim_rev_title"))}</h3>
    <p class="cap">${esc(t("sim_rev_help"))}</p>
    <div class="controls"><label for="revCountry">${esc(t("sim_rev_country"))}</label>
      <select id="revCountry">${DATA.countries.map(c => `<option value="${esc(c.name)}"${c.name === s.revCountry ? " selected" : ""}>${esc(cname(c))}</option>`).join("")}</select>
      <label for="revYear">${esc(t("sim_year"))}</label><input id="revYear" type="number" min="2027" max="2040" value="${s.revYear}">${proj}</div>
    <div class="simout">
      <div class="box"><div class="v" data-fig="SIM2|needed|${need}">${need}</div><div class="l">${esc(t("sim_rev_needed"))}</div></div>
      <div class="box"><div class="v">${rc.mean_interval === null ? "—" : n1(rc.mean_interval)}</div><div class="l">${esc(t("sim_rev_mean"))} ${meas}</div></div>
      <div class="box"><div class="v">${rc.mean_interval === null ? "—" : n1(gap)}</div><div class="l">${esc(t("sim_rev_gap"))}</div></div>
    </div>
    <div class="formula">required interval = ${s.revYear} − ${rc.last} = ${need} years${rc.mean_interval === null ? "" : `; its mean = ${n1(rc.mean_interval)} → ${n1(gap)} years beyond`}</div></div>

  <div class="card" style="margin-top:14px"><h3>${esc(t("sim_cycle_title"))}</h3>
    <p class="cap">${esc(t("sim_cycle_help"))}</p>
    <div class="controls"><label for="cycle">${esc(t("sim_cycle"))}</label>
      <input id="cycle" type="number" min="5" max="20" value="${s.cycle}">${proj}</div>
    <div class="simout">
      <div class="box"><div class="v" data-fig="SIM3|model|${model}">${model}</div><div class="l">${esc(t("sim_model"))}</div></div>
      <div class="box"><div class="v">${actual}</div><div class="l">${esc(t("sim_actual"))} ${meas}</div></div>
      <div class="box"><div class="v">${model - actual}</div><div class="l">${esc(t("sim_shortfall"))}</div></div>
    </div>
    <div class="formula">model rounds = Σ count of (first + k×${s.cycle}) inside 1990–2024 = ${model}; actual = ${actual}</div></div>

  <div class="card" style="margin-top:14px"><h3>${esc(t("sim_doc_title"))}</h3>
    <p class="cap">${esc(t("sim_doc_help"))}</p>
    <div class="controls"><label for="dpr">${esc(t("sim_doc_per_round"))}</label>
      <input id="dpr" type="number" min="1" max="3" value="${s.docsPerRound}">${proj}</div>
    <div class="simout">
      <div class="box"><div class="v" data-fig="SIM4|needed|${docsNeeded}">${docsNeeded}</div><div class="l">${esc(t("sim_doc_needed"))}</div></div>
      <div class="box"><div class="v">${n1(covNow)}%</div><div class="l">${esc(t("sim_doc_now"))} ${meas}</div></div>
      <div class="box"><div class="v">${n1(covAfter)}%</div><div class="l">${esc(t("sim_doc_after"))} ${proj}</div></div>
    </div>
    <div class="formula">documents needed = ${undoc} undocumented rounds × ${s.docsPerRound} = ${docsNeeded}; coverage = (35 + ${Math.min(undoc, Math.floor(docsNeeded / Math.max(1, s.docsPerRound)))}) ÷ 58 = ${n1(covAfter)}%</div></div>

  <div class="card" style="margin-top:14px"><h3>${esc(t("sim_age_title"))}</h3>
    <p class="cap">${esc(t("sim_age_help"))}</p>
    <div class="controls"><label for="ageN">${esc(t("sim_age_n"))}</label>
      <input id="ageN" type="number" min="1" max="22" value="${s.ageN}">
      <label for="ageYear">${esc(t("sim_age_target"))}</label><input id="ageYear" type="number" min="2027" max="2040" value="${s.ageYear}">${proj}</div>
    <div class="simout">
      <div class="box"><div class="v">${n1(medNow)}</div><div class="l">${esc(t("sim_age_median_now"))} ${meas}</div></div>
      <div class="box"><div class="v" data-fig="SIM5|median_after|${n1(medAfter)}">${n1(medAfter)}</div><div class="l">${esc(t("sim_age_median_after"))}</div></div>
      <div class="box"><div class="v">${n1(medNow - medAfter)}</div><div class="l">${state.lang === "ar" ? "سنوات التحسن" : "years gained"}</div></div>
    </div>
    <div class="formula">new age of a refreshed entry = ${s.ageYear} − 2026 = ${s.ageYear - 2026} years; median of 22 ages after refreshing the ${s.ageN} oldest = ${n1(medAfter)}</div></div>`;
}
