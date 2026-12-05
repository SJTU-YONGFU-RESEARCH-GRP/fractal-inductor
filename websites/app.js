let catalogData = { items: [], stackups: [] };
let activeCategory = "all";
let activeStackup = "GENERIC_2L_10U_1U";
let searchQuery = "";

const layerVis = { pri: true, sec: true, via: true, ports: true };

function polyPointsAttr(pts) {
  return pts.map(([x, y]) => `${x},${y}`).join(" ");
}

function renderSVG(item) {
  const [w, h] = item.cell_size_um;
  const [rows, cols] = item.grid || [1, 1];
  const pad = 6;
  const vb = `${-pad} ${-pad} ${w + 2 * pad} ${h + 2 * pad}`;

  let inner = "";
  // Flip Y axis so +y points up like standard GDS/layout coordinates
  inner += `<g transform="translate(0, ${h}) scale(1, -1)">`;

  // Cell boundary & tile gridlines
  inner += `<rect x="0" y="0" width="${w}" height="${h}" fill="#fffaf0" stroke="#151b20" stroke-width="0.8"/>`;
  if (cols > 1) {
    const cw = w / cols;
    for (let c = 1; c < cols; c++) {
      inner += `<line x1="${c * cw}" y1="0" x2="${c * cw}" y2="${h}" stroke="#151b20" stroke-width="0.6" stroke-dasharray="3,2" opacity="0.5"/>`;
    }
  }
  if (rows > 1) {
    const ch = h / rows;
    for (let r = 1; r < rows; r++) {
      inner += `<line x1="0" y1="${r * ch}" x2="${w}" y2="${r * ch}" stroke="#151b20" stroke-width="0.6" stroke-dasharray="3,2" opacity="0.5"/>`;
    }
  }

  if (layerVis.sec) {
    for (const pts of item.layers.secondary) {
      inner += `<polygon points="${polyPointsAttr(pts)}" fill="#22bfd7" fill-opacity="0.55" stroke="#151b20" stroke-width="0.6"/>`;
    }
  }
  if (layerVis.pri) {
    for (const pts of item.layers.primary) {
      inner += `<polygon points="${polyPointsAttr(pts)}" fill="#f38469" fill-opacity="0.65" stroke="#151b20" stroke-width="0.6"/>`;
    }
  }
  if (layerVis.via) {
    for (const pts of item.layers.via) {
      inner += `<polygon points="${polyPointsAttr(pts)}" fill="#ffc83e" fill-opacity="0.95" stroke="#151b20" stroke-width="0.45"/>`;
    }
  }

  const scale = Math.max(w, h) / 100;
  if (layerVis.ports) {
    for (const p of item.ports) {
      const color = p.role === "abut" ? "#8275e8" : "#b7df69";
      inner += `<circle cx="${p.xy[0]}" cy="${p.xy[1]}" r="${(2.8 * scale).toFixed(2)}" fill="${color}" stroke="#151b20" stroke-width="${(0.7 * scale).toFixed(2)}"/>`;
    }
  }
  inner += `</g>`;

  // Port labels upright outside flipped group
  if (layerVis.ports) {
    for (const p of item.ports) {
      const lx = p.xy[0] + 3.5 * scale;
      const ly = h - p.xy[1] - 2.5 * scale;
      inner += `<text x="${lx}" y="${ly}" font-size="${(6.5 * scale).toFixed(1)}" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">${p.name}</text>`;
    }
  }

  return `<svg viewBox="${vb}" xmlns="http://www.w3.org/2000/svg">${inner}</svg>`;
}

