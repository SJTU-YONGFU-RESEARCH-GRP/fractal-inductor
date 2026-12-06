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
  const scale = Math.max(w, h) / 100;
  const pad = 6 * scale;
  const vb = `${-pad} ${-pad} ${w + 2 * pad} ${h + 2 * pad}`;
  const swBorder = (0.8 * scale).toFixed(2);
  const swTrace = (0.6 * scale).toFixed(2);
  const swVia = (0.45 * scale).toFixed(2);
  const dashGrid = `${(3 * scale).toFixed(1)},${(2 * scale).toFixed(1)}`;

  let inner = "";
  // Flip Y axis so +y points up like standard GDS/layout coordinates
  inner += `<g transform="translate(0, ${h}) scale(1, -1)">`;

  // Cell boundary & tile gridlines
  inner += `<rect x="0" y="0" width="${w}" height="${h}" fill="#fffaf0" stroke="#151b20" stroke-width="${swBorder}"/>`;
  if (cols > 1) {
    const cw = w / cols;
    for (let c = 1; c < cols; c++) {
      inner += `<line x1="${c * cw}" y1="0" x2="${c * cw}" y2="${h}" stroke="#151b20" stroke-width="${swTrace}" stroke-dasharray="${dashGrid}" opacity="0.5"/>`;
    }
  }
  if (rows > 1) {
    const ch = h / rows;
    for (let r = 1; r < rows; r++) {
      inner += `<line x1="0" y1="${r * ch}" x2="${w}" y2="${r * ch}" stroke="#151b20" stroke-width="${swTrace}" stroke-dasharray="${dashGrid}" opacity="0.5"/>`;
    }
  }

  if (layerVis.sec) {
    for (const pts of item.layers.secondary) {
      inner += `<polygon points="${polyPointsAttr(pts)}" fill="#22bfd7" fill-opacity="0.55" stroke="#151b20" stroke-width="${swTrace}"/>`;
    }
  }
  if (layerVis.pri) {
    for (const pts of item.layers.primary) {
      inner += `<polygon points="${polyPointsAttr(pts)}" fill="#f38469" fill-opacity="0.65" stroke="#151b20" stroke-width="${swTrace}"/>`;
    }
  }
  if (layerVis.via) {
    for (const pts of item.layers.via) {
      inner += `<polygon points="${polyPointsAttr(pts)}" fill="#ffc83e" fill-opacity="0.95" stroke="#151b20" stroke-width="${swVia}"/>`;
    }
  }

  if (layerVis.ports) {
    for (const p of item.ports) {
      const color = p.role === "abut" ? "#8275e8" : "#b7df69";
      inner += `<circle cx="${p.xy[0]}" cy="${p.xy[1]}" r="${(2.8 * scale).toFixed(2)}" fill="${color}" stroke="#151b20" stroke-width="${(0.7 * scale).toFixed(2)}"/>`;
    }
  }
  inner += `</g>`;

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
        <div style="display:flex; gap:5px; align-items:center;">
          <a class="btn-neo btn-yellow" style="padding:4px 10px; font-size:0.76rem;" href="${it.gds_url}" download onclick="event.stopPropagation()">GDS</a>
          ${it.gerber_url ? `<a class="btn-neo btn-cyan" style="padding:4px 10px; font-size:0.76rem;" href="${it.gerber_url}" download onclick="event.stopPropagation()">Gerber</a>` : ""}
        </div>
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
    const xTickVal = minX + frac * (maxX - minX);
    const xTickLbl = (maxX - minX) < 10 ? xTickVal.toFixed(2).replace(/\.?0+$/, "") : xTickVal.toFixed(0);
    svg += `<text x="${gx}" y="${mt + ph + 13}" text-anchor="middle" font-size="9" font-family="JetBrains Mono, monospace" fill="#151b20">${xTickLbl}</text>`;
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

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function svgResistorH(x, y, w = 44) {
  const step = w / 6;
  const pts = [
    [x, y],
    [x + step * 0.5, y - 6],
    [x + step * 1.5, y + 6],
    [x + step * 2.5, y - 6],
    [x + step * 3.5, y + 6],
    [x + step * 4.5, y - 6],
    [x + step * 5.5, y + 6],
    [x + w, y],
  ].map(([px, py]) => `${px.toFixed(1)},${py.toFixed(1)}`).join(" ");
  return `<polyline points="${pts}" fill="none" stroke="#151b20" stroke-width="2" stroke-linejoin="round"/>`;
}

function svgResistorV(x, y, h = 26) {
  const step = h / 6;
  const pts = [
    [x, y],
    [x - 5, y + step * 0.5],
    [x + 5, y + step * 1.5],
    [x - 5, y + step * 2.5],
    [x + 5, y + step * 3.5],
    [x - 5, y + step * 4.5],
    [x + 5, y + step * 5.5],
    [x, y + h],
  ].map(([px, py]) => `${px.toFixed(1)},${py.toFixed(1)}`).join(" ");
  return `<polyline points="${pts}" fill="none" stroke="#151b20" stroke-width="1.9" stroke-linejoin="round"/>`;
}

function svgInductorH(x, y, w = 52) {
  const n = 4;
  const r = w / (2 * n);
  let d = `M ${x} ${y}`;
  for (let i = 0; i < n; i++) {
    const nx = x + (i + 1) * 2 * r;
    d += ` A ${r.toFixed(1)} ${r.toFixed(1)} 0 0 1 ${nx.toFixed(1)} ${y}`;
  }
  return `<path d="${d}" fill="none" stroke="#f38469" stroke-width="2.6" stroke-linecap="round"/>`;
}

function svgInductorV(x, y, h = 56, color = "#f38469", flip = false) {
  const n = 4;
  const r = h / (2 * n);
  const sweep = flip ? 0 : 1;
  let d = `M ${x} ${y}`;
  for (let i = 0; i < n; i++) {
    const ny = y + (i + 1) * 2 * r;
    d += ` A ${r.toFixed(1)} ${r.toFixed(1)} 0 0 ${sweep} ${x} ${ny.toFixed(1)}`;
  }
  return `<path d="${d}" fill="none" stroke="${color}" stroke-width="2.6" stroke-linecap="round"/>`;
}

function svgCapH(x, y, gap = 8, plate = 18) {
  const x1 = x - gap / 2, x2 = x + gap / 2;
  return `
    <line x1="${x1}" y1="${y - plate / 2}" x2="${x1}" y2="${y + plate / 2}" stroke="#22bfd7" stroke-width="2.6"/>
    <line x1="${x2}" y1="${y - plate / 2}" x2="${x2}" y2="${y + plate / 2}" stroke="#22bfd7" stroke-width="2.6"/>
  `;
}

