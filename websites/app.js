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

  if (layerVis.ports) {
    for (const p of item.ports) {
      const color = p.role === "abut" ? "#8275e8" : "#b7df69";
      inner += `<circle cx="${p.xy[0]}" cy="${p.xy[1]}" r="2.8" fill="${color}" stroke="#151b20" stroke-width="0.7"/>`;
    }
  }
  inner += `</g>`;

  // Port labels upright outside flipped group
  if (layerVis.ports) {
    for (const p of item.ports) {
      const lx = p.xy[0] + 3.5;
      const ly = h - p.xy[1] - 2.5;
      inner += `<text x="${lx}" y="${ly}" font-size="6.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">${p.name}</text>`;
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
    <article class="topo-card">
      <div class="topo-card-head">
        <h3 class="topo-title">${it.display_name || it.id}</h3>
        ${kindPill}
      </div>
      <div class="svg-frame">${renderSVG(it)}</div>
      <p class="topo-desc">${it.description}</p>
      <div class="topo-footer">
        <div style="display:flex; gap:5px; flex-wrap:wrap;">${drcPill}${lvsPill}</div>
        <a class="btn-neo btn-yellow" style="padding:4px 10px; font-size:0.76rem;" href="${it.gds_url}" download>GDS</a>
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
}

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
      <tr>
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
        <td><a class="btn-neo btn-cyan" style="padding:3px 9px; font-size:0.75rem;" href="${it.gds_url}" download>Download</a></td>
      </tr>
    `
    )
    .join("");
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