function renderCard(it) {
  const kindPill =
    it.category === "motif"
      ? `<span class="pill pill-purple">motif</span>`
      : `<span class="pill pill-cyan">${it.device_kind}</span>`;
  const drcPill = it.drc_passed
    ? `<span class="pill pill-lime">DRC OK</span>`
    : `<span class="pill pill-coral">DRC FAIL</span>`;
  const lvsPill = it.lvs_passed
    ? `<span class="pill pill-lime">LVS OK</span>`
    : `<span class="pill pill-coral">LVS FAIL</span>`;

  return `
    <article class="topo-card" data-item-id="${it.id}">
      <div class="topo-card-head">
        <h3 class="topo-title">${it.display_name || it.id}</h3>
        ${kindPill}
      </div>
      <div class="svg-frame">${renderSVG(it)}</div>
      <p class="topo-desc">${it.description}</p>
      <div class="topo-footer">
        <div style="display:flex; gap:5px; flex-wrap:wrap;">${drcPill}${lvsPill}</div>
        <a class="btn-neo btn-yellow" style="padding:4px 10px; font-size:0.76rem;" href="${it.gds_url}" download onclick="event.stopPropagation()">GDS</a>
      </div>
    </article>
  `;
}

function renderGallery() {
  const container = document.getElementById("gallery-sections");
  const filtered = catalogData.items.filter((it) => {
    if (it.stackup !== activeStackup) return false;
    if (activeCategory !== "all" && it.category !== activeCategory) return false;
    if (searchQuery) {
      const q = searchQuery.toLowerCase();
      return (
        (it.display_name || it.id).toLowerCase().includes(q) ||
        it.id.toLowerCase().includes(q) ||
        it.description.toLowerCase().includes(q) ||
        it.device_kind.toLowerCase().includes(q)
      );
    }
    return true;
  });

  const sections = [
    { key: "standalone", title: "Non-Grid (Standalone) Topologies", badge: "pill-cyan" },
    { key: "abutted", title: "Grid-Abutted Composite Devices", badge: "pill-yellow" },
    { key: "motif", title: "Abuttable Unit-Cell Motifs (Incomplete Alone)", badge: "pill-purple" },
  ];

  let html = "";
  for (const sec of sections) {
    const group = filtered.filter((it) => it.category === sec.key);
    if (group.length === 0) continue;
    html += `
      <div style="margin-bottom:26px;">
        <div style="display:flex; align-items:center; gap:10px; margin-bottom:12px; padding-bottom:6px; border-bottom:2px solid var(--paper-deep);">
          <h3 style="margin:0; font-size:1.08rem; font-weight:900;">${sec.title}</h3>
          <span class="pill ${sec.badge}">${group.length}</span>
        </div>
        <div class="gallery-grid">${group.map(renderCard).join("")}</div>
      </div>
    `;
  }
  container.innerHTML = html || `<p class="section-sub">No matching topologies found.</p>`;
  container.querySelectorAll(".topo-card").forEach((card) => {
    card.addEventListener("click", () => openDetailModal(card.dataset.itemId));
  });
}