function svgCapV(x, y, gap = 7, plate = 20) {
  const y1 = y - gap / 2, y2 = y + gap / 2;
  return `
    <line x1="${x - plate / 2}" y1="${y1}" x2="${x + plate / 2}" y2="${y1}" stroke="#22bfd7" stroke-width="2.4"/>
    <line x1="${x - plate / 2}" y1="${y2}" x2="${x + plate / 2}" y2="${y2}" stroke="#22bfd7" stroke-width="2.4"/>
  `;
}

function svgGround(x, y) {
  return `
    <line x1="${x - 10}" y1="${y}" x2="${x + 10}" y2="${y}" stroke="#151b20" stroke-width="2"/>
    <line x1="${x - 6}" y1="${y + 4}" x2="${x + 6}" y2="${y + 4}" stroke="#151b20" stroke-width="1.8"/>
    <line x1="${x - 2.5}" y1="${y + 8}" x2="${x + 2.5}" y2="${y + 8}" stroke="#151b20" stroke-width="1.6"/>
  `;
}

function svgShuntBranch(x, yTop, cValFf, rSubOhm, tag) {
  const hasR = rSubOhm > 0.01;
  let g = `<circle cx="${x}" cy="${yTop}" r="2.8" fill="#151b20"/>`;
  g += `<line x1="${x}" y1="${yTop}" x2="${x}" y2="${yTop + 26}" stroke="#151b20" stroke-width="1.8"/>`;
  g += svgCapV(x, yTop + 29.5);
  g += `<text x="${x + 14}" y="${yTop + 32}" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">C<tspan baseline-shift="sub" font-size="7">${tag}</tspan>=${cValFf}fF</text>`;
  if (hasR) {
    g += `<line x1="${x}" y1="${yTop + 33}" x2="${x}" y2="${yTop + 48}" stroke="#151b20" stroke-width="1.8"/>`;
    g += svgResistorV(x, yTop + 48, 24);
    g += `<text x="${x + 14}" y="${yTop + 63}" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">R<tspan baseline-shift="sub" font-size="7">sub</tspan>=${rSubOhm}&Omega;</text>`;
    g += `<line x1="${x}" y1="${yTop + 72}" x2="${x}" y2="${yTop + 86}" stroke="#151b20" stroke-width="1.8"/>`;
    g += svgGround(x, yTop + 86);
  } else {
    g += `<line x1="${x}" y1="${yTop + 33}" x2="${x}" y2="${yTop + 58}" stroke="#151b20" stroke-width="1.8"/>`;
    g += svgGround(x, yTop + 58);
  }
  return g;
}

