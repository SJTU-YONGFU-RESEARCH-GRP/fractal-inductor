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

function renderGallery() {
  const grid = document.getElementById("gallery-grid");
  const filtered = catalogData.items.filter((it) => {
    if (it.stackup !== activeStackup) return false;
    if (activeCategory !== "all" && it.category !== activeCategory) return false;
    if (searchQuery) {
      const q = searchQuery.toLowerCase();
      return (
        it.id.toLowerCase().includes(q) ||
        it.description.toLowerCase().includes(q) ||
        it.device_kind.toLowerCase().includes(q)
      );
    }
    return true;
  });

  grid.innerHTML = filtered
    .map((it) => {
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
            <h3 class="topo-title">${it.id}</h3>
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
    })
    .join("");
}

function renderTable() {
  const tbody = document.querySelector("#catalog-table tbody");
  const items = catalogData.items.filter((it) => it.stackup === activeStackup);
  tbody.innerHTML = items
    .map(
      (it) => `
      <tr>
        <td class="mono" style="font-weight:700;">${it.id}</td>
        <td><span class="pill">${it.category}</span></td>
        <td>${it.device_kind}</td>
        <td class="mono">${it.cell_size_um[0]}&times;${it.cell_size_um[1]}</td>
        <td class="mono">${it.num_external_ports}</td>
        <td class="mono">${it.num_abut_ports}</td>
        <td>${it.drc_passed ? '<span class="pill pill-lime">PASS</span>' : '<span class="pill pill-coral">FAIL</span>'}</td>
        <td>${it.lvs_passed ? '<span class="pill pill-lime">PASS</span>' : '<span class="pill pill-coral">FAIL</span>'}</td>
        <td><a class="btn-neo btn-cyan" style="padding:3px 9px; font-size:0.75rem;" href="${it.gds_url}" download>Download</a></td>
      </tr>
    `
    )
    .join("");
}

function renderStackups() {
  const wrap = document.getElementById("stackups-container");
  wrap.innerHTML = catalogData.stackups
    .map(
      (st) => `
      <div style="margin-bottom:22px;">
        <h3 class="mono" style="margin:0 0 8px;">${st.name} (default w=${st.default_width_um}&micro;m, s=${st.default_space_um}&micro;m, cell=${st.cell_size_um[0]}&times;${st.cell_size_um[1]}&micro;m)</h3>
        <div class="table-wrap">
          <table>
            <thead>
              <tr><th>Layer</th><th>GDS</th><th>Thickness (&micro;m)</th><th>z_bottom (&micro;m)</th><th>Min W (&micro;m)</th><th>Min S (&micro;m)</th><th>R_sheet (&Omega;/sq)</th></tr>
            </thead>
            <tbody>
              ${st.layers
                .map(
                  (l) => `<tr><td class="mono">${l.name}</td><td class="mono">${l.gds}</td><td>${l.thickness_um}</td><td>${l.z_bottom_um}</td><td>${l.min_width_um}</td><td>${l.min_space_um}</td><td>${l.sheet_ohm_per_sq}</td></tr>`
                )
                .join("")}
            </tbody>
          </table>
        </div>
      </div>
    `
    )
    .join("");
}

async function init() {
  const res = await fetch("data/catalog.json");
  catalogData = await res.json();
  renderGallery();
  renderTable();
  renderStackups();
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
    document.querySelectorAll(".stackup-btn").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    activeStackup = btn.dataset.stackup;
    renderGallery();
    renderTable();
  });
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

init();