function renderCurveSVG(freqs, seriesList, yLabel) {
  const w = 520, h = 225, ml = 54, mr = 18, mt = 28, mb = 34;
  const pw = w - ml - mr, ph = h - mt - mb;
  const allY = seriesList.flatMap((s) => s.values);
  let minY = Math.min(...allY), maxY = Math.max(...allY);
  if (Math.abs(maxY - minY) < 1e-6) { minY -= 1; maxY += 1; }
  const padY = 0.1 * (maxY - minY);
  minY -= padY; maxY += padY;
  const minX = freqs[0], maxX = freqs[freqs.length - 1];
  const sx = (f) => ml + ((f - minX) / (maxX - minX)) * pw;
  const sy = (v) => mt + ph - ((v - minY) / (maxY - minY)) * ph;

  let svg = `<svg viewBox="0 0 ${w} ${h}" style="width:100%; height:auto; background:#fff; border:2px solid #151b20; border-radius:8px;">`;
  // Top legend bar
  let lx = ml;
  for (const s of seriesList) {
    const dash = s.dashed ? 'stroke-dasharray="4,2"' : "";
    svg += `<line x1="${lx}" y1="14" x2="${lx + 16}" y2="14" stroke="${s.color}" stroke-width="2.6" ${dash}/>`;
    svg += `<text x="${lx + 20}" y="17.5" font-size="9.5" font-family="Inter, sans-serif" font-weight="700" fill="#151b20">${s.label || ""}</text>`;
    lx += 28 + (s.label ? s.label.length * 6.0 : 40);
  }
  svg += `<rect x="${ml}" y="${mt}" width="${pw}" height="${ph}" fill="#fffaf0" stroke="#151b20" stroke-width="1.2"/>`;
  for (let i = 0; i <= 4; i++) {
    const frac = i / 4;
    const gx = ml + frac * pw;
    const gy = mt + ph - frac * ph;
    svg += `<line x1="${gx}" y1="${mt}" x2="${gx}" y2="${mt + ph}" stroke="#eee4c8" stroke-width="1"/>`;
    svg += `<line x1="${ml}" y1="${gy}" x2="${ml + pw}" y2="${gy}" stroke="#eee4c8" stroke-width="1"/>`;
    svg += `<text x="${gx}" y="${mt + ph + 13}" text-anchor="middle" font-size="9" font-family="JetBrains Mono, monospace" fill="#151b20">${(minX + frac * (maxX - minX)).toFixed(0)}</text>`;
    svg += `<text x="${ml - 6}" y="${gy + 3}" text-anchor="end" font-size="9" font-family="JetBrains Mono, monospace" fill="#151b20">${(minY + frac * (maxY - minY)).toFixed(1)}</text>`;
  }
  for (const s of seriesList) {
    const pts = freqs.map((f, i) => `${sx(f).toFixed(1)},${sy(s.values[i]).toFixed(1)}`).join(" ");
    const dash = s.dashed ? 'stroke-dasharray="5,3"' : "";
    svg += `<polyline points="${pts}" fill="none" stroke="${s.color}" stroke-width="2.4" ${dash}/>`;
  }
  svg += `<text x="${ml + pw / 2}" y="${h - 6}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#151b20">Frequency (GHz)</text>`;
  svg += `<text x="14" y="${mt + ph / 2}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#151b20" transform="rotate(-90, 14, ${mt + ph / 2})">${yLabel}</text>`;
  svg += `</svg>`;
  return svg;
}