function renderEquivalentSchematicSVG(it) {
  const kind = it.schematic_kind || "1-port";
  const pi = it.pi_model;
  const xf = it.transformer_model;
  const portNames = it.ports.filter((p) => p.role === "signal" || p.role === "tap").map((p) => p.name);
  const p1 = portNames[0] || (it.ports[0] ? it.ports[0].name : "P1");
  const p2 = portNames[1] || (it.ports[1] ? it.ports[1].name : "P2");

  const w = 560;
  let h = 215;
  let s = "";

  if (kind === "2-port" && xf) {
    h = 250;
    const p1p = portNames[0] || "P1_P";
    const p1n = portNames[1] || "P1_N";
    const p2p = portNames[2] || "P2_P";
    const p2n = portNames[3] || "P2_N";
    // Left terminals
    s += `<circle cx="38" cy="52" r="4.5" fill="#b7df69" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="12" y="55" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">${p1p}</text>`;
    s += `<circle cx="38" cy="192" r="4.5" fill="#b7df69" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="12" y="195" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">${p1n}</text>`;
    // Right terminals
    s += `<circle cx="522" cy="52" r="4.5" fill="#b7df69" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="530" y="55" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">${p2p}</text>`;
    s += `<circle cx="522" cy="192" r="4.5" fill="#b7df69" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="530" y="195" font-size="10.5" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">${p2n}</text>`;

    // Primary winding (x=196): top wire -> R1 -> L1 -> bottom wire
    s += `<line x1="42.5" y1="52" x2="196" y2="52" stroke="#151b20" stroke-width="2"/>`;
    s += `<line x1="42.5" y1="192" x2="196" y2="192" stroke="#151b20" stroke-width="2"/>`;
    s += `<line x1="196" y1="52" x2="196" y2="66" stroke="#151b20" stroke-width="1.8"/>`;
    s += svgResistorV(196, 66, 26);
    s += `<line x1="196" y1="92" x2="196" y2="106" stroke="#151b20" stroke-width="1.8"/>`;
    s += svgInductorV(196, 106, 64, "#f38469", false);
    s += `<line x1="196" y1="170" x2="196" y2="192" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="148" y="83" text-anchor="end" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">R1=${xf.r1_dc_ohm}&Omega;</text>`;
    s += `<text x="148" y="142" text-anchor="end" font-size="10" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">L1=${xf.l1_nh}nH</text>`;

    // Cp1 parallel to primary (x=110)
    s += `<circle cx="110" cy="52" r="2.6" fill="#151b20"/><circle cx="110" cy="192" r="2.6" fill="#151b20"/>`;
    s += `<line x1="110" y1="52" x2="110" y2="118" stroke="#151b20" stroke-width="1.6"/>`;
    s += svgCapV(110, 122);
    s += `<line x1="110" y1="126" x2="110" y2="192" stroke="#151b20" stroke-width="1.6"/>`;
    s += `<text x="102" y="125" text-anchor="end" font-size="9" font-family="JetBrains Mono, monospace" font-weight="700" fill="#0d9488">C<tspan baseline-shift="sub" font-size="7">p1</tspan>=${xf.c_p1_ff}fF</text>`;

    // Secondary winding (x=364): top wire -> R2 -> L2 -> bottom wire
    s += `<line x1="364" y1="52" x2="517.5" y2="52" stroke="#151b20" stroke-width="2"/>`;
    s += `<line x1="364" y1="192" x2="517.5" y2="192" stroke="#151b20" stroke-width="2"/>`;
    s += `<line x1="364" y1="52" x2="364" y2="66" stroke="#151b20" stroke-width="1.8"/>`;
    s += svgResistorV(364, 66, 26);
    s += `<line x1="364" y1="92" x2="364" y2="106" stroke="#151b20" stroke-width="1.8"/>`;
    s += svgInductorV(364, 106, 64, "#22bfd7", true);
    s += `<line x1="364" y1="170" x2="364" y2="192" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="380" y="83" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">R2=${xf.r2_dc_ohm}&Omega;</text>`;
    s += `<text x="380" y="142" font-size="10" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">L2=${xf.l2_nh}nH</text>`;

    // Cp2 parallel to secondary (x=454)
    s += `<circle cx="454" cy="52" r="2.6" fill="#151b20"/><circle cx="454" cy="192" r="2.6" fill="#151b20"/>`;
    s += `<line x1="454" y1="52" x2="454" y2="118" stroke="#151b20" stroke-width="1.6"/>`;
    s += svgCapV(454, 122);
    s += `<line x1="454" y1="126" x2="454" y2="192" stroke="#151b20" stroke-width="1.6"/>`;
    s += `<text x="464" y="125" font-size="9" font-family="JetBrains Mono, monospace" font-weight="700" fill="#0d9488">C<tspan baseline-shift="sub" font-size="7">p2</tspan>=${xf.c_p2_ff}fF</text>`;

    // Magnetic core bars & k/M badge
    s += `<line x1="274" y1="96" x2="274" y2="174" stroke="#151b20" stroke-width="2.2"/>`;
    s += `<line x1="286" y1="96" x2="286" y2="174" stroke="#151b20" stroke-width="2.2"/>`;
    s += `<circle cx="212" cy="112" r="3" fill="#151b20"/><circle cx="348" cy="112" r="3" fill="#151b20"/>`;
    s += `<rect x="228" y="122" width="104" height="38" rx="6" fill="#fff0b9" stroke="#151b20" stroke-width="1.6"/>`;
    s += `<text x="280" y="138" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">k=${xf.k_coupling} | n=${xf.turns_ratio}</text>`;
    s += `<text x="280" y="152" text-anchor="middle" font-size="9" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">M=${xf.m_nh}nH</text>`;

    // Inter-winding Ciw top and bottom bridges
    s += `<circle cx="196" cy="52" r="2.8" fill="#151b20"/><circle cx="364" cy="52" r="2.8" fill="#151b20"/>`;
    s += `<line x1="196" y1="52" x2="196" y2="26" stroke="#151b20" stroke-width="1.6"/>`;
    s += `<line x1="196" y1="26" x2="276" y2="26" stroke="#151b20" stroke-width="1.6"/>`;
    s += svgCapH(280, 26);
    s += `<line x1="284" y1="26" x2="364" y2="26" stroke="#151b20" stroke-width="1.6"/>`;
    s += `<line x1="364" y1="26" x2="364" y2="52" stroke="#151b20" stroke-width="1.6"/>`;
    s += `<text x="280" y="13" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#0d9488">C<tspan baseline-shift="sub" font-size="7">iw</tspan>=${xf.c_iw_ff}fF (per leg)</text>`;

    // Oxide shunt summary caption at bottom
    s += `<text x="280" y="232" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">Shunt to GND per pin: C<tspan baseline-shift="sub" font-size="7">ox1</tspan>=${xf.c_ox1_ff}fF, C<tspan baseline-shift="sub" font-size="7">ox2</tspan>=${xf.c_ox2_ff}fF${xf.r_sub1_ohm > 0 ? `, Rsub=${xf.r_sub1_ohm}\u03A9` : ""}</text>`;
  } else if (kind === "tapped") {
    h = 225;
    const tapPort = it.ports.find((p) => p.role === "tap");
    const ct = tapPort ? tapPort.name : "CT";
    // P1 -- (R/2 + L/2) -- CT -- (R/2 + L/2) -- P2
    s += `<circle cx="48" cy="84" r="4.5" fill="#b7df69" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="16" y="88" font-size="11" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">${p1}</text>`;
    s += `<circle cx="512" cy="84" r="4.5" fill="#b7df69" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="522" y="88" font-size="11" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">${p2}</text>`;

    // Top Cp bypass
    s += `<line x1="110" y1="84" x2="110" y2="34" stroke="#151b20" stroke-width="1.6"/>`;
    s += `<line x1="110" y1="34" x2="276" y2="34" stroke="#151b20" stroke-width="1.6"/>`;
    s += svgCapH(280, 34);
    s += `<line x1="284" y1="34" x2="450" y2="34" stroke="#151b20" stroke-width="1.6"/>`;
    s += `<line x1="450" y1="34" x2="450" y2="84" stroke="#151b20" stroke-width="1.6"/>`;
    s += `<text x="280" y="20" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#0d9488">C<tspan baseline-shift="sub" font-size="7">p</tspan>=${pi.c_p_ff}fF</text>`;

    // Main series branches
    s += `<line x1="52.5" y1="84" x2="132" y2="84" stroke="#151b20" stroke-width="2"/>`;
    s += svgResistorH(132, 84, 40);
    s += `<line x1="172" y1="84" x2="188" y2="84" stroke="#151b20" stroke-width="2"/>`;
    s += svgInductorH(188, 84, 52);
    s += `<line x1="240" y1="84" x2="320" y2="84" stroke="#151b20" stroke-width="2"/>`;
    s += svgInductorH(320, 84, 52);
    s += `<line x1="372" y1="84" x2="388" y2="84" stroke="#151b20" stroke-width="2"/>`;
    s += svgResistorH(388, 84, 40);
    s += `<line x1="428" y1="84" x2="507.5" y2="84" stroke="#151b20" stroke-width="2"/>`;

    // Center tap drop
    s += `<circle cx="280" cy="84" r="3.2" fill="#151b20"/>`;
    s += `<line x1="280" y1="84" x2="280" y2="146" stroke="#151b20" stroke-width="2"/>`;
    s += `<circle cx="280" cy="146" r="4.5" fill="#ffc83e" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="280" y="166" text-anchor="middle" font-size="11" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">${ct}</text>`;

    s += `<text x="152" y="108" text-anchor="middle" font-size="9" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">R/2=${(pi.r_dc_ohm / 2).toFixed(3)}&Omega;</text>`;
    s += `<text x="408" y="108" text-anchor="middle" font-size="9" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">R/2=${(pi.r_dc_ohm / 2).toFixed(3)}&Omega;</text>`;
    s += `<text x="214" y="68" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">L1/2</text>`;
    s += `<text x="346" y="68" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">L2/2</text>`;
    s += `<text x="280" y="192" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">Total L<tspan baseline-shift="sub" font-size="7">s</tspan>=${pi.l_s_nh}nH (symmetric k=0.35)</text>`;

    s += svgShuntBranch(110, 84, pi.c_ox_ff, pi.r_sub_ohm, "ox");
    s += svgShuntBranch(450, 84, pi.c_ox_ff, pi.r_sub_ohm, "ox");
  } else {
    // 1-port (or motif/n-port pi-equivalent schematic)
    h = 215;
    s += `<circle cx="48" cy="88" r="4.5" fill="#b7df69" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="16" y="92" font-size="11" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">${p1}</text>`;
    s += `<circle cx="512" cy="88" r="4.5" fill="#b7df69" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="522" y="92" font-size="11" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">${p2}</text>`;

    // Parallel Cp branch above
    s += `<line x1="120" y1="88" x2="120" y2="36" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<line x1="120" y1="36" x2="276" y2="36" stroke="#151b20" stroke-width="1.8"/>`;
    s += svgCapH(280, 36);
    s += `<line x1="284" y1="36" x2="440" y2="36" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<line x1="440" y1="36" x2="440" y2="88" stroke="#151b20" stroke-width="1.8"/>`;
    s += `<text x="280" y="21" text-anchor="middle" font-size="10" font-family="JetBrains Mono, monospace" font-weight="700" fill="#0d9488">C<tspan baseline-shift="sub" font-size="7">p</tspan>=${pi.c_p_ff} fF</text>`;

    // Series R_s(f) + L_s branch (with 2-RL skin-effect annotation)
    s += `<line x1="52.5" y1="88" x2="165" y2="88" stroke="#151b20" stroke-width="2.2"/>`;
    s += svgResistorH(165, 88, 52);
    s += `<line x1="217" y1="88" x2="275" y2="88" stroke="#151b20" stroke-width="2.2"/>`;
    s += svgInductorH(275, 88, 68);
    s += `<line x1="343" y1="88" x2="507.5" y2="88" stroke="#151b20" stroke-width="2.2"/>`;

    const rLabel = pi.r_skin1_ohm > 0
      ? `R<tspan baseline-shift="sub" font-size="7">dc</tspan>=${pi.r_dc_ohm}&Omega; + (R<tspan baseline-shift="sub" font-size="7">sk</tspan>||L<tspan baseline-shift="sub" font-size="7">sk</tspan>)`
      : `R=${pi.r_dc_ohm}+${pi.r_skin_ohm_per_sqrt_ghz}&radic;f &Omega;`;
    const lLabel = pi.l_s2_nh > 0
      ? `L<tspan baseline-shift="sub" font-size="7">1,2</tspan>=${pi.l_s_nh}+${pi.l_s2_nh}nH (k=${pi.k_sec})`
      : `L<tspan baseline-shift="sub" font-size="7">s</tspan>=${pi.l_s_nh} nH`;
    s += `<text x="191" y="114" text-anchor="middle" font-size="9" font-family="JetBrains Mono, monospace" font-weight="700" fill="#151b20">${rLabel}</text>`;
    s += `<text x="320" y="114" text-anchor="middle" font-size="9.5" font-family="JetBrains Mono, monospace" font-weight="800" fill="#151b20">${lLabel}</text>`;

    // Left & right oxide/substrate shunt branches
    s += svgShuntBranch(120, 88, pi.c_ox_ff, pi.r_sub_ohm, "ox");
    s += svgShuntBranch(440, 88, pi.c_ox_ff, pi.r_sub_ohm, "ox");
  }

  return `<svg viewBox="0 0 ${w} ${h}" style="width:100%; height:auto;" xmlns="http://www.w3.org/2000/svg">${s}</svg>`;
}