function openDetailModal(itemId) {
  const it = catalogData.items.find((x) => x.id === itemId && x.stackup === activeStackup);
  if (!it) return;

  document.getElementById("modal-title").textContent = it.display_name || it.id;
  document.getElementById("modal-gds-btn").href = it.gds_url;
  document.getElementById("modal-badges").innerHTML = `
    <span class="pill pill-cyan">${it.device_kind}</span>
    <span class="pill ${it.drc_passed ? "pill-lime" : "pill-coral"}">${it.drc_passed ? "DRC PASS" : "DRC FAIL"}</span>
    <span class="pill ${it.lvs_passed ? "pill-lime" : "pill-coral"}">${it.lvs_passed ? "LVS PASS" : "LVS FAIL"}</span>
    <span class="pill pill-yellow">${it.em_source}</span>
  `;

  const pi = it.pi_model;
  const sp = it.sparameters;
  const hasFit = Boolean(sp.has_openems_fit);
  const is2Port = Boolean(sp.is_2port_em);
  const sCurves = renderCurveSVG(
    sp.freqs_ghz,
    hasFit
      ? is2Port
        ? [
            { color: "#f38469", values: sp.s11_db, label: "openEMS S11" },
            { color: "#22bfd7", values: sp.s21_db, label: "openEMS S21" },
            { color: "#151b20", values: sp.s11_fit_db, label: "Fit S11", dashed: true },
          ]
        : [
            { color: "#f38469", values: sp.s11_db, label: "openEMS S11" },
            { color: "#151b20", values: sp.s21_db, label: "Fitted pi-Model", dashed: true },
          ]
      : [
          { color: "#f38469", values: sp.s11_db, label: "Model S11" },
          { color: "#22bfd7", values: sp.s21_db, label: "Model S21" },
        ],
    "Magnitude (dB)"
  );
  const qCurves = renderCurveSVG(
    sp.freqs_ghz,
    hasFit
      ? [
          { color: "#0d9488", values: sp.q, label: "openEMS Q(f)" },
          { color: "#151b20", values: sp.q_fit, label: "Fitted Q(f)", dashed: true },
        ]
      : [{ color: "#0d9488", values: sp.q, label: "Model Q(f)" }],
    "Quality Factor Q"
  );

  document.getElementById("modal-body").innerHTML = `
    <div class="modal-grid">
      <div class="modal-preview-wrap">
        <div class="svg-frame">${renderSVG(it)}</div>
        <p style="font-size:0.86rem; color:var(--ink-light); margin:10px 0 8px; text-align:center;">${it.description}</p>
        <div style="font-size:0.78rem; font-family:var(--font-mono); background:#fff; border:var(--border-ink); border-radius:8px; padding:10px;">
          <div><strong>Class:</strong> ${it.id}</div>
          <div><strong>Footprint:</strong> ${it.cell_size_um[0]} &times; ${it.cell_size_um[1]} &micro;m (${it.grid[0]}&times;${it.grid[1]})</div>
          <div><strong>Ports:</strong> ${it.ports.map((p) => p.name).join(", ")}</div>
        </div>
      </div>

      <div>
        <h3 style="margin:0 0 8px; font-size:1rem;">Equivalent Mathematical &pi;-Model (${it.em_source})</h3>
        <div class="eq-box">
          Z<sub>series</sub>(f) = [R<sub>DC</sub> + R<sub>skin</sub>&radic;f<sub>GHz</sub>] + j&omega;L<sub>s</sub> &nbsp;|&nbsp;
          Y<sub>series</sub>(f) = Z<sub>series</sub><sup>&minus;1</sup> + j&omega;C<sub>p</sub> &nbsp;|&nbsp;
          f<sub>SRF</sub> &approx; 1 / (2&pi;&radic;(L<sub>s</sub>(C<sub>p</sub> + 0.5C<sub>ox</sub>)))
        </div>
        <div class="kv-grid">
          <div class="kv-box"><div class="kv-label">L<sub>s</sub></div><div class="kv-val">${pi.l_s_nh} nH</div></div>
          <div class="kv-box"><div class="kv-label">R<sub>DC</sub></div><div class="kv-val">${pi.r_dc_ohm} &Omega;</div></div>
          <div class="kv-box"><div class="kv-label">R<sub>skin</sub></div><div class="kv-val">${pi.r_skin_ohm_per_sqrt_ghz} &Omega;/&radic;GHz</div></div>
          <div class="kv-box"><div class="kv-label">C<sub>p</sub> / C<sub>ox</sub></div><div class="kv-val">${pi.c_p_ff} / ${pi.c_ox_ff} fF</div></div>
          <div class="kv-box"><div class="kv-label">Q<sub>peak</sub></div><div class="kv-val">${it.metrics.q_peak}</div></div>
          <div class="kv-box"><div class="kv-label">f<sub>SRF</sub></div><div class="kv-val">${it.metrics.f_srf_ghz} GHz</div></div>
          ${pi.k_coupling > 0 ? `<div class="kv-box"><div class="kv-label">Coupling k</div><div class="kv-val">${pi.k_coupling}</div></div>` : ""}
        </div>
      </div>

      <div>
        <h3 style="margin:0 0 8px; font-size:1rem;">S-Parameters (S11 / S21) vs. Frequency</h3>
        ${sCurves}
      </div>

      <div>
        <h3 style="margin:0 0 8px; font-size:1rem;">Quality Factor Q(f) vs. Frequency</h3>
        ${qCurves}
      </div>
    </div>
  `;

  document.getElementById("detail-modal").classList.add("open");
}

document.getElementById("modal-close-btn").addEventListener("click", () => {
  document.getElementById("detail-modal").classList.remove("open");
});
document.getElementById("detail-modal").addEventListener("click", (e) => {
  if (e.target.id === "detail-modal") {
    document.getElementById("detail-modal").classList.remove("open");
  }
});

let dbSearchQuery = "";

function renderTable() {
  const tbody = document.querySelector("#catalog-table tbody");
  const items = catalogData.items.filter((it) => {
    if (it.stackup !== activeStackup) return false;
    if (dbSearchQuery) {
      const q = dbSearchQuery.toLowerCase();
      return (
        it.id.toLowerCase().includes(q) ||
        it.category.toLowerCase().includes(q) ||
        it.device_kind.toLowerCase().includes(q)
      );
    }
    return true;
  });
  tbody.innerHTML = items
    .map(
      (it) => `
      <tr data-item-id="${it.id}" style="cursor:pointer;" title="Click to inspect layout, pi-model & S-parameters">
        <td style="font-weight:800;">${it.display_name || it.id}</td>
        <td><span class="pill">${it.category === "standalone" ? "Non-Grid" : it.category === "abutted" ? "Grid-Abutted" : "Motif"}</span></td>
        <td>${it.device_kind}</td>
        <td class="mono">${it.cell_size_um[0]}&times;${it.cell_size_um[1]}</td>
        <td class="mono">${it.metrics.wire_length_um}</td>
        <td class="mono">${it.metrics.r_dc_ohm}</td>
        <td class="mono">${it.metrics.est_l_nh}</td>
        <td class="mono">${it.num_external_ports}</td>
        <td>${it.drc_passed ? '<span class="pill pill-lime">PASS</span>' : '<span class="pill pill-coral">FAIL</span>'}</td>
        <td>${it.lvs_passed ? '<span class="pill pill-lime">PASS</span>' : '<span class="pill pill-coral">FAIL</span>'}</td>
        <td><a class="btn-neo btn-cyan" style="padding:3px 9px; font-size:0.75rem;" href="${it.gds_url}" download onclick="event.stopPropagation()">Download</a></td>
      </tr>
    `
    )
    .join("");
  tbody.querySelectorAll("tr").forEach((tr) => {
    tr.addEventListener("click", () => openDetailModal(tr.dataset.itemId));
  });
}

function computeParetoIds(items) {
  // Maximize est_l_nh, minimize r_dc_ohm among complete devices
  const complete = items.filter((it) => it.is_complete_device);
  const paretoIds = new Set();
  for (const a of complete) {
    let dominated = false;
    for (const b of complete) {
      if (b.id === a.id) continue;
      const betterOrEqualR = b.metrics.r_dc_ohm <= a.metrics.r_dc_ohm;
      const betterOrEqualL = b.metrics.est_l_nh >= a.metrics.est_l_nh;
      const strictlyBetter = b.metrics.r_dc_ohm < a.metrics.r_dc_ohm || b.metrics.est_l_nh > a.metrics.est_l_nh;
      if (betterOrEqualR && betterOrEqualL && strictlyBetter) {
        dominated = true;
        break;
      }
    }
    if (!dominated) paretoIds.add(a.id);
  }
  return paretoIds;
}

let paretoZoom = 1.0;