function showHoverPreview(itemId, ev) {
  const box = document.getElementById("hover-preview");
  if (!box) return;
  const it = catalogData.items.find((x) => x.id === itemId && x.stackup === activeStackup);
  if (!it) {
    box.style.display = "none";
    return;
  }
  const name = it.display_name || it.id;
  const gridStr = it.grid ? `${it.grid[0]}&times;${it.grid[1]}` : "1&times;1";
  const drc = it.drc_passed ? "DRC OK" : "DRC FAIL";
  const lvs = it.lvs_passed ? "LVS OK" : "LVS FAIL";
  box.innerHTML = `
    <div class="hover-preview-svg">${renderSVG(it)}</div>
    <div class="hover-preview-meta">
      <div class="hover-preview-title">${name}</div>
      <div class="hover-preview-specs">
        <span>Size: ${it.cell_size_um[0]}&times;${it.cell_size_um[1]} &micro;m</span>
        <span>Grid: ${gridStr}</span>
        <span>L<sub>est</sub>: ${it.metrics.est_l_nh} nH</span>
        <span>R<sub>DC</sub>: ${it.metrics.r_dc_ohm} &Omega;</span>
        <span>Len: ${it.metrics.wire_length_um} &micro;m</span>
        <span>Fill: ${it.metrics.fill_pct}%</span>
        <span>${drc} / ${lvs}</span>
        <span>Vias: ${it.metrics.via_count}</span>
      </div>
    </div>
  `;
  box.style.display = "block";
  moveHoverPreview(ev);
}

function moveHoverPreview(ev) {
  const box = document.getElementById("hover-preview");
  if (!box || box.style.display === "none") return;
  const pad = 16;
  const w = box.offsetWidth || 270;
  const h = box.offsetHeight || 340;
  let x = ev.clientX + pad;
  let y = ev.clientY + pad;
  if (x + w > window.innerWidth - 8) x = ev.clientX - w - pad;
  if (y + h > window.innerHeight - 8) y = window.innerHeight - h - 8;
  if (x < 8) x = 8;
  if (y < 8) y = 8;
  box.style.left = `${x}px`;
  box.style.top = `${y}px`;
}

function hideHoverPreview() {
  const box = document.getElementById("hover-preview");
  if (box) box.style.display = "none";
}

function bindHoverPreview(el, itemId) {
  el.addEventListener("mouseenter", (ev) => showHoverPreview(itemId, ev));
  el.addEventListener("mousemove", moveHoverPreview);
  el.addEventListener("mouseleave", hideHoverPreview);
}