function renderParetoAndScaling() {
  const items = catalogData.items.filter((it) => it.stackup === activeStackup && it.is_complete_device);
  const paretoIds = computeParetoIds(items);

  // 1. Pareto Scatter SVG (Top-Down wide format with axis ticks, gridlines, and zoom)
  const w = 880, h = 340, ml = 68, mr = 32, mt = 24, mb = 46;
  const pw = w - ml - mr, ph = h - mt - mb;
  const baseMaxR = Math.max(0.2, ...items.map((it) => it.metrics.r_dc_ohm)) * 1.15;
  const baseMaxL = Math.max(0.2, ...items.map((it) => it.metrics.est_l_nh)) * 1.15;
  const maxR = baseMaxR / paretoZoom;
  const maxL = baseMaxL / paretoZoom;
  const sx = (r) => ml + (r / maxR) * pw;
  const sy = (l) => mt + ph - (l / maxL) * ph;

  let svgPareto = `<svg viewBox="0 0 ${w} ${h}" style="width:100%; height:auto;">`;
  svgPareto += `<defs><clipPath id="plot-clip"><rect x="${ml}" y="${mt}" width="${pw}" height="${ph}"/></clipPath></defs>`;
  svgPareto += `<rect x="${ml}" y="${mt}" width="${pw}" height="${ph}" fill="#fffaf0" stroke="#151b20" stroke-width="1.8"/>`;

  // Gridlines & ticks (5 steps)
  for (let i = 0; i <= 5; i++) {
    const frac = i / 5;
    const xVal = frac * maxR;
    const yVal = frac * maxL;
    const gx = ml + frac * pw;
    const gy = mt + ph - frac * ph;
    svgPareto += `<line x1="${gx}" y1="${mt}" x2="${gx}" y2="${mt + ph}" stroke="#eee4c8" stroke-width="1"/>`;
    svgPareto += `<line x1="${ml}" y1="${gy}" x2="${ml + pw}" y2="${gy}" stroke="#eee4c8" stroke-width="1"/>`;
    svgPareto += `<text x="${gx}" y="${mt + ph + 16}" text-anchor="middle" font-size="10" font-family="JetBrains Mono, monospace" fill="#151b20">${xVal.toFixed(2)}</text>`;
    svgPareto += `<text x="${ml - 8}" y="${gy + 3.5}" text-anchor="end" font-size="10" font-family="JetBrains Mono, monospace" fill="#151b20">${yVal.toFixed(2)}</text>`;
  }

  svgPareto += `<g clip-path="url(#plot-clip)">`;
  const frontPts = items
    .filter((it) => paretoIds.has(it.id))
    .sort((a, b) => a.metrics.r_dc_ohm - b.metrics.r_dc_ohm)
    .map((it) => `${sx(it.metrics.r_dc_ohm).toFixed(1)},${sy(it.metrics.est_l_nh).toFixed(1)}`);
  if (frontPts.length >= 2) {
    svgPareto += `<polyline points="${frontPts.join(" ")}" fill="none" stroke="#151b20" stroke-width="2.2" stroke-dasharray="6,4"/>`;
  }

  items.forEach((it, idx) => {
    const cx = sx(it.metrics.r_dc_ohm);
    const cy = sy(it.metrics.est_l_nh);
    const isP = paretoIds.has(it.id);
    const fill = isP ? "#ffc83e" : "#22bfd7";
    const r = isP ? 7.5 : 5.5;
    const dyLabel = idx % 2 === 0 ? -9 : 13;
    const name = it.display_name || it.id;
    svgPareto += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${fill}" stroke="#151b20" stroke-width="1.6"><title>${name}: L_est=${it.metrics.est_l_nh} nH, R_dc=${it.metrics.r_dc_ohm} Ohm</title></circle>`;
    svgPareto += `<text x="${cx + 9}" y="${cy + dyLabel * 0.4}" font-size="10" font-weight="${isP ? "800" : "600"}" font-family="Inter, sans-serif" fill="#151b20">${name}</text>`;
  });
  svgPareto += `</g>`;

  svgPareto += `<text x="${ml + pw / 2}" y="${h - 8}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#151b20">Estimated DC Resistance R_DC (&Omega;) &rarr;</text>`;
  svgPareto += `<text x="18" y="${mt + ph / 2}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#151b20" transform="rotate(-90, 18, ${mt + ph / 2})">Estimated Inductance L_est (nH) &rarr;</text>`;
  svgPareto += `</svg>`;
  document.getElementById("pareto-chart-wrap").innerHTML = svgPareto;

  // 2. Scaling Horizontal Bar SVG (wide format with clean axis)
  const sorted = [...items].sort((a, b) => b.metrics.wire_length_um - a.metrics.wire_length_um);
  const bh = Math.max(260, sorted.length * 32 + 40);
  const maxW = Math.max(100, ...sorted.map((it) => it.metrics.wire_length_um)) * 1.1;
  const labelW = 240, barMax = w - labelW - 90;
  let svgBar = `<svg viewBox="0 0 ${w} ${bh}" style="width:100%; height:auto;">`;
  sorted.forEach((it, idx) => {
    const y = 16 + idx * 32;
    const barW = (it.metrics.wire_length_um / maxW) * barMax;
    const fill = it.category === "abutted" ? "#8275e8" : "#f38469";
    const name = it.display_name || it.id;
    svgBar += `<text x="8" y="${y + 15}" font-size="10.5" font-weight="700" fill="#151b20">${name}</text>`;
    svgBar += `<rect x="${labelW}" y="${y + 2}" width="${barW}" height="18" rx="4" fill="${fill}" stroke="#151b20" stroke-width="1.4"/>`;
    svgBar += `<text x="${labelW + barW + 8}" y="${y + 15}" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">${it.metrics.wire_length_um} &mu;m</text>`;
  });
  svgBar += `</svg>`;
  document.getElementById("scaling-chart-wrap").innerHTML = svgBar;

  // 3. Scaling Table
  const tbody = document.querySelector("#pareto-table tbody");
  tbody.innerHTML = sorted
    .map(
      (it) => `
      <tr>
        <td style="font-weight:800;">${it.display_name || it.id}</td>
        <td><span class="pill">${it.category === "standalone" ? "Non-Grid" : "Grid-Abutted"}</span></td>
        <td class="mono">${it.grid[0]}&times;${it.grid[1]}</td>
        <td class="mono">${it.metrics.wire_length_um}</td>
        <td class="mono">${it.metrics.fill_pct}%</td>
        <td class="mono">${it.metrics.r_dc_ohm}</td>
        <td class="mono">${it.metrics.est_l_nh}</td>
        <td class="mono">${it.metrics.via_count}</td>
        <td>${paretoIds.has(it.id) ? '<span class="pill pill-yellow">Frontier</span>' : '<span class="pill">Dominated</span>'}</td>
      </tr>
    `
    )
    .join("");
}