function openDetailModal(itemId) {
  hideHoverPreview();
  const it = catalogData.items.find((x) => x.id === itemId && x.stackup === activeStackup);
  if (!it) return;

  document.getElementById("modal-title").textContent = it.display_name || it.id;
  document.getElementById("modal-gds-btn").href = it.gds_url;
  const spiceBtn = document.getElementById("modal-spice-btn");
  if (it.spice_url) {
    spiceBtn.href = it.spice_url;
    spiceBtn.style.display = "inline-flex";
  } else {
    spiceBtn.style.display = "none";
  }
  const gerberBtn = document.getElementById("modal-gerber-btn");
  if (it.gerber_url) {
    gerberBtn.href = it.gerber_url;
    gerberBtn.style.display = "inline-flex";
  } else {
    gerberBtn.style.display = "none";
  }
  document.getElementById("modal-badges").innerHTML = `
    <span class="pill pill-cyan">${it.device_kind}</span>
    <span class="pill ${it.drc_passed ? "pill-lime" : "pill-coral"}">${it.drc_passed ? "DRC PASS" : "DRC FAIL"}</span>
    <span class="pill ${it.lvs_passed ? "pill-lime" : "pill-coral"}">${it.lvs_passed ? "LVS PASS" : "LVS FAIL"}</span>
    <span class="pill pill-yellow">${it.em_source}</span>
  `;

  const pi = it.pi_model;
  const xf = it.transformer_model;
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
          ...(sp.s21_fit_db ? [{ color: "#8275e8", values: sp.s21_fit_db, label: "Fit S21", dashed: true }] : []),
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

  const paramCardsHtml = xf
    ? `
      <div class="eq-box">
        Z<sub>1</sub>(f) = R<sub>1</sub>(f)+j&omega;L<sub>1</sub> &nbsp;|&nbsp;
        Z<sub>2</sub>(f) = R<sub>2</sub>(f)+j&omega;L<sub>2</sub> &nbsp;|&nbsp;
        M = k&radic;(L<sub>1</sub>L<sub>2</sub>) = ${xf.m_nh} nH &nbsp;|&nbsp;
        n = &radic;(L<sub>2</sub>/L<sub>1</sub>) = ${xf.turns_ratio}
      </div>
      <div class="kv-grid">
        <div class="kv-box"><div class="kv-label">L<sub>1</sub> / L<sub>2</sub></div><div class="kv-val">${xf.l1_nh} / ${xf.l2_nh} nH</div></div>
        <div class="kv-box"><div class="kv-label">Coupling k / M</div><div class="kv-val">${xf.k_coupling} / ${xf.m_nh} nH</div></div>
        <div class="kv-box"><div class="kv-label">R<sub>DC1</sub> / R<sub>DC2</sub></div><div class="kv-val">${xf.r1_dc_ohm} / ${xf.r2_dc_ohm} &Omega;</div></div>
        <div class="kv-box"><div class="kv-label">C<sub>p1</sub> / C<sub>p2</sub></div><div class="kv-val">${xf.c_p1_ff} / ${xf.c_p2_ff} fF</div></div>
        <div class="kv-box"><div class="kv-label">C<sub>ox1</sub> / C<sub>iw</sub></div><div class="kv-val">${xf.c_ox1_ff} / ${xf.c_iw_ff} fF</div></div>
        <div class="kv-box"><div class="kv-label">Q<sub>peak</sub> / f<sub>SRF</sub></div><div class="kv-val">${it.metrics.q_peak} / ${it.metrics.f_srf_ghz} GHz</div></div>
      </div>
    `
    : `
      <div class="eq-box">
        Z<sub>series</sub>(f) = R<sub>DC</sub> + j&omega;L<sub>s</sub> + (R<sub>sk1</sub> || j&omega;L<sub>sk1</sub>) + (R<sub>sk2</sub> || j&omega;L<sub>sk2</sub>) &nbsp;|&nbsp;
        ${pi.l_s2_nh > 0 ? `2-Section &pi;-Ladder (C<sub>mid</sub>=${pi.c_mid_ff} fF, k<sub>sec</sub>=${pi.k_sec})` : `f<sub>SRF</sub> &approx; 1 / (2&pi;&radic;(L<sub>eff</sub>(C<sub>p</sub> + 0.5C<sub>ox</sub>)))`}
      </div>
      <div class="kv-grid">
        <div class="kv-box"><div class="kv-label">${pi.l_s2_nh > 0 ? "L<sub>a</sub> / L<sub>b</sub>" : "L<sub>s</sub>"}</div><div class="kv-val">${pi.l_s2_nh > 0 ? `${pi.l_s_nh} / ${pi.l_s2_nh}` : pi.l_s_nh} nH</div></div>
        <div class="kv-box"><div class="kv-label">R<sub>DC</sub></div><div class="kv-val">${pi.r_dc_ohm} &Omega;</div></div>
        <div class="kv-box"><div class="kv-label">R<sub>sk1</sub> / L<sub>sk1</sub></div><div class="kv-val">${pi.r_skin1_ohm || pi.r_skin_ohm_per_sqrt_ghz} &Omega; / ${pi.l_skin1_nh || 0} nH</div></div>
        <div class="kv-box"><div class="kv-label">C<sub>p</sub> / C<sub>ox</sub></div><div class="kv-val">${pi.c_p_ff} / ${pi.c_ox_ff} fF</div></div>
        <div class="kv-box"><div class="kv-label">Q<sub>peak</sub></div><div class="kv-val">${it.metrics.q_peak}</div></div>
        <div class="kv-box"><div class="kv-label">f<sub>SRF</sub></div><div class="kv-val">${it.metrics.f_srf_ghz} GHz</div></div>
        ${pi.k_coupling > 0 ? `<div class="kv-box"><div class="kv-label">Coupling k</div><div class="kv-val">${pi.k_coupling}</div></div>` : ""}
      </div>
    `;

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
        <h3 style="margin:0 0 8px; font-size:1rem;">Equivalent Circuit Schematic (${it.em_source})</h3>
        <div class="schem-frame">${renderEquivalentSchematicSVG(it)}</div>
        ${paramCardsHtml}
      </div>

      <div>
        <h3 style="margin:0 0 8px; font-size:1rem;">S-Parameters (S11 / S21) vs. Frequency</h3>
        ${sCurves}
      </div>

      <div>
        <h3 style="margin:0 0 8px; font-size:1rem;">Quality Factor Q(f) vs. Frequency</h3>
        ${qCurves}
      </div>

      ${it.spice_subckt
      ? `<div>
              <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:8px;">
                <h3 style="margin:0; font-size:1rem;">SPICE Subcircuit (.subckt)</h3>
                <button id="copy-spice-btn" class="btn-neo btn-yellow" style="padding:4px 10px; font-size:0.76rem;">Copy Netlist</button>
              </div>
              <pre class="spice-box">${escapeHtml(it.spice_subckt)}</pre>
            </div>`
      : ""
    }
    </div>
  `;

  const copyBtn = document.getElementById("copy-spice-btn");
  if (copyBtn && it.spice_subckt) {
    copyBtn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(it.spice_subckt);
        copyBtn.textContent = "Copied!";
        setTimeout(() => { copyBtn.textContent = "Copy Netlist"; }, 1500);
      } catch {
        copyBtn.textContent = "Copy failed";
      }
    });
  }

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
        <td><div style="display:flex; gap:5px; flex-wrap:wrap;"><a class="btn-neo btn-cyan" style="padding:3px 9px; font-size:0.75rem;" href="${it.gds_url}" download onclick="event.stopPropagation()">GDS</a>${it.gerber_url ? `<a class="btn-neo btn-yellow" style="padding:3px 9px; font-size:0.75rem;" href="${it.gerber_url}" download onclick="event.stopPropagation()">Gerber</a>` : ""}</div></td>
      </tr>
    `
    )
    .join("");
  tbody.querySelectorAll("tr").forEach((tr) => {
    bindHoverPreview(tr, tr.dataset.itemId);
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
let paretoMode = "focus"; // "focus" | "log" | "full"

function formatAxisNum(v) {
  if (v === 0) return "0";
  if (v < 0.01) return v.toFixed(4);
  if (v < 0.1) return v.toFixed(3);
  if (v < 10) return v.toFixed(2);
  return v.toFixed(1);
}

function renderParetoAndScaling() {
  const items = catalogData.items.filter((it) => it.stackup === activeStackup && it.is_complete_device);
  const paretoIds = computeParetoIds(items);

  // 1. Pareto Scatter SVG (Top-Down wide format with Focus Core / Log R_DC / Full Range & zoom)
  const w = 880, h = 354, ml = 68, mr = 32, mt = 34, mb = 46;
  const pw = w - ml - mr, ph = h - mt - mb;
  const rawMaxR = Math.max(0.2, ...items.map((it) => it.metrics.r_dc_ohm)) * 1.15;
  const baseMaxL = Math.max(0.2, ...items.map((it) => it.metrics.est_l_nh)) * 1.15;

  // Compute robust core R_DC bound (includes all Pareto frontier points + Tukey fence)
  const sortedR = items.map((it) => it.metrics.r_dc_ohm).sort((a, b) => a - b);
  const q1 = sortedR[Math.floor(sortedR.length * 0.25)] || 0;
  const q3 = sortedR[Math.floor(sortedR.length * 0.75)] || rawMaxR;
  const tukeyMaxR = q3 + 3 * Math.max(0, q3 - q1);
  const frontierMaxR = Math.max(
    0.05,
    ...items.filter((it) => paretoIds.has(it.id)).map((it) => it.metrics.r_dc_ohm)
  );
  const coreMaxR = Math.min(rawMaxR, Math.max(frontierMaxR, tukeyMaxR) * 1.15);

  const isLog = paretoMode === "log";
  const baseMaxR = paretoMode === "focus" ? coreMaxR : rawMaxR;
  const maxL = baseMaxL / paretoZoom;
  const minRLog = Math.max(1e-4, (sortedR[0] || 1e-3) * 0.65);
  const logMin = Math.log10(minRLog);
  const logMaxFull = Math.log10(Math.max(minRLog * 10, rawMaxR * 1.15));
  const logMax = logMin + Math.max(0.5, (logMaxFull - logMin) / paretoZoom);
  const maxR = isLog ? Math.pow(10, logMax) : baseMaxR / paretoZoom;

  const sx = isLog
    ? (r) => ml + ((Math.log10(Math.max(minRLog, r)) - logMin) / (logMax - logMin)) * pw
    : (r) => ml + (r / maxR) * pw;
  const sy = (l) => mt + ph - (l / maxL) * ph;

  let svgPareto = `<svg viewBox="0 0 ${w} ${h}" style="width:100%; height:auto;">`;
  svgPareto += `<defs><clipPath id="plot-clip"><rect x="${ml}" y="${mt}" width="${pw}" height="${ph}"/></clipPath></defs>`;

  // Top legend bar in header margin (zero overlap with data)
  svgPareto += `<circle cx="${ml + 6}" cy="15" r="5.5" fill="#ffc83e" stroke="#151b20" stroke-width="1.5"/>`;
  svgPareto += `<text x="${ml + 17}" y="19" font-size="11" font-weight="700" fill="#151b20">Pareto Frontier</text>`;
  svgPareto += `<circle cx="${ml + 126}" cy="15" r="5" fill="#22bfd7" stroke="#151b20" stroke-width="1.5"/>`;
  svgPareto += `<text x="${ml + 137}" y="19" font-size="11" font-weight="700" fill="#151b20">Dominated</text>`;
  svgPareto += `<line x1="${ml + 216}" y1="15" x2="${ml + 242}" y2="15" stroke="#151b20" stroke-width="2.2" stroke-dasharray="5,3"/>`;
  svgPareto += `<text x="${ml + 248}" y="19" font-size="11" font-weight="700" fill="#151b20">Frontier Envelope</text>`;

  svgPareto += `<rect x="${ml}" y="${mt}" width="${pw}" height="${ph}" fill="#fffaf0" stroke="#151b20" stroke-width="1.8"/>`;

  // Gridlines & ticks (5 steps)
  for (let i = 0; i <= 5; i++) {
    const frac = i / 5;
    const xVal = isLog ? Math.pow(10, logMin + frac * (logMax - logMin)) : frac * maxR;
    const yVal = frac * maxL;
    const gx = ml + frac * pw;
    const gy = mt + ph - frac * ph;
    svgPareto += `<line x1="${gx}" y1="${mt}" x2="${gx}" y2="${mt + ph}" stroke="#eee4c8" stroke-width="1"/>`;
    svgPareto += `<line x1="${ml}" y1="${gy}" x2="${ml + pw}" y2="${gy}" stroke="#eee4c8" stroke-width="1"/>`;
    svgPareto += `<text x="${gx}" y="${mt + ph + 16}" text-anchor="middle" font-size="10" font-family="JetBrains Mono, monospace" fill="#151b20">${formatAxisNum(xVal)}</text>`;
    svgPareto += `<text x="${ml - 8}" y="${gy + 3.5}" text-anchor="end" font-size="10" font-family="JetBrains Mono, monospace" fill="#151b20">${formatAxisNum(yVal)}</text>`;
  }

  svgPareto += `<g clip-path="url(#plot-clip)">`;
  const frontPts = items
    .filter((it) => paretoIds.has(it.id))
    .sort((a, b) => a.metrics.r_dc_ohm - b.metrics.r_dc_ohm)
    .map((it) => `${sx(it.metrics.r_dc_ohm).toFixed(1)},${sy(it.metrics.est_l_nh).toFixed(1)}`);
  if (frontPts.length >= 2) {
    svgPareto += `<polyline points="${frontPts.join(" ")}" fill="none" stroke="#151b20" stroke-width="2.2" stroke-dasharray="6,4"/>`;
  }

  items.forEach((it) => {
    const cx = sx(it.metrics.r_dc_ohm);
    const cy = sy(it.metrics.est_l_nh);
    const isP = paretoIds.has(it.id);
    const fill = isP ? "#ffc83e" : "#22bfd7";
    const r = isP ? 7.5 : 5.5;
    const label = it.display_name || it.id;
    svgPareto += `<circle class="pareto-pt" data-item-id="${it.id}" cx="${cx}" cy="${cy}" r="${r}" fill="${fill}" stroke="#151b20" stroke-width="1.6"><title>${label}: R_DC = ${it.metrics.r_dc_ohm} Ω, L_est = ${it.metrics.est_l_nh} nH</title></circle>`;
  });
  svgPareto += `</g>`;

  const offScale = items.filter((it) => it.metrics.r_dc_ohm > maxR || it.metrics.est_l_nh > maxL);
  const offScaleR = items.filter((it) => it.metrics.r_dc_ohm > maxR);
  if (offScaleR.length > 0) {
    const badgeText = `${offScaleR.length} outlier${offScaleR.length > 1 ? "s" : ""} > ${formatAxisNum(maxR)} Ω →`;
    svgPareto += `<rect x="${ml + pw - 172}" y="${mt + 8}" width="164" height="22" rx="11" fill="#fff3c4" stroke="#151b20" stroke-width="1.4"/>`;
    svgPareto += `<text x="${ml + pw - 90}" y="${mt + 23}" text-anchor="middle" font-size="10" font-weight="800" font-family="JetBrains Mono, monospace" fill="#151b20">${badgeText}</text>`;
  }

  const xAxisLabel = isLog
    ? "Estimated DC Resistance R_DC (&Omega;, log scale) &rarr;"
    : paretoMode === "focus"
      ? "Estimated DC Resistance R_DC (&Omega;, core focus) &rarr;"
      : "Estimated DC Resistance R_DC (&Omega;) &rarr;";
  svgPareto += `<text x="${ml + pw / 2}" y="${h - 8}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#151b20">${xAxisLabel}</text>`;
  svgPareto += `<text x="18" y="${mt + ph / 2}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#151b20" transform="rotate(-90, 18, ${mt + ph / 2})">Estimated Inductance L_est (nH) &rarr;</text>`;
  svgPareto += `</svg>`;
  const paretoWrap = document.getElementById("pareto-chart-wrap");
  paretoWrap.innerHTML = svgPareto;
  paretoWrap.querySelectorAll(".pareto-pt").forEach((pt) => {
    bindHoverPreview(pt, pt.dataset.itemId);
    pt.addEventListener("click", () => openDetailModal(pt.dataset.itemId));
  });

  // Render interactive off-scale outlier bar when points are outside current view
  const outlierBar = document.getElementById("pareto-outlier-bar");
  if (outlierBar) {
    if (offScale.length > 0) {
      outlierBar.style.display = "flex";
      const chipsHtml = offScale
        .map(
          (it) =>
            `<button type="button" class="outlier-chip" data-item-id="${it.id}">` +
            `<span>${it.display_name || it.id}</span>` +
            `<span class="mono" style="color:var(--ink-light);">(${it.metrics.r_dc_ohm} &Omega;, ${it.metrics.est_l_nh} nH)</span>` +
            `</button>`
        )
        .join("");
      outlierBar.innerHTML =
        `<span style="font-weight:800;">Off-scale outlier${offScale.length > 1 ? "s" : ""}:</span>` +
        chipsHtml +
        `<button type="button" class="filter-btn" id="pareto-show-log" style="margin-left:auto; padding:3px 9px; font-size:0.76rem;">View in Log <i>R</i><sub>DC</sub></button>` +
        `<button type="button" class="filter-btn" id="pareto-show-full" style="padding:3px 9px; font-size:0.76rem;">Full Range</button>`;
      outlierBar.querySelectorAll(".outlier-chip").forEach((chip) => {
        bindHoverPreview(chip, chip.dataset.itemId);
        chip.addEventListener("click", () => openDetailModal(chip.dataset.itemId));
      });
      document.getElementById("pareto-show-log")?.addEventListener("click", () => setParetoMode("log"));
      document.getElementById("pareto-show-full")?.addEventListener("click", () => setParetoMode("full"));
    } else {
      outlierBar.style.display = "none";
      outlierBar.innerHTML = "";
    }
  }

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
      <tr data-item-id="${it.id}" style="cursor:pointer;">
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
  tbody.querySelectorAll("tr").forEach((tr) => {
    bindHoverPreview(tr, tr.dataset.itemId);
    tr.addEventListener("click", () => openDetailModal(tr.dataset.itemId));
  });

  // 4. Phase 3 Closed-Form Scaling Laws vs. openEMS
  renderScalingRegression();
}

function renderScalingRegression() {
  const card = document.getElementById("scaling-regression-card");
  const reg = catalogData && catalogData.scaling_regression;
  if (!card || !reg) {
    if (card) card.style.display = "none";
    return;
  }
  card.style.display = "block";

  const m = reg.metrics || {};
  const badgeSpecs = [
    ["L_s Unseen MAPE", m.ls_nh ? `${m.ls_nh.test_mape_pct}%` : "N/A", "pill-yellow"],
    ["R_DC Unseen MAPE", m.r_dc_ohm ? `${m.r_dc_ohm.test_mape_pct}%` : "N/A", "pill-lime"],
    ["f_SRF Unseen MAPE", m.f_srf_ghz ? `${m.f_srf_ghz.test_mape_pct}%` : "N/A", "pill-cyan"],
    ["Samples", `${reg.num_train} train / ${reg.num_test} unseen`, ""],
  ];
  document.getElementById("scaling-mape-badges").innerHTML = badgeSpecs
    .map(([lbl, val, cls]) => `<span class="pill ${cls}">${lbl}: <b>${val}</b></span>`)
    .join("");

  // SVG: Regressed Ls(D_out, N) curves + openEMS points
  const w = 880, h = 300, ml = 68, mr = 32, mt = 24, mb = 46;
  const pw = w - ml - mr, ph = h - mt - mb;
  const curves = reg.scaling_curves || {};
  const pts = reg.points || [];
  const allD = [80, 280, ...pts.map((p) => p.d_out_um)];
  const minD = 75, maxD = Math.max(250, ...allD) + 10;
  const allL = [
    ...pts.map((p) => p.ls_em_nh),
    ...Object.values(curves).flat().map((c) => c.ls_nh),
  ];
  const maxL = Math.max(0.5, ...allL) * 1.12;
  const sx = (d) => ml + ((d - minD) / (maxD - minD)) * pw;
  const sy = (l) => mt + ph - (l / maxL) * ph;

  let svg = `<svg viewBox="0 0 ${w} ${h}" style="width:100%; height:auto;">`;
  svg += `<rect x="${ml}" y="${mt}" width="${pw}" height="${ph}" fill="#fffaf0" stroke="#151b20" stroke-width="1.8"/>`;
  for (let i = 0; i <= 5; i++) {
    const frac = i / 5;
    const gx = ml + frac * pw;
    const gy = mt + ph - frac * ph;
    svg += `<line x1="${gx}" y1="${mt}" x2="${gx}" y2="${mt + ph}" stroke="#eee4c8" stroke-width="1"/>`;
    svg += `<line x1="${ml}" y1="${gy}" x2="${ml + pw}" y2="${gy}" stroke="#eee4c8" stroke-width="1"/>`;
    svg += `<text x="${gx}" y="${mt + ph + 16}" text-anchor="middle" font-size="10" font-family="JetBrains Mono, monospace" fill="#151b20">${(minD + frac * (maxD - minD)).toFixed(0)}</text>`;
    svg += `<text x="${ml - 8}" y="${gy + 3.5}" text-anchor="end" font-size="10" font-family="JetBrains Mono, monospace" fill="#151b20">${(frac * maxL).toFixed(2)}</text>`;
  }

  const colors = { "N=1": "#22bfd7", "N=2": "#8275e8", "N=3": "#f38469" };
  Object.entries(curves).forEach(([label, arr]) => {
    const poly = arr.map((c) => `${sx(c.d_out_um).toFixed(1)},${sy(c.ls_nh).toFixed(1)}`).join(" ");
    const col = colors[label] || "#151b20";
    svg += `<polyline points="${poly}" fill="none" stroke="${col}" stroke-width="2.6"/>`;
    const last = arr[arr.length - 1];
    if (last) {
      svg += `<text x="${sx(last.d_out_um) + 6}" y="${sy(last.ls_nh) + 4}" font-size="10.5" font-weight="800" fill="${col}">${label}</text>`;
    }
  });

  pts.forEach((p) => {
    const cx = sx(p.d_out_um);
    const cy = sy(p.ls_em_nh);
    const col = colors[`N=${p.turns}`] || "#151b20";
    if (p.split === "test") {
      svg += `<polygon points="${cx},${cy - 6} ${cx + 6},${cy} ${cx},${cy + 6} ${cx - 6},${cy}" fill="#ffc83e" stroke="#151b20" stroke-width="1.5"><title>${p.key} (Unseen): EM=${p.ls_em_nh}nH, Pred=${p.ls_pred_nh}nH</title></polygon>`;
    } else {
      svg += `<circle cx="${cx}" cy="${cy}" r="4.5" fill="${col}" stroke="#151b20" stroke-width="1.4"><title>${p.key} (Train): EM=${p.ls_em_nh}nH, Pred=${p.ls_pred_nh}nH</title></circle>`;
    }
  });

  svg += `<text x="${ml + pw / 2}" y="${h - 8}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#151b20">Outer Footprint D_out (&micro;m) &mdash; Lines: Regressed Mohan Law | Circles: openEMS Train | Diamonds: Unseen Test</text>`;
  svg += `<text x="18" y="${mt + ph / 2}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#151b20" transform="rotate(-90, 18, ${mt + ph / 2})">Inductance L_s (nH)</text>`;
  svg += `</svg>`;
  document.getElementById("scaling-laws-chart-wrap").innerHTML = svg;

  const rtbody = document.querySelector("#scaling-regression-table tbody");
  rtbody.innerHTML = pts
    .map(
      (p) => `
      <tr>
        <td style="font-weight:800;">${p.key}</td>
        <td><span class="pill ${p.split === "test" ? "pill-yellow" : ""}">${p.split === "test" ? "Unseen Test" : "Train"}</span></td>
        <td class="mono">${p.turns}</td>
        <td class="mono">${p.width_um} / ${p.space_um}</td>
        <td class="mono">${p.d_out_um}</td>
        <td class="mono">${p.ls_em_nh} / ${p.ls_pred_nh}</td>
        <td class="mono">${p.rdc_em_ohm} / ${p.rdc_pred_ohm}</td>
        <td class="mono">${p.fsrf_em_ghz} / ${p.fsrf_pred_ghz}</td>
      </tr>
    `
    )
    .join("");
}

async function loadGitHubStars() {
  const el = document.getElementById("github-star-count");
  if (!el) return;
  try {
    const res = await fetch("https://api.github.com/repos/SJTU-YONGFU-RESEARCH-GRP/fractal-inductor");
    if (!res.ok) return;
    const data = await res.json();
    if (typeof data.stargazers_count === "number") {
      const n = data.stargazers_count;
      el.textContent = n >= 1000 ? `${(n / 1000).toFixed(1)}k` : String(n);
    }
  } catch (_) {
    // Keep default "0" if offline or rate-limited
  }
}

async function init() {
  loadGitHubStars();
  try {
    const res = await fetch("data/catalog.json");
    if (!res.ok) {
      throw new Error(`HTTP ${res.status} ${res.statusText}`);
    }
    catalogData = await res.json();
    renderGallery();
    renderTable();
    renderParetoAndScaling();
  } catch (err) {
    console.error("Failed to load catalog.json:", err);
    const root = document.getElementById("gallery-sections");
    if (root) {
      root.innerHTML = `<div class="panel" style="border-color:var(--coral);padding:18px;">
        <strong>Failed to load catalog data</strong> (${escapeHtml(String(err))}).<br/>
        If you opened <code>index.html</code> via <code>file://</code>, serve the <code>websites/</code> directory over HTTP (e.g. <code>python3 -m http.server</code>).
      </div>`;
    }
  }
}

document.querySelectorAll(".tab-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
    document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById(`tab-${btn.dataset.tab}`).classList.add("active");
    hideHoverPreview();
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

function setParetoMode(mode) {
  paretoMode = mode;
  paretoZoom = 1.0;
  document.querySelectorAll("[data-pareto-mode]").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.paretoMode === mode);
  });
  renderParetoAndScaling();
}

document.querySelectorAll("[data-pareto-mode]").forEach((btn) => {
  btn.addEventListener("click", () => setParetoMode(btn.dataset.paretoMode));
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