async function init() {
  const res = await fetch("data/catalog.json");
  catalogData = await res.json();
  renderGallery();
  renderTable();
  renderParetoAndScaling();
}

document.querySelectorAll(".tab-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
    document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById(`tab-${btn.dataset.tab}`).classList.add("active");
  });
});

document.querySelectorAll(".cat-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".cat-btn").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    activeCategory = btn.dataset.cat;
    renderGallery();
  });
});

document.querySelectorAll(".stackup-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    activeStackup = btn.dataset.stackup;
    document.querySelectorAll(".stackup-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.stackup === activeStackup);
    });
    renderGallery();
    renderTable();
    renderParetoAndScaling();
  });
});

document.getElementById("db-search").addEventListener("input", (e) => {
  dbSearchQuery = e.target.value;
  renderTable();
});

document.getElementById("search-input").addEventListener("input", (e) => {
  searchQuery = e.target.value;
  renderGallery();
});

[
  ["tog-pri", "pri"],
  ["tog-sec", "sec"],
  ["tog-via", "via"],
  ["tog-ports", "ports"],
].forEach(([id, key]) => {
  document.getElementById(id).addEventListener("change", (e) => {
    layerVis[key] = e.target.checked;
    renderGallery();
  });
});

document.getElementById("pareto-zoom-in").addEventListener("click", () => {
  paretoZoom = Math.min(4.0, paretoZoom * 1.35);
  renderParetoAndScaling();
});
document.getElementById("pareto-zoom-out").addEventListener("click", () => {
  paretoZoom = Math.max(0.5, paretoZoom / 1.35);
  renderParetoAndScaling();
});
document.getElementById("pareto-zoom-reset").addEventListener("click", () => {
  paretoZoom = 1.0;
  renderParetoAndScaling();
});

init();
