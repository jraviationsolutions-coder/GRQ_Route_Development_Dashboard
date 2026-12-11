<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Groningen Airport Eelde (GRQ) | Route Development Intelligence</title>
<!-- SheetJS for client-side .xlsx & .csv parsing -->
<script src="https://cdn.sheetjs.com/xlsx-0.20.2/package/dist/xlsx.full.min.js"></script>
<!-- Plotly.js for interactive charts & geospatial map -->
<script src="https://cdn.plot.ly/plotly-2.32.0.min.js"></script>
<style>
:root {
    --grq-orange: #F37021;
    --grq-orange-light: #FF9E5E;
    --grq-teal: #0D9488;
    --grq-slate: #64748B;
    --bg-main: #F8FAFC;
    --bg-card: #FFFFFF;
    --bg-sidebar: #FFFFFF;
    --text-main: #0F172A;
    --text-muted: #475569;
    --border-color: rgba(100, 116, 139, 0.22);
    --pad-main: 1.25rem 1.8rem;
    --header-pad: 16px 22px;
    --header-mb: 18px;
    --title-size: 1.28rem;
    --metric-pad: 14px 16px;
    --metric-val: 1.55rem;
    --tab-pad: 9px 15px;
    --tab-font: 0.85rem;
}

body.dark-mode {
    --bg-main: #0E1117;
    --bg-card: #1E232B;
    --bg-sidebar: #161A20;
    --text-main: #F1F5F9;
    --text-muted: #94A3B8;
    --border-color: rgba(148, 163, 184, 0.22);
}

body.compact-14 {
    --pad-main: 0.75rem 1.15rem;
    --header-pad: 10px 16px;
    --header-mb: 12px;
    --title-size: 1.08rem;
    --metric-pad: 9px 12px;
    --metric-val: 1.28rem;
    --tab-pad: 6px 11px;
    --tab-font: 0.78rem;
}

* { box-sizing: border-box; }
body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    background-color: var(--bg-main);
    color: var(--text-main);
    display: flex;
    min-height: 100vh;
    transition: background-color 0.2s, color 0.2s;
}

/* Sidebar */
.sidebar {
    width: 280px;
    min-width: 260px;
    background-color: var(--bg-sidebar);
    border-right: 1px solid var(--border-color);
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 14px;
    overflow-y: auto;
}
body.compact-14 .sidebar {
    width: 245px;
    min-width: 235px;
    padding: 12px;
    gap: 10px;
}
.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    padding-bottom: 12px;
    border-bottom: 1px solid var(--border-color);
}
.sidebar-brand-title {
    font-weight: 700;
    font-size: 0.86rem;
    letter-spacing: 0.08em;
    line-height: 1.2;
}
.sidebar-brand-sub {
    font-size: 0.72rem;
    color: var(--grq-orange);
    font-weight: 600;
    margin-top: 2px;
}
.sidebar-section-title {
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--text-muted);
    margin: 4px 0 2px 0;
}
.control-group {
    display: flex;
    flex-direction: column;
    gap: 5px;
}
.control-group label {
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--text-main);
}
.toggle-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: rgba(128,128,128,0.07);
    padding: 8px 10px;
    border-radius: 6px;
    border: 1px solid var(--border-color);
    font-size: 0.78rem;
    font-weight: 600;
    cursor: pointer;
}
.toggle-row input {
    accent-color: var(--grq-orange);
    width: 16px;
    height: 16px;
    cursor: pointer;
}
.file-upload-box {
    border: 1.5px dashed var(--grq-orange);
    border-radius: 6px;
    padding: 10px;
    text-align: center;
    background: rgba(243, 112, 33, 0.05);
    cursor: pointer;
    font-size: 0.76rem;
}
.file-upload-box:hover {
    background: rgba(243, 112, 33, 0.11);
}
select[multiple], select, input[type="range"] {
    width: 100%;
    background-color: var(--bg-main);
    color: var(--text-main);
    border: 1px solid var(--border-color);
    border-radius: 5px;
    padding: 5px 7px;
    font-size: 0.78rem;
}
select[multiple] {
    height: 82px;
}
.btn-reset {
    background: transparent;
    border: 1px solid var(--border-color);
    color: var(--text-main);
    padding: 6px 10px;
    border-radius: 5px;
    font-size: 0.76rem;
    font-weight: 600;
    cursor: pointer;
}
.btn-reset:hover {
    border-color: var(--grq-orange);
    color: var(--grq-orange);
}

/* Main Content */
.main-content {
    flex: 1;
    padding: var(--pad-main);
    overflow-x: hidden;
    max-width: 100%;
}
.brand-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background-color: var(--bg-card);
    border: 1px solid var(--border-color);
    border-left: 5px solid var(--grq-orange);
    border-radius: 8px;
    padding: var(--header-pad);
    margin-bottom: var(--header-mb);
    flex-wrap: wrap;
    gap: 10px;
}
.brand-left {
    display: flex;
    align-items: center;
    gap: 14px;
}
.brand-title {
    font-size: var(--title-size);
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    margin: 0;
}
.brand-subtitle {
    color: var(--text-muted);
    font-size: 0.80rem;
    margin-top: 2px;
}
.badge-group {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
}
.badge {
    padding: 4px 10px;
    border-radius: 4px;
    font-size: 0.70rem;
    font-weight: 700;
    letter-spacing: 0.07em;
    border: 1px solid var(--border-color);
    background: rgba(128,128,128,0.08);
}
.badge-orange {
    color: var(--grq-orange);
    border-color: var(--grq-orange);
    background: rgba(243, 112, 33, 0.10);
}

/* Tabs */
.tabs {
    display: flex;
    gap: 4px;
    border-bottom: 1px solid var(--border-color);
    margin-bottom: 14px;
    flex-wrap: wrap;
}
.tab-btn {
    background-color: var(--bg-card);
    color: var(--text-main);
    border: 1px solid var(--border-color);
    border-bottom: none;
    border-radius: 5px 5px 0 0;
    padding: var(--tab-pad);
    font-size: var(--tab-font);
    font-weight: 500;
    cursor: pointer;
    opacity: 0.82;
}
.tab-btn.active {
    background-color: var(--grq-orange);
    color: #FFFFFF;
    border-color: var(--grq-orange);
    font-weight: 600;
    opacity: 1;
}
.tab-pane {
    display: none;
}
.tab-pane.active {
    display: block;
}

/* Grids & Cards */
.grid-4 {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 12px;
    margin-bottom: 14px;
}
.grid-3 {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 12px;
    margin-bottom: 14px;
}
.grid-2 {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 14px;
    margin-bottom: 14px;
}
@media (max-width: 1024px) {
    .grid-4 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .grid-2, .grid-3 { grid-template-columns: 1fr; }
}

.metric-card {
    background-color: var(--bg-card);
    border: 1px solid var(--border-color);
    border-top: 3px solid var(--grq-orange);
    border-radius: 6px;
    padding: var(--metric-pad);
}
.metric-label {
    font-size: 0.74rem;
    color: var(--text-muted);
    font-weight: 600;
}
.metric-value {
    font-size: var(--metric-val);
    font-weight: 700;
    margin-top: 4px;
}
.metric-delta {
    font-size: 0.74rem;
    color: var(--grq-teal);
    font-weight: 600;
    margin-top: 2px;
}

.signal-card {
    background-color: var(--bg-card);
    border: 1px solid var(--border-color);
    border-left: 3px solid var(--grq-orange);
    border-radius: 6px;
    padding: 9px 12px;
}
.signal-label {
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--text-muted);
    font-weight: 600;
}
.signal-value {
    font-size: 0.94rem;
    font-weight: 700;
    margin-top: 2px;
}

.chart-card {
    background-color: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 6px;
    padding: 8px 10px;
}

/* Tables */
.table-wrap {
    background-color: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 6px;
    overflow: auto;
    max-height: 330px;
}
body.compact-14 .table-wrap {
    max-height: 260px;
}
table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.79rem;
}
th, td {
    padding: 7px 10px;
    text-align: left;
    border-bottom: 1px solid var(--border-color);
    white-space: nowrap;
}
th {
    background-color: rgba(128,128,128,0.08);
    font-weight: 700;
    position: sticky;
    top: 0;
    z-index: 2;
}
.score-bar-bg {
    width: 85px;
    height: 8px;
    background: rgba(128,128,128,0.2);
    border-radius: 4px;
    display: inline-block;
    vertical-align: middle;
    margin-right: 6px;
}
.score-bar-fill {
    height: 100%;
    background: var(--grq-orange);
    border-radius: 4px;
}

.section-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
    flex-wrap: wrap;
    gap: 8px;
}
.section-bar h2 {
    margin: 0;
    font-size: 1.12rem;
}
.btn-method {
    background: var(--bg-card);
    border: 1px solid var(--grq-orange);
    color: var(--grq-orange);
    padding: 5px 11px;
    border-radius: 5px;
    font-size: 0.76rem;
    font-weight: 600;
    cursor: pointer;
}
.method-panel {
    display: none;
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-left: 4px solid var(--grq-teal);
    border-radius: 6px;
    padding: 12px 14px;
    margin-bottom: 12px;
    font-size: 0.80rem;
}
.method-panel.open {
    display: block;
}

.brand-footer {
    margin-top: 22px;
    padding-top: 10px;
    border-top: 1px solid var(--border-color);
    display: flex;
    justify-content: space-between;
    color: var(--text-muted);
    font-size: 0.74rem;
    flex-wrap: wrap;
    gap: 8px;
}
</style>
</head>
<body class="compact-14">

<!-- SIDEBAR -->
<aside class="sidebar">
    <div class="sidebar-brand">
        <svg width="34" height="42" viewBox="0 0 80 100" fill="none" xmlns="http://www.w3.org/2000/svg">
            <ellipse cx="14" cy="60" rx="7" ry="15" transform="rotate(24 14 60)" fill="#F37021"/>
            <ellipse cx="32" cy="33" rx="5.5" ry="11.5" transform="rotate(38 32 33)" fill="#F37021"/>
            <ellipse cx="52" cy="15" rx="3.8" ry="8.5" transform="rotate(50 52 15)" fill="#F37021"/>
            <ellipse cx="26" cy="80" rx="10.5" ry="19" transform="rotate(22 26 80)" fill="#F37021"/>
            <ellipse cx="48" cy="40" rx="8.5" ry="16.5" transform="rotate(36 48 40)" fill="#F37021"/>
            <ellipse cx="68" cy="11" rx="6" ry="13.5" transform="rotate(48 68 11)" fill="#F37021"/>
        </svg>
        <div>
            <div class="sidebar-brand-title">GRONINGEN<br>AIRPORT EELDE</div>
            <div class="sidebar-brand-sub">Route Development Suite</div>
        </div>
    </div>

    <label class="toggle-row" title="Compactere marges, grafieken en tabellen voor 14-inch laptops">
        <span>14-inch Laptop Optimalisatie</span>
        <input type="checkbox" id="toggle14" checked onchange="toggle14Inch()">
    </label>

    <label class="toggle-row">
        <span>Dark Mode</span>
        <input type="checkbox" id="toggleDark" onchange="toggleDarkMode()">
    </label>

    <div class="control-group">
        <label class="file-upload-box" for="fileInput">
            <strong>📂 Upload .xlsx of .csv</strong><br>
            <span id="loadedFileLabel" style="color:var(--text-muted);">Standaard: test-grq.xlsx geladen</span>
            <input type="file" id="fileInput" accept=".xlsx,.xls,.csv" multiple style="display:none" onchange="handleFileUpload(event)">
        </label>
    </div>

    <div class="sidebar-section-title">Global Parameters</div>

    <div class="control-group">
        <label for="filterRoutes">Proposed Routes (Ctrl/Cmd voor meerdere):</label>
        <select id="filterRoutes" multiple onchange="renderAll()"></select>
    </div>

    <div class="control-group">
        <label for="filterPax">Passenger Segment (PAX Type):</label>
        <select id="filterPax" multiple onchange="renderAll()"></select>
    </div>

    <div class="control-group">
        <label for="filterLeak">Min. Surface Leakage: <span id="leakSliderVal">0</span> PAX</label>
        <input type="range" id="filterLeak" min="0" max="1000" value="0" oninput="document.getElementById('leakSliderVal').innerText=this.value; renderAll();">
    </div>

    <button class="btn-reset" onclick="resetFilters()">↺ Reset Filters</button>
</aside>

<!-- MAIN CONTENT -->
<main class="main-content">
    <div class="brand-header">
        <div class="brand-left">
            <svg width="36" height="44" viewBox="0 0 80 100" fill="none" xmlns="http://www.w3.org/2000/svg">
                <ellipse cx="14" cy="60" rx="7" ry="15" transform="rotate(24 14 60)" fill="#F37021"/>
                <ellipse cx="32" cy="33" rx="5.5" ry="11.5" transform="rotate(38 32 33)" fill="#F37021"/>
                <ellipse cx="52" cy="15" rx="3.8" ry="8.5" transform="rotate(50 52 15)" fill="#F37021"/>
                <ellipse cx="26" cy="80" rx="10.5" ry="19" transform="rotate(22 26 80)" fill="#F37021"/>
                <ellipse cx="48" cy="40" rx="8.5" ry="16.5" transform="rotate(36 48 40)" fill="#F37021"/>
                <ellipse cx="68" cy="11" rx="6" ry="13.5" transform="rotate(48 68 11)" fill="#F37021"/>
            </svg>
            <div>
                <div class="brand-title">Groningen Airport Eelde</div>
                <div class="brand-subtitle">Route Development &amp; Market Intelligence Platform</div>
            </div>
        </div>
        <div class="badge-group">
            <span class="badge" id="modeBadge">14" COMPACT VIEW</span>
            <span class="badge">MK-METRIC O&amp;D ENGINE</span>
            <span class="badge badge-orange">GRQ / EHGG</span>
        </div>
    </div>

    <!-- NAVIGATION TABS -->
    <div class="tabs">
        <button class="tab-btn active" onclick="switchTab('tab-exec', this)">Executive Matrix</button>
        <button class="tab-btn" onclick="switchTab('tab-deep', this)">Route Deep-Dive</button>
        <button class="tab-btn" onclick="switchTab('tab-slf', this)">Loadfactors &amp; Capacity</button>
        <button class="tab-btn" onclick="switchTab('tab-prop', this)">Proposals (Sheet 1)</button>
        <button class="tab-btn" onclick="switchTab('tab-choice', this)">Airport Choice</button>
        <button class="tab-btn" onclick="switchTab('tab-map', this)">Competitor Map</button>
        <button class="tab-btn" onclick="switchTab('tab-leak', this)">Surface Leakage</button>
        <button class="tab-btn" onclick="switchTab('tab-conn', this)">Connectivity &amp; Fleet</button>
    </div>

    <!-- TAB 0: EXECUTIVE MATRIX -->
    <section id="tab-exec" class="tab-pane active">
        <div class="section-bar">
            <h2>Executive Decision Matrix — Proposed Routes</h2>
            <button class="btn-method" onclick="document.getElementById('methodBox').classList.toggle('open')">ℹ️ Scoring Methodology</button>
        </div>
        <div id="methodBox" class="method-panel">
            <strong>Route Potential Score (0 – 100 pts):</strong> <code>Score = (0.45 × Demand) + (0.35 × Connectivity) + (0.20 × Market Headroom)</code>
            <ul style="margin:6px 0 0 18px; padding:0;">
                <li><strong>Catchment Demand (45%):</strong> Genormaliseerd volume uit <em>Route Competitors</em> (<code>PAX from catchment</code>) t.o.v. het hoogste voorstel.</li>
                <li><strong>Transfer Connectivity (35%):</strong> Gemiddelde <code>Transfer Potential %</code> over losse weekdagen (<code>Mo</code>–<code>Su</code>, excl. <code>AverageDay</code>) voor de voorgestelde carrier(s).</li>
                <li><strong>Market Headroom (20%):</strong> Niet-captief marktaandeel buiten de dominante concurrerende luchthaven: <code>min((100% − Max Choice Prob) × 2.5, 100)</code>.</li>
            </ul>
        </div>
        <div class="grid-4" id="execMetrics"></div>
        <div class="grid-2">
            <div class="chart-card"><div id="chartRank"></div></div>
            <div class="chart-card"><div id="chartDemandCompare"></div></div>
        </div>
        <div class="table-wrap" id="tableMatrix"></div>
    </section>

    <!-- TAB 1: ROUTE DEEP-DIVE -->
    <section id="tab-deep" class="tab-pane">
        <div class="section-bar">
            <h2>Route Deep-Dive Assessment</h2>
            <div style="min-width:240px;">
                <select id="deepSelect" onchange="renderDeepDive()"></select>
            </div>
        </div>
        <div class="grid-4" id="deepMetrics"></div>
        <div class="grid-4" id="deepSignals"></div>
        <div class="grid-2">
            <div class="chart-card"><div id="chartRadar"></div></div>
            <div class="chart-card"><div id="chartDeepDays"></div></div>
        </div>
    </section>

    <!-- TAB 2: LOADFACTORS & CAPACITY -->
    <section id="tab-slf" class="tab-pane">
        <div class="section-bar"><h2>Estimated Loadfactors % &amp; Capacity Forecast</h2></div>
        <div class="grid-4" id="slfMetrics"></div>
        <div class="grid-2">
            <div class="chart-card"><div id="chartSlfSplit"></div></div>
            <div class="chart-card"><div id="chartSlfPct"></div></div>
        </div>
        <div class="table-wrap" id="tableSlf"></div>
    </section>

    <!-- TAB 3: PROPOSALS -->
    <section id="tab-prop" class="tab-pane">
        <div class="section-bar"><h2>Route Proposals — Baseline Input (Sheet 1)</h2></div>
        <div class="grid-3" id="propMetrics"></div>
        <div class="table-wrap" id="tableProp"></div>
    </section>

    <!-- TAB 4: AIRPORT CHOICE -->
    <section id="tab-choice" class="tab-pane">
        <div class="section-bar"><h2>Airport Choice Model — Competing Routing Share</h2></div>
        <div class="grid-2">
            <div class="chart-card"><div id="chartChoiceBus"></div></div>
            <div class="chart-card"><div id="chartChoiceNonBus"></div></div>
        </div>
        <div class="table-wrap" id="tableChoice"></div>
    </section>

    <!-- TAB 5: COMPETITOR MAP -->
    <section id="tab-map" class="tab-pane">
        <div class="section-bar">
            <h2>Competitor Network Analysis — Catchment Leakage &amp; Geospatial Routing</h2>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
                <select id="mapRouteSelect" onchange="renderCompMap()" style="width:210px;"></select>
                <select id="mapHeightSelect" onchange="renderCompMap()" style="width:175px;">
                    <option value="420" selected>14" Optimal (420px)</option>
                    <option value="560">Standard (560px)</option>
                    <option value="740">Large (740px)</option>
                </select>
            </div>
        </div>
        <div class="grid-3" id="mapMetrics"></div>
        <div class="chart-card" style="margin-bottom:14px;"><div id="chartGeoMap"></div></div>
        <div class="grid-2">
            <div class="chart-card"><div id="chartCompFreq"></div></div>
            <div class="chart-card"><div id="chartCompPax"></div></div>
        </div>
        <div class="table-wrap" id="tableComp"></div>
    </section>

    <!-- TAB 6: SURFACE LEAKAGE -->
    <section id="tab-leak" class="tab-pane">
        <div class="section-bar">
            <h2>Surface Leakage Analysis — Unserved Catchment Demand</h2>
            <label style="font-size:0.78rem; display:flex; align-items:center; gap:6px; cursor:pointer;">
                <input type="checkbox" id="chkAllLeak" checked onchange="renderLeakage()">
                Toon alle bestemmingen (incl. niet-voorgestelde routes)
            </label>
        </div>
        <div class="chart-card" style="margin-bottom:14px;"><div id="chartLeak"></div></div>
        <div class="table-wrap" id="tableLeak"></div>
    </section>

    <!-- TAB 7: CONNECTIVITY & FLEET -->
    <section id="tab-conn" class="tab-pane">
        <div class="section-bar"><h2>Weighted Connectivity, Operating Days &amp; Fleet Allocation</h2></div>
        <div class="grid-2">
            <div class="chart-card"><div id="chartConnLine"></div></div>
            <div class="chart-card"><div id="chartFleetPie"></div></div>
        </div>
        <div class="table-wrap" id="tableConn"></div>
    </section>

    <footer class="brand-footer">
        <span><strong>Groningen Airport Eelde (GRQ)</strong> — Route Development &amp; Network Intelligence</span>
        <span><strong>Release [Version 1.1.0 HTML]</strong></span>
        <span>Powered by <strong>JR Aviation Solutions</strong></span>
    </footer>
</main>

<script>
// Embedded initial dataset from test-grq.xlsx
const INITIAL_DATA = {"Proposal Investigation": [{"Departure": "GRQ", "Arrival": "CPH", "City": "Copenhagen", "PAX Type": "Business", "ACFT Propsal": "AT76,E195", "Airline ICAO Propsal": "SAS"}, {"Departure": "GRQ", "Arrival": "AGP", "City": "Malaga", "PAX Type": "Non-Business", "ACFT Propsal": "A20N, A21N", "Airline ICAO Propsal": "TRA,VLG"}, {"Departure": "GRQ", "Arrival": "ALC", "City": "Alicante", "PAX Type": "Non-Business", "ACFT Propsal": "A20N, A21N", "Airline ICAO Propsal": "TRA,VLG"}], "Airport Choice": [{"Route": "AMS --- --- CPH", "Probability% Business": 87633.0, "Probability% Non-Business": 89056.0, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Business"}, {"Route": "DUS --- --- CPH", "Probability% Business": 8845.0, "Probability% Non-Business": 8617.0, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Business"}, {"Route": "HAM --- --- CPH", "Probability% Business": 3521.0, "Probability% Non-Business": 2327.0, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Business"}, {"Route": "AMS --- --- AGP", "Probability% Business": 77.894, "Probability% Non-Business": 78.161, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "EIN --- --- AGP", "Probability% Business": 6.594, "Probability% Non-Business": 4.389, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "RTM --- --- AGP", "Probability% Business": 6.516, "Probability% Non-Business": 5.107, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "DUS --- --- AGP", "Probability% Business": 3.448, "Probability% Non-Business": 3.295, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "NRN --- --- AGP", "Probability% Business": 1.524, "Probability% Non-Business": 2.164, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "BRE --- --- AGP", "Probability% Business": 0.43, "Probability% Non-Business": 2.824, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "CGN --- --- AGP", "Probability% Business": 1.066, "Probability% Non-Business": 0.963, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "BRU --- --- AGP", "Probability% Business": 1.265, "Probability% Non-Business": 0.605, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "HAM --- --- AGP", "Probability% Business": 0.353, "Probability% Non-Business": 0.622, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "DTM --- --- AGP", "Probability% Business": 0.241, "Probability% Non-Business": 0.538, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "AMS BCN --- AGP", "Probability% Business": 0.101, "Probability% Non-Business": 0.21, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "AMS --- --- SVQ", "Probability% Business": 0.151, "Probability% Non-Business": 0.161, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "HAJ --- --- AGP", "Probability% Business": 0.026, "Probability% Non-Business": 0.267, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "BRE FRA --- AGP", "Probability% Business": 0.082, "Probability% Non-Business": 0.14, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "CRL --- --- AGP", "Probability% Business": 0.09, "Probability% Non-Business": 0.044, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "BRE AMS --- AGP", "Probability% Business": 0.054, "Probability% Non-Business": 0.154, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "BRE MUC", "Probability% Business": 0.043, "Probability% Non-Business": 0.121, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "AMS FRA ", "Probability% Business": 0.036, "Probability% Non-Business": 0.081, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "AMS MAD ", "Probability% Business": 0.03, "Probability% Non-Business": 0.129, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "EIN SVQ", "Probability% Business": 0.056, "Probability% Non-Business": 0.026, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "AMS --- --- ALC", "Probability% Business": 55.012, "Probability% Non-Business": 64.389, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "EIN --- --- ALC", "Probability% Business": 15.567, "Probability% Non-Business": 6.571, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "RTM --- --- ALC", "Probability% Business": 11.124, "Probability% Non-Business": 7.682, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "NRN --- --- ALC", "Probability% Business": 3.323, "Probability% Non-Business": 3.837, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "DUS --- --- ALC", "Probability% Business": 3.091, "Probability% Non-Business": 3.205, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "AMS --- --- VLC", "Probability% Business": 3.013, "Probability% Non-Business": 1.975, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "BRE --- --- ALC", "Probability% Business": 0.846, "Probability% Non-Business": 4.803, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "CGN --- --- ALC", "Probability% Business": 2.084, "Probability% Non-Business": 1.306, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "BRU --- --- ALC", "Probability% Business": 3.263, "Probability% Non-Business": 0.819, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "FMO --- --- ALC", "Probability% Business": 0.599, "Probability% Non-Business": 3.168, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "EIN --- --- VLC", "Probability% Business": 0.82, "Probability% Non-Business": 0.247, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "DTM --- --- ALC", "Probability% Business": 0.121, "Probability% Non-Business": 0.698, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "HAM --- --- ALC", "Probability% Business": 0.18, "Probability% Non-Business": 0.405, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "AMS BCN --- ALC", "Probability% Business": 0.14, "Probability% Non-Business": 0.249, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "CRL --- --- ALC", "Probability% Business": 0.393, "Probability% Non-Business": 0.121, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "DUS --- --- VLC", "Probability% Business": 0.209, "Probability% Non-Business": 0.134, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "RTM --- --- VLC", "Probability% Business": 0.131, "Probability% Non-Business": 0.098, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "BRE AMS --- ALC", "Probability% Business": 0.043, "Probability% Non-Business": 0.167, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}, {"Route": "BRE MUC --- ALC", "Probability% Business": 0.043, "Probability% Non-Business": 0.126, "Origin Zone": "NL113 Overig Groningen", "Trip Purpose": "Non-Business"}], "Route Competitors": [{"Invest Original": "GRQ", "Routing": "AMS-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 100.0, "Average Distance (KM)": 809.0, "Travelime (HH:MM)": "04:22:00", "PAX from catchment": 7624.0, "Share % Business": 32.45, "Share % Non-business": 67.55, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "DUS-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 40.0, "Average Distance (KM)": 838.0, "Travelime (HH:MM)": "04:51:00", "PAX from catchment": 345.0, "Share % Business": 29.86, "Share % Non-business": 70.14, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "HAM-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 32.0, "Average Distance (KM)": 573.0, "Travelime (HH:MM)": "05:10:00", "PAX from catchment": 50.0, "Share % Business": 36.0, "Share % Non-business": 64.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "EIN-CPH", "Operating Days per Week": 4.0, "Frequency per Week": 4.0, "Average Distance (KM)": 874.0, "Travelime (HH:MM)": "04:46:00", "PAX from catchment": 38.0, "Share % Business": 18.42, "Share % Non-business": 81.58, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "NRN-CPH", "Operating Days per Week": 3.0, "Frequency per Week": 3.0, "Average Distance (KM)": 812.0, "Travelime (HH:MM)": "05:09:00", "PAX from catchment": 36.0, "Share % Business": 5.56, "Share % Non-business": 94.44, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRU-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 42.0, "Average Distance (KM)": 1066.0, "Travelime (HH:MM)": "06:14:00", "PAX from catchment": 18.0, "Share % Business": 50.0, "Share % Non-business": 50.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRE-AMS-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 31.0, "Average Distance (KM)": 1083.0, "Travelime (HH:MM)": "06:35:00", "PAX from catchment": 8.0, "Share % Business": 37.5, "Share % Non-business": 62.5, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRE-FRA-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 26.0, "Average Distance (KM)": 1181.0, "Travelime (HH:MM)": "06:35:00", "PAX from catchment": 6.0, "Share % Business": 33.33, "Share % Non-business": 66.67, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "FMO-FRA-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 23.0, "Average Distance (KM)": 1059.0, "Travelime (HH:MM)": "06:41:00", "PAX from catchment": 4.0, "Share % Business": 50.0, "Share % Non-business": 50.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "GRQ-AMS-CPH", "Operating Days per Week": 1.0, "Frequency per Week": 1.0, "Average Distance (KM)": 820.0, "Travelime (HH:MM)": "04:51:00", "PAX from catchment": 2.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS-OSL-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 49.0, "Average Distance (KM)": 1649.0, "Travelime (HH:MM)": "07:48:00", "PAX from catchment": 2.0, "Share % Business": 100.0, "Share % Non-business": 0.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRE-MUC-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 26.0, "Average Distance (KM)": 1540.0, "Travelime (HH:MM)": "06:32:00", "PAX from catchment": 2.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "HAJ-CPH", "Operating Days per Week": 4.0, "Frequency per Week": 4.0, "Average Distance (KM)": 682.0, "Travelime (HH:MM)": "05:13:00", "PAX from catchment": 2.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "FMO-MUC-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 24.0, "Average Distance (KM)": 1460.0, "Travelime (HH:MM)": "06:37:00", "PAX from catchment": 2.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS-FRA-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 41.0, "Average Distance (KM)": 1222.0, "Travelime (HH:MM)": "06:59:00", "PAX from catchment": 1.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS-ARN-CPH", "Operating Days per Week": 7.0, "Frequency per Week": 53.0, "Average Distance (KM)": 1873.0, "Travelime (HH:MM)": "08:19:00", "PAX from catchment": 1.0, "Share % Business": 100.0, "Share % Non-business": 0.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS --- --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 56.0, "Average Distance (KM)": 2088.0, "Travelime (HH:MM)": "06:31:00", "PAX from catchment": 18985.0, "Share % Business": 10.36, "Share % Non-business": 89.64, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "EIN --- --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 23.0, "Average Distance (KM)": 2054.0, "Travelime (HH:MM)": "06:43:00", "PAX from catchment": 1465.0, "Share % Business": 14.74, "Share % Non-business": 85.26, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "RTM --- --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 14.0, "Average Distance (KM)": 2076.0, "Travelime (HH:MM)": "06:42:00", "PAX from catchment": 1454.0, "Share % Business": 13.27, "Share % Non-business": 86.73, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "DUS --- --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 20.0, "Average Distance (KM)": 2102.0, "Travelime (HH:MM)": "06:57:00", "PAX from catchment": 1134.0, "Share % Business": 9.61, "Share % Non-business": 90.39, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "NRN --- --- AGP", "Operating Days per Week": 6.0, "Frequency per Week": 6.0, "Average Distance (KM)": 2081.0, "Travelime (HH:MM)": "07:11:00", "PAX from catchment": 730.0, "Share % Business": 6.85, "Share % Non-business": 93.15, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRE --- --- AGP", "Operating Days per Week": 2.0, "Frequency per Week": 2.0, "Average Distance (KM)": 2287.0, "Travelime (HH:MM)": "06:28:00", "PAX from catchment": 625.0, "Share % Business": 1.92, "Share % Non-business": 98.08, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "CGN --- --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 13.0, "Average Distance (KM)": 2125.0, "Travelime (HH:MM)": "07:30:00", "PAX from catchment": 324.0, "Share % Business": 10.8, "Share % Non-business": 89.2, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "DTM --- --- AGP", "Operating Days per Week": 3.0, "Frequency per Week": 3.0, "Average Distance (KM)": 2136.0, "Travelime (HH:MM)": "06:33:00", "PAX from catchment": 185.0, "Share % Business": 4.32, "Share % Non-business": 95.68, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRU --- --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 39.0, "Average Distance (KM)": 2076.0, "Travelime (HH:MM)": "08:06:00", "PAX from catchment": 184.0, "Share % Business": 18.48, "Share % Non-business": 81.52, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "HAM --- --- AGP", "Operating Days per Week": 6.0, "Frequency per Week": 12.0, "Average Distance (KM)": 2514.0, "Travelime (HH:MM)": "08:03:00", "PAX from catchment": 128.0, "Share % Business": 4.69, "Share % Non-business": 95.31, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "HAJ --- --- AGP", "Operating Days per Week": 3.0, "Frequency per Week": 3.0, "Average Distance (KM)": 2383.0, "Travelime (HH:MM)": "07:46:00", "PAX from catchment": 50.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS BCN --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 37.0, "Average Distance (KM)": 2212.0, "Travelime (HH:MM)": "09:24:00", "PAX from catchment": 48.0, "Share % Business": 16.67, "Share % Non-business": 83.33, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRE FRA --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 19.0, "Average Distance (KM)": 2347.0, "Travelime (HH:MM)": "08:42:00", "PAX from catchment": 34.0, "Share % Business": 5.88, "Share % Non-business": 94.12, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS --- --- SVQ", "Operating Days per Week": 7.0, "Frequency per Week": 10.0, "Average Distance (KM)": 2210.0, "Travelime (HH:MM)": "08:23:00", "PAX from catchment": 31.0, "Share % Business": 6.45, "Share % Non-business": 93.55, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRE AMS --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 22.0, "Average Distance (KM)": 2362.0, "Travelime (HH:MM)": "09:28:00", "PAX from catchment": 26.0, "Share % Business": 3.85, "Share % Non-business": 96.15, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRE MUC --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 15.0, "Average Distance (KM)": 2613.0, "Travelime (HH:MM)": "09:20:00", "PAX from catchment": 21.0, "Share % Business": 4.76, "Share % Non-business": 95.24, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "FMO MUC --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 14.0, "Average Distance (KM)": 2533.0, "Travelime (HH:MM)": "09:05:00", "PAX from catchment": 20.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "FMO FRA --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 18.0, "Average Distance (KM)": 2225.0, "Travelime (HH:MM)": "08:44:00", "PAX from catchment": 19.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS FRA --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 28.0, "Average Distance (KM)": 2388.0, "Travelime (HH:MM)": "09:45:00", "PAX from catchment": 15.0, "Share % Business": 6.67, "Share % Non-business": 93.33, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS MAD --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 34.0, "Average Distance (KM)": 2095.0, "Travelime (HH:MM)": "08:43:00", "PAX from catchment": 11.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS CDG --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 20.0, "Average Distance (KM)": 2089.0, "Travelime (HH:MM)": "08:24:00", "PAX from catchment": 10.0, "Share % Business": 10.0, "Share % Non-business": 90.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS ZRH --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 29.0, "Average Distance (KM)": 2416.0, "Travelime (HH:MM)": "09:20:00", "PAX from catchment": 10.0, "Share % Business": 10.0, "Share % Non-business": 90.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "CRL --- --- AGP", "Operating Days per Week": 6.0, "Frequency per Week": 8.0, "Average Distance (KM)": 2086.0, "Travelime (HH:MM)": "08:55:00", "PAX from catchment": 9.0, "Share % Business": 11.11, "Share % Non-business": 88.89, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "EIN --- --- SVQ", "Operating Days per Week": 6.0, "Frequency per Week": 6.0, "Average Distance (KM)": 2182.0, "Travelime (HH:MM)": "08:40:00", "PAX from catchment": 6.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "DUS ZRH --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 21.0, "Average Distance (KM)": 2301.0, "Travelime (HH:MM)": "09:31:00", "PAX from catchment": 3.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "NRN PMI --- AGP", "Operating Days per Week": 6.0, "Frequency per Week": 8.0, "Average Distance (KM)": 2295.0, "Travelime (HH:MM)": "09:52:00", "PAX from catchment": 2.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "FMO PMI --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 13.0, "Average Distance (KM)": 2324.0, "Travelime (HH:MM)": "10:16:00", "PAX from catchment": 2.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRE PMI --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 12.0, "Average Distance (KM)": 2473.0, "Travelime (HH:MM)": "09:30:00", "PAX from catchment": 2.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "DUS MUC --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 16.0, "Average Distance (KM)": 2589.0, "Travelime (HH:MM)": "09:16:00", "PAX from catchment": 1.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "DUS BCN --- AGP", "Operating Days per Week": 7.0, "Frequency per Week": 16.0, "Average Distance (KM)": 2182.0, "Travelime (HH:MM)": "10:03:00", "PAX from catchment": 1.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS --- --- ALC", "Operating Days per Week": 7.0, "Frequency per Week": 38.0, "Average Distance (KM)": 1819.0, "Travelime (HH:MM)": "06:23:00", "PAX from catchment": 7827.0, "Share % Business": 9.65, "Share % Non-business": 90.35, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "EIN --- --- ALC", "Operating Days per Week": 7.0, "Frequency per Week": 19.0, "Average Distance (KM)": 1773.0, "Travelime (HH:MM)": "06:34:00", "PAX from catchment": 1122.0, "Share % Business": 19.52, "Share % Non-business": 80.48, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "RTM --- --- ALC", "Operating Days per Week": 7.0, "Frequency per Week": 12.0, "Average Distance (KM)": 1808.0, "Travelime (HH:MM)": "06:30:00", "PAX from catchment": 1104.0, "Share % Business": 14.13, "Share % Non-business": 85.87, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "NRN --- --- ALC", "Operating Days per Week": 6.0, "Frequency per Week": 8.0, "Average Distance (KM)": 1794.0, "Travelime (HH:MM)": "07:01:00", "PAX from catchment": 585.0, "Share % Business": 7.86, "Share % Non-business": 92.14, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRE --- --- ALC", "Operating Days per Week": 2.0, "Frequency per Week": 2.0, "Average Distance (KM)": 1988.0, "Travelime (HH:MM)": "06:16:00", "PAX from catchment": 473.0, "Share % Business": 1.69, "Share % Non-business": 98.31, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "FMO --- --- ALC", "Operating Days per Week": 2.0, "Frequency per Week": 2.0, "Average Distance (KM)": 1835.0, "Travelime (HH:MM)": "06:10:00", "PAX from catchment": 434.0, "Share % Business": 1.38, "Share % Non-business": 98.62, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "DUS --- --- ALC", "Operating Days per Week": 7.0, "Frequency per Week": 9.0, "Average Distance (KM)": 1806.0, "Travelime (HH:MM)": "06:50:00", "PAX from catchment": 413.0, "Share % Business": 7.51, "Share % Non-business": 92.49, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS --- --- VLC", "Operating Days per Week": 7.0, "Frequency per Week": 36.0, "Average Distance (KM)": 1817.0, "Travelime (HH:MM)": "08:01:00", "PAX from catchment": 256.0, "Share % Business": 12.89, "Share % Non-business": 87.11, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "CGN --- --- ALC", "Operating Days per Week": 7.0, "Frequency per Week": 9.0, "Average Distance (KM)": 1822.0, "Travelime (HH:MM)": "07:25:00", "PAX from catchment": 177.0, "Share % Business": 14.12, "Share % Non-business": 85.88, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRU --- --- ALC", "Operating Days per Week": 7.0, "Frequency per Week": 31.0, "Average Distance (KM)": 1800.0, "Travelime (HH:MM)": "08:00:00", "PAX from catchment": 142.0, "Share % Business": 24.65, "Share % Non-business": 75.35, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "DTM --- --- ALC", "Operating Days per Week": 2.0, "Frequency per Week": 2.0, "Average Distance (KM)": 1834.0, "Travelime (HH:MM)": "06:23:00", "PAX from catchment": 80.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "EIN --- --- VLC", "Operating Days per Week": 7.0, "Frequency per Week": 18.0, "Average Distance (KM)": 1772.0, "Travelime (HH:MM)": "08:13:00", "PAX from catchment": 47.0, "Share % Business": 19.15, "Share % Non-business": 80.85, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS BCN --- ALC", "Operating Days per Week": 7.0, "Frequency per Week": 33.0, "Average Distance (KM)": 1851.0, "Travelime (HH:MM)": "09:06:00", "PAX from catchment": 41.0, "Share % Business": 14.63, "Share % Non-business": 85.37, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "HAM --- --- ALC", "Operating Days per Week": 4.0, "Frequency per Week": 5.0, "Average Distance (KM)": 2211.0, "Travelime (HH:MM)": "08:01:00", "PAX from catchment": 39.0, "Share % Business": 5.13, "Share % Non-business": 94.87, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "DUS --- --- VLC", "Operating Days per Week": 7.0, "Frequency per Week": 7.0, "Average Distance (KM)": 1807.0, "Travelime (HH:MM)": "08:28:00", "PAX from catchment": 20.0, "Share % Business": 10.0, "Share % Non-business": 90.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "CRL --- --- ALC", "Operating Days per Week": 7.0, "Frequency per Week": 15.0, "Average Distance (KM)": 1807.0, "Travelime (HH:MM)": "08:48:00", "PAX from catchment": 20.0, "Share % Business": 30.0, "Share % Non-business": 70.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRE MUC --- ALC", "Operating Days per Week": 6.0, "Frequency per Week": 9.0, "Average Distance (KM)": 2275.0, "Travelime (HH:MM)": "09:19:00", "PAX from catchment": 13.0, "Share % Business": 7.69, "Share % Non-business": 92.31, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "RTM --- --- VLC", "Operating Days per Week": 4.0, "Frequency per Week": 4.0, "Average Distance (KM)": 1805.0, "Travelime (HH:MM)": "08:07:00", "PAX from catchment": 13.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS --- --- MAD", "Operating Days per Week": 7.0, "Frequency per Week": 69.0, "Average Distance (KM)": 2038.0, "Travelime (HH:MM)": "09:20:00", "PAX from catchment": 7.0, "Share % Business": 14.29, "Share % Non-business": 85.71, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "BRE AMS --- ALC", "Operating Days per Week": 7.0, "Frequency per Week": 20.0, "Average Distance (KM)": 2111.0, "Travelime (HH:MM)": "10:06:00", "PAX from catchment": 5.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "FMO MUC --- ALC", "Operating Days per Week": 5.0, "Frequency per Week": 7.0, "Average Distance (KM)": 2177.0, "Travelime (HH:MM)": "08:44:00", "PAX from catchment": 2.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": "GRQ", "Routing": "AMS --- --- BCN", "Operating Days per Week": 7.0, "Frequency per Week": 94.0, "Average Distance (KM)": 1958.0, "Travelime (HH:MM)": "12:18:00", "PAX from catchment": 2.0, "Share % Business": 50.0, "Share % Non-business": 50.0, "Catchment": "60 MN"}, {"Invest Original": null, "Routing": null, "Operating Days per Week": 5.0, "Frequency per Week": 5.0, "Average Distance (KM)": 2043.0, "Travelime (HH:MM)": "08:32:00", "PAX from catchment": 1.0, "Share % Business": 0.0, "Share % Non-business": 100.0, "Catchment": "60 MN"}, {"Invest Original": null, "Routing": null, "Operating Days per Week": null, "Frequency per Week": null, "Average Distance (KM)": null, "Travelime (HH:MM)": null, "PAX from catchment": null, "Share % Business": 32.45, "Share % Non-business": 67.55, "Catchment": "60 MN"}], "Surface Leakage": [{"Airport": "GRQ", "Destination": "AAL", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 39.0}, {"Airport": "GRQ", "Destination": "ABZ", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 155.0}, {"Airport": "GRQ", "Destination": "ACE", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 7, "Pax leakage": 292.0}, {"Airport": "GRQ", "Destination": "AER", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 2.0}, {"Airport": "GRQ", "Destination": "ARH", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 1.0}, {"Airport": "GRQ", "Destination": "ARN", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 319.0}, {"Airport": "GRQ", "Destination": "AXD", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 0.0}, {"Airport": "GRQ", "Destination": "AYT", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 743, "Pax leakage": 3.463}, {"Airport": "GRQ", "Destination": "BGO", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 102.0}, {"Airport": "GRQ", "Destination": "BOD", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 7, "Pax leakage": 679.0}, {"Airport": "GRQ", "Destination": "BRS", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 2, "Pax leakage": 645.0}, {"Airport": "GRQ", "Destination": "CEE", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 1.0}, {"Airport": "GRQ", "Destination": "CEK", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 2, "Pax leakage": 2.0}, {"Airport": "GRQ", "Destination": "CGK", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 98.0}, {"Airport": "GRQ", "Destination": "CIT", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 2.0}, {"Airport": "GRQ", "Destination": "CRK", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 65.0}, {"Airport": "GRQ", "Destination": "DPS", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 2, "Pax leakage": 499.0}, {"Airport": "GRQ", "Destination": "DUB", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 1, "Pax leakage": 656.0}, {"Airport": "GRQ", "Destination": "FUE", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 7, "Pax leakage": 617.0}, {"Airport": "GRQ", "Destination": "GCI", "Catchment ID": "NL111", "Region": "Oost-Groningen", "PAX from catchment": 93, "Pax leakage": 0.0}], "Weighted Connectivity": [{"Day outbound": "AverageDay", "Departure GRQ": "11:25:00", "Arrival Dest": "14:45:00", "Block Time Outbound": "3h20", "TZ GRQ": 120, "Day inbound": "AverageDay", "Departure Dest": "15:20:00", "Arrival GRQ": "18:40:00", "Block Time Inbound": "3h20", "TZ Dest": 120, "Transfer Potential": 80.9, "Fleet": "ATR", "Airline": "SAS"}, {"Day outbound": "Mo", "Departure GRQ": "12:25:00", "Arrival Dest": "15:45:00", "Block Time Outbound": "3h20", "TZ GRQ": 120, "Day inbound": "Mo", "Departure Dest": "17:25:00", "Arrival GRQ": "20:45:00", "Block Time Inbound": "3h20", "TZ Dest": 120, "Transfer Potential": 97.2, "Fleet": "ATR", "Airline": "SAS"}, {"Day outbound": "Tu", "Departure GRQ": "11:25:00", "Arrival Dest": "14:45:00", "Block Time Outbound": "3h20", "TZ GRQ": 120, "Day inbound": "Tu", "Departure Dest": "15:20:00", "Arrival GRQ": "18:40:00", "Block Time Inbound": "3h20", "TZ Dest": 120, "Transfer Potential": 63.2, "Fleet": "ATR", "Airline": "SAS"}, {"Day outbound": "We", "Departure GRQ": "11:25:00", "Arrival Dest": "14:45:00", "Block Time Outbound": "3h20", "TZ GRQ": 120, "Day inbound": "We", "Departure Dest": "15:20:00", "Arrival GRQ": "18:40:00", "Block Time Inbound": "3h20", "TZ Dest": 120, "Transfer Potential": 86.6, "Fleet": "ATR", "Airline": "SAS"}, {"Day outbound": "Th", "Departure GRQ": "13:15:00", "Arrival Dest": "16:35:00", "Block Time Outbound": "3h20", "TZ GRQ": 120, "Day inbound": "Th", "Departure Dest": "17:40:00", "Arrival GRQ": "21:00:00", "Block Time Inbound": "3h20", "TZ Dest": 120, "Transfer Potential": 86.2, "Fleet": "ATR", "Airline": "SAS"}, {"Day outbound": "Fr", "Departure GRQ": "09:15:00", "Arrival Dest": "12:35:00", "Block Time Outbound": "3h20", "TZ GRQ": 120, "Day inbound": "Fr", "Departure Dest": "13:25:00", "Arrival GRQ": "16:45:00", "Block Time Inbound": "3h20", "TZ Dest": 120, "Transfer Potential": 88.7, "Fleet": "ATR", "Airline": "SAS"}, {"Day outbound": "Sa", "Departure GRQ": "13:55:00", "Arrival Dest": "17:15:00", "Block Time Outbound": "3h20", "TZ GRQ": 120, "Day inbound": "Sa", "Departure Dest": "17:55:00", "Arrival GRQ": "21:15:00", "Block Time Inbound": "3h20", "TZ Dest": 120, "Transfer Potential": 91.7, "Fleet": "ATR", "Airline": "SAS"}, {"Day outbound": "Su", "Departure GRQ": "13:35:00", "Arrival Dest": "16:55:00", "Block Time Outbound": "3h20", "TZ GRQ": 120, "Day inbound": "Su", "Departure Dest": "17:25:00", "Arrival GRQ": "20:45:00", "Block Time Inbound": "3h20", "TZ Dest": 120, "Transfer Potential": 100.0, "Fleet": "ATR", "Airline": "SAS"}, {"Day outbound": "AverageDay", "Departure GRQ": "13:10:00", "Arrival Dest": "16:20:00", "Block Time Outbound": "3h10", "TZ GRQ": 120, "Day inbound": "AverageDay", "Departure Dest": "17:30:00", "Arrival GRQ": "20:45:00", "Block Time Inbound": "3h15", "TZ Dest": 120, "Transfer Potential": 65.0, "Fleet": "73H", "Airline": "TRA"}, {"Day outbound": "Mo", "Departure GRQ": "06:20:00", "Arrival Dest": "09:30:00", "Block Time Outbound": "3h10", "TZ GRQ": 120, "Day inbound": "Mo", "Departure Dest": "10:25:00", "Arrival GRQ": "13:40:00", "Block Time Inbound": "3h15", "TZ Dest": 120, "Transfer Potential": 86.7, "Fleet": "73H", "Airline": "TRA"}, {"Day outbound": "Tu", "Departure GRQ": "13:10:00", "Arrival Dest": "16:20:00", "Block Time Outbound": "3h10", "TZ GRQ": 120, "Day inbound": "Tu", "Departure Dest": "16:50:00", "Arrival GRQ": "20:05:00", "Block Time Inbound": "3h15", "TZ Dest": 120, "Transfer Potential": 99.4, "Fleet": "73H", "Airline": "TRA"}, {"Day outbound": "We", "Departure GRQ": "09:25:00", "Arrival Dest": "12:35:00", "Block Time Outbound": "3h10", "TZ GRQ": 120, "Day inbound": "We", "Departure Dest": "13:50:00", "Arrival GRQ": "17:05:00", "Block Time Inbound": "3h15", "TZ Dest": 120, "Transfer Potential": 78.9, "Fleet": "73H", "Airline": "TRA"}, {"Day outbound": "Th", "Departure GRQ": "09:45:00", "Arrival Dest": "12:55:00", "Block Time Outbound": "3h10", "TZ GRQ": 120, "Day inbound": "Th", "Departure Dest": "13:50:00", "Arrival GRQ": "17:05:00", "Block Time Inbound": "3h15", "TZ Dest": 120, "Transfer Potential": 52.2, "Fleet": "73H", "Airline": "TRA"}, {"Day outbound": "Fr", "Departure GRQ": "09:45:00", "Arrival Dest": "12:55:00", "Block Time Outbound": "3h10", "TZ GRQ": 120, "Day inbound": "Fr", "Departure Dest": "14:10:00", "Arrival GRQ": "17:25:00", "Block Time Inbound": "3h15", "TZ Dest": 120, "Transfer Potential": 100.0, "Fleet": "73H", "Airline": "TRA"}, {"Day outbound": "Sa", "Departure GRQ": "06:25:00", "Arrival Dest": "09:35:00", "Block Time Outbound": "3h10", "TZ GRQ": 120, "Day inbound": "Sa", "Departure Dest": "10:05:00", "Arrival GRQ": "13:20:00", "Block Time Inbound": "3h15", "TZ Dest": 120, "Transfer Potential": 97.5, "Fleet": "73H", "Airline": "TRA"}, {"Day outbound": "Su", "Departure GRQ": "13:45:00", "Arrival Dest": "16:55:00", "Block Time Outbound": "3h10", "TZ GRQ": 120, "Day inbound": "Su", "Departure Dest": "17:30:00", "Arrival GRQ": "20:45:00", "Block Time Inbound": "3h15", "TZ Dest": 120, "Transfer Potential": 79.8, "Fleet": "73H", "Airline": "TRA"}, {"Day outbound": "AverageDay", "Departure GRQ": "09:35:00", "Arrival Dest": "11:10:00", "Block Time Outbound": "1h35", "TZ GRQ": 120, "Day inbound": "AverageDay", "Departure Dest": "11:50:00", "Arrival GRQ": "13:30:00", "Block Time Inbound": "1h40", "TZ Dest": 120, "Transfer Potential": 81.8, "Fleet": "A21N", "Airline": "TRA"}, {"Day outbound": "Mo", "Departure GRQ": "09:35:00", "Arrival Dest": "11:10:00", "Block Time Outbound": "1h35", "TZ GRQ": 120, "Day inbound": "Mo", "Departure Dest": "12:10:00", "Arrival GRQ": "13:50:00", "Block Time Inbound": "1h40", "TZ Dest": 120, "Transfer Potential": 85.6, "Fleet": "A21N", "Airline": "TRA"}, {"Day outbound": "Tu", "Departure GRQ": "10:25:00", "Arrival Dest": "12:00:00", "Block Time Outbound": "1h35", "TZ GRQ": 120, "Day inbound": "Tu", "Departure Dest": "12:55:00", "Arrival GRQ": "14:35:00", "Block Time Inbound": "1h40", "TZ Dest": 120, "Transfer Potential": 78.1, "Fleet": "A21N", "Airline": "TRA"}, {"Day outbound": "We", "Departure GRQ": "09:35:00", "Arrival Dest": "11:10:00", "Block Time Outbound": "1h35", "TZ GRQ": 120, "Day inbound": "We", "Departure Dest": "11:50:00", "Arrival GRQ": "13:30:00", "Block Time Inbound": "1h40", "TZ Dest": 120, "Transfer Potential": 90.4, "Fleet": "A21N", "Airline": "TRA"}, {"Day outbound": "Th", "Departure GRQ": "10:25:00", "Arrival Dest": "12:00:00", "Block Time Outbound": "1h35", "TZ GRQ": 120, "Day inbound": "Th", "Departure Dest": "12:55:00", "Arrival GRQ": "14:35:00", "Block Time Inbound": "1h40", "TZ Dest": 120, "Transfer Potential": 96.2, "Fleet": "A21N", "Airline": "TRA"}, {"Day outbound": "Fr", "Departure GRQ": "09:35:00", "Arrival Dest": "11:10:00", "Block Time Outbound": "1h35", "TZ GRQ": 120, "Day inbound": "Fr", "Departure Dest": "11:50:00", "Arrival GRQ": "13:30:00", "Block Time Inbound": "1h40", "TZ Dest": 120, "Transfer Potential": 100.0, "Fleet": "A21N", "Airline": "TRA"}, {"Day outbound": "Sa", "Departure GRQ": "10:25:00", "Arrival Dest": "12:00:00", "Block Time Outbound": "1h35", "TZ GRQ": 120, "Day inbound": "Sa", "Departure Dest": "12:55:00", "Arrival GRQ": "14:35:00", "Block Time Inbound": "1h40", "TZ Dest": 120, "Transfer Potential": 77.8, "Fleet": "A21N", "Airline": "TRA"}, {"Day outbound": "Su", "Departure GRQ": "06:05:00", "Arrival Dest": "07:40:00", "Block Time Outbound": "1h35", "TZ GRQ": 120, "Day inbound": "Su", "Departure Dest": "08:15:00", "Arrival GRQ": "09:55:00", "Block Time Inbound": "1h40", "TZ Dest": 120, "Transfer Potential": 64.9, "Fleet": "A21N", "Airline": "TRA"}], "Estimated Loadfactors%": [{"Route": "GRQ - ALC", "Airline": "HV", "Aircrafts": "32Q", "All pax": 49114, "Local pax": 49114, "Transfer pax": 0, "Pax / flight": 236, "Flights": 208, "Capacity": 48256, "SLF %": 101.8}, {"Route": "CPH - GRQ", "Airline": "SK", "Aircrafts": "E95", "All pax": 4613, "Local pax": 3159, "Transfer pax": 1454, "Pax / flight": 22, "Flights": 208, "Capacity": 25376, "SLF %": 18.2}, {"Route": "GRQ - AGP", "Airline": "HV", "Aircrafts": "73H", "All pax": 19487, "Local pax": 19487, "Transfer pax": 0, "Pax / flight": 94, "Flights": 208, "Capacity": 39312, "SLF %": 49.6}], "Concrete Proposal Setup": []};

const GRQ_ORANGE = "#F37021";
const GRQ_ORANGE_LIGHT = "#FF9E5E";
const GRQ_TEAL = "#0D9488";
const GRQ_SLATE = "#64748B";
const GRQ_PALETTE = [GRQ_ORANGE, "#334155", GRQ_TEAL, GRQ_ORANGE_LIGHT, "#94A3B8", "#D95D13"];

const AIRLINE_ICAO_TO_IATA = {
    "SAS": "SK", "SK": "SK", "TRA": "HV", "HV": "HV", "VLG": "VY", "VY": "VY",
    "KLM": "KL", "KL": "KL", "KLC": "KL", "RYR": "FR", "FR": "FR", "EZY": "U2", "U2": "U2",
    "DLH": "LH", "LH": "LH", "EWG": "EW", "EW": "EW", "TFL": "OR", "OR": "OR",
    "CND": "CD", "CD": "CD", "BAW": "BA", "BA": "BA", "WZZ": "W6", "W6": "W6"
};

const AIRPORT_COORDS = {
    "GRQ": [53.1197, 6.5794, "Groningen Airport Eelde (GRQ)"],
    "EHGG": [53.1197, 6.5794, "Groningen Airport Eelde (GRQ)"],
    "AMS": [52.3105, 4.7683, "Amsterdam Schiphol (AMS)"],
    "EIN": [51.4501, 5.3745, "Eindhoven Airport (EIN)"],
    "RTM": [51.9569, 4.4372, "Rotterdam The Hague (RTM)"],
    "MST": [50.9117, 5.7701, "Maastricht Aachen (MST)"],
    "BRE": [53.0475, 8.7867, "Bremen Airport (BRE)"],
    "FMO": [52.1346, 7.6848, "Münster Osnabrück (FMO)"],
    "DUS": [51.2895, 6.7668, "Düsseldorf Airport (DUS)"],
    "CGN": [50.8659, 7.1427, "Cologne Bonn Airport (CGN)"],
    "DTM": [51.5183, 7.6122, "Dortmund Airport (DTM)"],
    "NRN": [51.6024, 6.1422, "Weeze Airport (NRN)"],
    "HAM": [53.6304, 9.9882, "Hamburg Airport (HAM)"],
    "HAJ": [52.4611, 9.6850, "Hannover Airport (HAJ)"],
    "BRU": [50.9010, 4.4856, "Brussels Airport (BRU)"],
    "CRL": [50.4592, 4.4538, "Brussels South Charleroi (CRL)"],
    "STN": [51.8860, 0.2389, "London Stansted (STN)"],
    "LHR": [51.4700, -0.4543, "London Heathrow (LHR)"],
    "LGW": [51.1537, -0.1821, "London Gatwick (LGW)"],
    "LCY": [51.5048, 0.0495, "London City (LCY)"],
    "AGP": [36.6749, -4.4991, "Málaga (AGP)"],
    "ALC": [38.2822, -0.5582, "Alicante (ALC)"],
    "VLC": [39.4893, -0.4816, "Valencia (VLC)"],
    "SVQ": [37.4180, -5.8931, "Sevilla (SVQ)"],
    "PMI": [39.5517, 2.7388, "Palma de Mallorca (PMI)"],
    "BCN": [41.2974, 2.0833, "Barcelona (BCN)"],
    "MAD": [40.4983, -3.5676, "Madrid (MAD)"],
    "FAO": [37.0144, -7.9659, "Faro (FAO)"],
    "LIS": [38.7756, -9.1354, "Lisbon (LIS)"],
    "CPH": [55.6180, 12.6508, "Copenhagen (CPH)"],
    "AAL": [57.0928, 9.8492, "Aalborg (AAL)"],
    "OSL": [60.1976, 11.1004, "Oslo (OSL)"],
    "BGO": [60.2934, 5.2181, "Bergen (BGO)"],
    "ARN": [59.6498, 17.9238, "Stockholm (ARN)"],
    "MUC": [48.3537, 11.7750, "Munich (MUC)"],
    "FRA": [50.0379, 8.5622, "Frankfurt (FRA)"],
    "BER": [52.3667, 13.5033, "Berlin (BER)"],
    "INN": [47.2602, 11.3440, "Innsbruck (INN)"],
    "VIE": [48.1103, 16.5697, "Vienna (VIE)"],
    "ZRH": [47.4582, 8.5555, "Zurich (ZRH)"],
    "GDN": [54.3776, 18.4662, "Gdańsk (GDN)"],
    "WAW": [52.1672, 20.9679, "Warsaw (WAW)"],
    "KRK": [50.0777, 19.7848, "Kraków (KRK)"],
    "SPU": [43.5389, 16.2980, "Split (SPU)"],
    "FCO": [41.8003, 12.2389, "Rome (FCO)"],
    "MXP": [45.6301, 8.7255, "Milan (MXP)"],
    "CDG": [49.0097, 2.5479, "Paris (CDG)"],
    "DUB": [53.4264, -6.2499, "Dublin (DUB)"],
    "EDI": [55.9508, -3.3615, "Edinburgh (EDI)"],
    "MAN": [53.3588, -2.2727, "Manchester (MAN)"],
    "ACE": [28.9455, -13.6052, "Lanzarote (ACE)"],
    "FUE": [28.4527, -13.8638, "Fuerteventura (FUE)"],
    "TFS": [28.0445, -16.5725, "Tenerife (TFS)"],
    "LPA": [27.9319, -15.3866, "Gran Canaria (LPA)"],
    "HER": [35.3397, 25.1803, "Heraklion (HER)"],
    "AYT": [36.8987, 30.8005, "Antalya (AYT)"]
};

let rawSheets = INITIAL_DATA;
let proposals = [];
let matrixRows = [];

function getChartHeight() {
    return document.getElementById('toggle14').checked ? 290 : 400;
}

function toggle14Inch() {
    const is14 = document.getElementById('toggle14').checked;
    document.body.classList.toggle('compact-14', is14);
    document.getElementById('modeBadge').innerText = is14 ? '14" COMPACT VIEW' : 'WIDE DESKTOP VIEW';
    document.getElementById('mapHeightSelect').value = is14 ? "420" : "560";
    renderAll();
}

function toggleDarkMode() {
    document.body.classList.toggle('dark-mode', document.getElementById('toggleDark').checked);
    renderAll();
}

function switchTab(tabId, btn) {
    document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.getElementById(tabId).classList.add('active');
    btn.classList.add('active');
    window.dispatchEvent(new Event('resize'));
}

function fixEuInt(val) {
    if (val === null || val === undefined || val === "") return 0;
    let v = typeof val === 'number' ? val : parseFloat(String(val).replace(/\s/g, '').replace(',', '.'));
    if (isNaN(v)) return 0;
    if (v > 0 && v < 1000 && Math.round(v * 1000) !== Math.round(v) * 1000) {
        return Math.round(v * 1000);
    }
    return Math.round(v);
}

function fixEuProb(val) {
    if (val === null || val === undefined || val === "") return 0;
    let v = parseFloat(String(val).replace(',', '.'));
    if (isNaN(v)) return 0;
    return v > 100 ? v / 1000.0 : v;
}

function parseRoutingEndpoints(routingVal) {
    if (!routingVal) return ["", ""];
    const s = String(routingVal).trim();
    if (!s || s.toLowerCase() === "nan" || s.toLowerCase() === "null") return ["", ""];
    const tokens = s.split(/[\s\-–>\/]+/).map(t => t.trim().toUpperCase()).filter(Boolean);
    if (!tokens.length) return ["", ""];
    return [tokens[0], tokens[tokens.length - 1]];
}

function expandAirlines(list) {
    const set = new Set();
    list.forEach(c => {
        const u = c.toUpperCase().trim();
        if (!u) return;
        set.add(u);
        if (AIRLINE_ICAO_TO_IATA[u]) set.add(AIRLINE_ICAO_TO_IATA[u]);
        Object.entries(AIRLINE_ICAO_TO_IATA).forEach(([k, v]) => {
            if (v === u) set.add(k);
        });
    });
    return set;
}

function matchesIata(textVal, iataSet) {
    if (!iataSet || iataSet.size === 0) return true;
    if (!textVal) return false;
    const tokens = String(textVal).toUpperCase().split(/[^A-Z0-9]+/);
    return tokens.some(t => iataSet.has(t));
}

function initFilters() {
    const propSheet = rawSheets['Proposal Investigation'] || [];
    proposals = propSheet.map(r => {
        const iata = String(r['Arrival'] || r['Destination'] || '').trim().toUpperCase();
        const city = String(r['City'] || '').trim();
        const paxType = String(r['PAX Type'] || 'Unclassified').trim();
        const acft = String(r['ACFT Propsal'] || r['ACFT Proposal'] || 'E190 / B738').trim();
        const airRaw = String(r['Airline ICAO Propsal'] || r['Airline ICAO Proposal'] || '');
        const airlines = airRaw.split(',').map(a => a.trim().toUpperCase()).filter(Boolean);
        return {
            iata,
            city,
            label: city ? `${iata} — ${city}` : iata,
            paxType,
            acft,
            airlines
        };
    }).filter(p => p.iata && p.iata !== 'NAN');

    const routeSel = document.getElementById('filterRoutes');
    routeSel.innerHTML = proposals.map(p => `<option value="${p.iata}">${p.label}</option>`).join('');

    const paxTypes = [...new Set(proposals.map(p => p.paxType))].sort();
    const paxSel = document.getElementById('filterPax');
    paxSel.innerHTML = paxTypes.map(t => `<option value="${t}" selected>${t}</option>`).join('');

    const leakSheet = rawSheets['Surface Leakage'] || [];
    const maxLeak = leakSheet.reduce((m, r) => Math.max(m, fixEuInt(r['Pax leakage'])), 0);
    const slider = document.getElementById('filterLeak');
    slider.max = maxLeak || 1000;
    slider.value = 0;
    document.getElementById('leakSliderVal').innerText = "0";

    const mapSel = document.getElementById('mapRouteSelect');
    mapSel.innerHTML = `<option value="ALL">All Proposed Routes (Sheet 1)</option>` +
        proposals.map(p => `<option value="${p.iata}">${p.label}</option>`).join('');
}

function resetFilters() {
    Array.from(document.getElementById('filterRoutes').options).forEach(o => o.selected = false);
    Array.from(document.getElementById('filterPax').options).forEach(o => o.selected = true);
    document.getElementById('filterLeak').value = 0;
    document.getElementById('leakSliderVal').innerText = "0";
    renderAll();
}

function getActiveProposals() {
    const selRoutes = Array.from(document.getElementById('filterRoutes').selectedOptions).map(o => o.value);
    const selPax = Array.from(document.getElementById('filterPax').selectedOptions).map(o => o.value);
    return proposals.filter(p =>
        (selRoutes.length === 0 || selRoutes.includes(p.iata)) &&
        (selPax.length === 0 || selPax.includes(p.paxType))
    );
}

function computeMatrix(activeProps) {
    const compSheet = (rawSheets['Route Competitors'] || []).filter(r => r['Routing'] && String(r['Routing']).trim() !== '');
    const choiceSheet = rawSheets['Airport Choice'] || [];
    const leakSheet = rawSheets['Surface Leakage'] || [];
    const connSheet = rawSheets['Weighted Connectivity'] || [];
    const slfSheet = rawSheets['Estimated Loadfactors%'] || [];

    const allDemand = proposals.map(p => {
        const rows = compSheet.filter(r => matchesIata(r['Routing'], new Set([p.iata])));
        return rows.reduce((s, r) => s + fixEuInt(r['PAX from catchment']), 0);
    });
    const maxDemandRef = Math.max(...allDemand, 1);

    return activeProps.map(p => {
        const iataSet = new Set([p.iata]);
        const sComp = compSheet.filter(r => matchesIata(r['Routing'], iataSet));
        const sChoice = choiceSheet.filter(r => matchesIata(r['Route'], iataSet));
        const sLeak = leakSheet.filter(r => matchesIata(r['Destination'], iataSet));
        const sSlf = slfSheet.filter(r => matchesIata(r['Route'], iataSet));

        const expAir = expandAirlines(p.airlines);
        let sConn = connSheet.filter(r => expAir.has(String(r['Airline'] || '').trim().toUpperCase()));
        if (sConn.length === 0) sConn = connSheet;

        const catchPax = sComp.reduce((s, r) => s + fixEuInt(r['PAX from catchment']), 0);
        const leakPax = sLeak.reduce((s, r) => s + fixEuInt(r['Pax leakage']), 0);
        const demandV = catchPax > 0 ? catchPax : leakPax;
        const demandSc = Math.min((demandV / maxDemandRef) * 100, 100);

        const pBus = sChoice.reduce((m, r) => Math.max(m, fixEuProb(r['Probability% Business'])), 0);
        const pNon = sChoice.reduce((m, r) => Math.max(m, fixEuProb(r['Probability% Non-Business'])), 0);
        const maxProb = p.paxType === 'Business' ? pBus : pNon;
        const altCapture = Math.max(0, 100 - maxProb);
        const headroomSc = Math.min(altCapture * 2.5, 100);

        const cDays = sConn.filter(r => String(r['Day outbound'] || '').trim() !== 'AverageDay');
        const trVals = cDays.map(r => parseFloat(r['Transfer Potential'])).filter(v => !isNaN(v));
        const avgTr = trVals.length ? trVals.reduce((a, b) => a + b, 0) / trVals.length : 0;

        // Peak day
        const dayMap = {};
        cDays.forEach(r => {
            const d = String(r['Day outbound'] || '');
            const v = parseFloat(r['Transfer Potential']);
            if (d && !isNaN(v)) {
                dayMap[d] = dayMap[d] || [];
                dayMap[d].push(v);
            }
        });
        let bestDay = "-";
        let bestDayAvg = -1;
        Object.entries(dayMap).forEach(([d, arr]) => {
            const avg = arr.reduce((a, b) => a + b, 0) / arr.length;
            if (avg > bestDayAvg) { bestDayAvg = avg; bestDay = d; }
        });

        const compFreq = sComp.reduce((s, r) => s + (parseFloat(r['Frequency per Week']) || 0), 0);
        const estPax = sSlf.reduce((s, r) => s + (parseFloat(r['All pax']) || 0), 0);
        const estSlf = sSlf.length ? sSlf.reduce((s, r) => s + (parseFloat(r['SLF %']) || 0), 0) / sSlf.length : 0;

        const score = Math.round(((0.45 * demandSc) + (0.35 * Math.min(avgTr, 100)) + (0.20 * headroomSc)) * 10) / 10;

        return {
            label: p.label,
            iata: p.iata,
            score,
            segment: p.paxType,
            catchmentPax: demandV,
            estPax: Math.round(estPax),
            estSlf: Math.round(estSlf * 10) / 10,
            transferPct: Math.round(avgTr * 10) / 10,
            compFreq: Math.round(compFreq),
            peakDay: bestDay,
            fleet: p.acft,
            carrier: p.airlines.join(', ') || '-',
            demandSc,
            headroomSc,
            maxProb
        };
    }).sort((a, b) => b.score - a.score);
}

function plotlyLayout(title, extra = {}) {
    const isDark = document.body.classList.contains('dark-mode');
    const is14 = document.getElementById('toggle14').checked;
    const textColor = isDark ? '#F1F5F9' : '#0F172A';
    const gridColor = isDark ? 'rgba(148,163,184,0.16)' : 'rgba(100,116,139,0.16)';
    return Object.assign({
        title: { text: title, font: { size: is14 ? 13 : 15, color: textColor } },
        paper_bgcolor: 'rgba(0,0,0,0)',
        plot_bgcolor: 'rgba(0,0,0,0)',
        height: getChartHeight(),
        font: { size: is14 ? 11 : 12, color: textColor },
        xaxis: { gridcolor: gridColor, zerolinecolor: gridColor },
        yaxis: { gridcolor: gridColor, zerolinecolor: gridColor },
        margin: { t: is14 ? 38 : 46, b: is14 ? 28 : 34, l: 42, r: 16 },
        legend: { orientation: 'h', yanchor: 'bottom', y: 1.01, xanchor: 'right', x: 1 }
    }, extra);
}

function buildTableHtml(columns, rows) {
    if (!rows || rows.length === 0) {
        return '<div style="padding:14px; color:var(--text-muted); font-size:0.82rem;">Geen records beschikbaar voor deze selectie.</div>';
    }
    const thead = '<thead><tr>' + columns.map(c => `<th>${c.label}</th>`).join('') + '</tr></thead>';
    const tbody = '<tbody>' + rows.map(r => {
        return '<tr>' + columns.map(c => {
            const val = r[c.key];
            if (c.render) return `<td>${c.render(val, r)}</td>`;
            return `<td>${val !== null && val !== undefined ? val : '-'}</td>`;
        }).join('') + '</tr>';
    }).join('') + '</tbody>';
    return `<table>${thead}${tbody}</table>`;
}

function renderAll() {
    const activeProps = getActiveProposals();
    matrixRows = computeMatrix(activeProps);

    // 1. Executive Matrix
    const execMetrics = document.getElementById('execMetrics');
    if (matrixRows.length === 0) {
        execMetrics.innerHTML = '<div class="metric-card"><div class="metric-label">Status</div><div class="metric-value">Geen routes</div></div>';
    } else {
        const top = matrixRows[0];
        const totCatch = matrixRows.reduce((s, r) => s + r.catchmentPax, 0);
        const totEst = matrixRows.reduce((s, r) => s + r.estPax, 0);
        const validSlf = matrixRows.filter(r => r.estSlf > 0);
        const avgSlf = validSlf.length ? (validSlf.reduce((s, r) => s + r.estSlf, 0) / validSlf.length).toFixed(1) : null;
        const avgTr = (matrixRows.reduce((s, r) => s + r.transferPct, 0) / matrixRows.length).toFixed(1);

        execMetrics.innerHTML = `
            <div class="metric-card"><div class="metric-label">Top-Ranked Proposal</div><div class="metric-value">${top.label}</div><div class="metric-delta">${top.score} / 100 pts</div></div>
            <div class="metric-card"><div class="metric-label">Total Catchment PAX</div><div class="metric-value">${totCatch.toLocaleString('nl-NL')}</div></div>
            <div class="metric-card"><div class="metric-label">${totEst > 0 ? 'Forecast PAX / Avg SLF%' : 'Mean Transfer Potential'}</div><div class="metric-value">${totEst > 0 ? totEst.toLocaleString('nl-NL') : avgTr + '%'}</div><div class="metric-delta">${avgSlf ? 'Gem. SLF: ' + avgSlf + '%' : ''}</div></div>
            <div class="metric-card"><div class="metric-label">Evaluated Proposals</div><div class="metric-value">${matrixRows.length}</div></div>
        `;

        const sortedAsc = [...matrixRows].reverse();
        Plotly.newPlot('chartRank', [{
            type: 'bar',
            orientation: 'h',
            x: sortedAsc.map(r => r.score),
            y: sortedAsc.map(r => r.label),
            text: sortedAsc.map(r => r.score.toFixed(1)),
            textposition: 'auto',
            marker: { color: sortedAsc.map(r => r.segment === 'Business' ? GRQ_ORANGE : GRQ_TEAL) }
        }], plotlyLayout('Route Ranking (Composite Potential Score)', { margin: { t: 38, b: 26, l: 135, r: 16 } }), { responsive: true });

        if (totEst > 0) {
            Plotly.newPlot('chartDemandCompare', [
                { type: 'bar', name: 'Catchment PAX', x: matrixRows.map(r => r.label), y: matrixRows.map(r => r.catchmentPax), marker: { color: GRQ_SLATE } },
                { type: 'bar', name: 'Est. Forecast PAX', x: matrixRows.map(r => r.label), y: matrixRows.map(r => r.estPax), marker: { color: GRQ_ORANGE } }
            ], plotlyLayout('Catchment PAX vs. Estimated Forecast PAX', { barmode: 'group' }), { responsive: true });
        } else {
            Plotly.newPlot('chartDemandCompare', [{
                type: 'scatter',
                mode: 'markers+text',
                x: matrixRows.map(r => r.catchmentPax),
                y: matrixRows.map(r => r.transferPct),
                text: matrixRows.map(r => r.label),
                textposition: 'top center',
                marker: { size: matrixRows.map(r => Math.max(14, r.score * 0.45)), color: GRQ_ORANGE }
            }], plotlyLayout('Catchment Demand vs. Transfer Connectivity'), { responsive: true });
        }
    }

    document.getElementById('tableMatrix').innerHTML = buildTableHtml([
        { key: 'label', label: 'Proposed Route' },
        { key: 'score', label: 'Potential Score', render: v => `<div class="score-bar-bg"><div class="score-bar-fill" style="width:${v}%"></div></div><strong>${v.toFixed(1)}</strong>` },
        { key: 'segment', label: 'Segment' },
        { key: 'catchmentPax', label: 'Catchment PAX', render: v => v.toLocaleString('nl-NL') },
        { key: 'estPax', label: 'Forecast PAX', render: v => v > 0 ? v.toLocaleString('nl-NL') : '-' },
        { key: 'estSlf', label: 'Est. SLF %', render: v => v > 0 ? v.toFixed(1) + '%' : '-' },
        { key: 'transferPct', label: 'Transfer %', render: v => v.toFixed(1) + '%' },
        { key: 'compFreq', label: 'Comp. Freq/wk' },
        { key: 'peakDay', label: 'Peak Day' },
        { key: 'fleet', label: 'Proposed Fleet' },
        { key: 'carrier', label: 'Carrier' }
    ], matrixRows);

    // Populate Deep-Dive dropdown
    const deepSel = document.getElementById('deepSelect');
    const prevDeep = deepSel.value;
    deepSel.innerHTML = matrixRows.map(r => `<option value="${r.iata}">${r.label}</option>`).join('');
    if (matrixRows.some(r => r.iata === prevDeep)) deepSel.value = prevDeep;
    renderDeepDive();

    renderSlfTab();
    renderProposalsTab(activeProps);
    renderChoiceTab(activeProps);
    renderCompMap();
    renderLeakage();
    renderConnTab(activeProps);
}

function renderDeepDive() {
    const iata = document.getElementById('deepSelect').value;
    const row = matrixRows.find(r => r.iata === iata);
    if (!row) return;

    document.getElementById('deepMetrics').innerHTML = `
        <div class="metric-card"><div class="metric-label">Composite Potential Score</div><div class="metric-value">${row.score} / 100</div></div>
        <div class="metric-card"><div class="metric-label">Catchment PAX</div><div class="metric-value">${row.catchmentPax.toLocaleString('nl-NL')}</div></div>
        <div class="metric-card"><div class="metric-label">${row.estPax > 0 ? 'Forecast PAX / SLF' : 'Transfer Potential'}</div><div class="metric-value">${row.estPax > 0 ? row.estPax.toLocaleString('nl-NL') : row.transferPct + '%'}</div><div class="metric-delta">${row.estSlf > 0 ? 'SLF: ' + row.estSlf + '%' : ''}</div></div>
        <div class="metric-card"><div class="metric-label">Competitor Frequency</div><div class="metric-value">${row.compFreq} flt/wk</div></div>
    `;

    document.getElementById('deepSignals').innerHTML = `
        <div class="signal-card"><div class="signal-label">Primary Segment</div><div class="signal-value">${row.segment}</div></div>
        <div class="signal-card"><div class="signal-label">Peak Connectivity Day</div><div class="signal-value">${row.peakDay}</div></div>
        <div class="signal-card"><div class="signal-label">Proposed Carrier</div><div class="signal-value">${row.carrier}</div></div>
        <div class="signal-card"><div class="signal-label">Proposed Aircraft</div><div class="signal-value">${row.fleet}</div></div>
    `;

    Plotly.newPlot('chartRadar', [{
        type: 'scatterpolar',
        r: [row.demandSc, row.transferPct, row.headroomSc, row.score, row.demandSc],
        theta: ['Catchment Demand', 'Transfer Connectivity', 'Market Headroom', 'Composite Score', 'Catchment Demand'],
        fill: 'toself',
        line: { color: GRQ_ORANGE },
        fillcolor: 'rgba(243, 112, 33, 0.25)'
    }], plotlyLayout(`Multi-Dimensional Profile: ${row.label}`, {
        polar: { radialaxis: { visible: true, range: [0, 100] } },
        showlegend: false
    }), { responsive: true });

    const connSheet = rawSheets['Weighted Connectivity'] || [];
    const prop = proposals.find(p => p.iata === iata);
    const expAir = expandAirlines(prop ? prop.airlines : []);
    let sConn = connSheet.filter(r => expAir.has(String(r['Airline'] || '').trim().toUpperCase()));
    if (sConn.length === 0) sConn = connSheet;
    const cDays = sConn.filter(r => String(r['Day outbound'] || '').trim() !== 'AverageDay');

    const dayOrder = ['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'];
    const seriesNames = [...new Set(cDays.map(r => `${r['Airline']} (${String(r['Fleet '] || r['Fleet'] || '').trim()})`))];
    const traces = seriesNames.map((sName, idx) => {
        const sub = cDays.filter(r => `${r['Airline']} (${String(r['Fleet '] || r['Fleet'] || '').trim()})` === sName);
        return {
            type: 'bar',
            name: sName,
            x: dayOrder,
            y: dayOrder.map(d => {
                const hit = sub.find(r => String(r['Day outbound']).trim() === d);
                return hit ? parseFloat(hit['Transfer Potential']) : 0;
            }),
            marker: { color: GRQ_PALETTE[idx % GRQ_PALETTE.length] }
        };
    });
    Plotly.newPlot('chartDeepDays', traces, plotlyLayout(`Weekly Connectivity Schedule (${row.label})`, { barmode: 'group' }), { responsive: true });
}

function renderSlfTab() {
    const activeIatas = new Set(getActiveProposals().map(p => p.iata));
    const slfSheet = (rawSheets['Estimated Loadfactors%'] || []).filter(r => matchesIata(r['Route'], activeIatas));

    const totAll = slfSheet.reduce((s, r) => s + (parseFloat(r['All pax']) || 0), 0);
    const totLocal = slfSheet.reduce((s, r) => s + (parseFloat(r['Local pax']) || 0), 0);
    const totTrans = slfSheet.reduce((s, r) => s + (parseFloat(r['Transfer pax']) || 0), 0);
    const totCap = slfSheet.reduce((s, r) => s + (parseFloat(r['Capacity']) || 0), 0);
    const wSlf = totCap > 0 ? (totAll / totCap * 100).toFixed(1) : '0.0';

    document.getElementById('slfMetrics').innerHTML = `
        <div class="metric-card"><div class="metric-label">Total Forecast PAX</div><div class="metric-value">${Math.round(totAll).toLocaleString('nl-NL')}</div></div>
        <div class="metric-card"><div class="metric-label">Local vs. Transfer PAX</div><div class="metric-value">${Math.round(totLocal).toLocaleString('nl-NL')} / ${Math.round(totTrans).toLocaleString('nl-NL')}</div></div>
        <div class="metric-card"><div class="metric-label">Total Seat Capacity</div><div class="metric-value">${Math.round(totCap).toLocaleString('nl-NL')}</div></div>
        <div class="metric-card"><div class="metric-label">Weighted Seat Loadfactor</div><div class="metric-value">${wSlf}%</div></div>
    `;

    Plotly.newPlot('chartSlfSplit', [
        { type: 'bar', name: 'Local PAX', x: slfSheet.map(r => r['Route']), y: slfSheet.map(r => parseFloat(r['Local pax']) || 0), marker: { color: GRQ_ORANGE } },
        { type: 'bar', name: 'Transfer PAX', x: slfSheet.map(r => r['Route']), y: slfSheet.map(r => parseFloat(r['Transfer pax']) || 0), marker: { color: GRQ_TEAL } }
    ], plotlyLayout('Forecast PAX Breakdown (Local vs. Transfer)', { barmode: 'stack' }), { responsive: true });

    Plotly.newPlot('chartSlfPct', [{
        type: 'bar',
        x: slfSheet.map(r => r['Route']),
        y: slfSheet.map(r => parseFloat(r['SLF %']) || 0),
        text: slfSheet.map(r => (parseFloat(r['SLF %']) || 0).toFixed(1) + '%'),
        textposition: 'auto',
        marker: { color: GRQ_PALETTE }
    }], plotlyLayout('Estimated Seat Loadfactor (SLF %) per Route'), { responsive: true });

    document.getElementById('tableSlf').innerHTML = buildTableHtml([
        { key: 'Route', label: 'Route' },
        { key: 'Airline', label: 'Airline' },
        { key: 'Aircrafts', label: 'Aircraft' },
        { key: 'All pax', label: 'All PAX', render: v => Number(v).toLocaleString('nl-NL') },
        { key: 'Local pax', label: 'Local PAX', render: v => Number(v).toLocaleString('nl-NL') },
        { key: 'Transfer pax', label: 'Transfer PAX', render: v => Number(v).toLocaleString('nl-NL') },
        { key: 'Pax / flight', label: 'PAX / Flight' },
        { key: 'Flights', label: 'Flights' },
        { key: 'Capacity', label: 'Capacity', render: v => Number(v).toLocaleString('nl-NL') },
        { key: 'SLF %', label: 'SLF %', render: v => `<strong>${Number(v).toFixed(1)}%</strong>` }
    ], slfSheet);
}

function renderProposalsTab(activeProps) {
    const activeIatas = new Set(activeProps.map(p => p.iata));
    const propSheet = (rawSheets['Proposal Investigation'] || []).filter(r => activeIatas.has(String(r['Arrival'] || '').trim().toUpperCase()));
    const busCount = propSheet.filter(r => r['PAX Type'] === 'Business').length;
    const nonBusCount = propSheet.filter(r => r['PAX Type'] === 'Non-Business').length;

    document.getElementById('propMetrics').innerHTML = `
        <div class="metric-card"><div class="metric-label">Total Proposed Routes</div><div class="metric-value">${propSheet.length}</div></div>
        <div class="metric-card"><div class="metric-label">Business-Oriented Routes</div><div class="metric-value">${busCount}</div></div>
        <div class="metric-card"><div class="metric-label">Leisure / Non-Business Routes</div><div class="metric-value">${nonBusCount}</div></div>
    `;
    const cols = propSheet.length ? Object.keys(propSheet[0]).map(k => ({ key: k, label: k })) : [];
    document.getElementById('tableProp').innerHTML = buildTableHtml(cols, propSheet);
}

function renderChoiceTab(activeProps) {
    const activeIatas = new Set(activeProps.map(p => p.iata));
    const choiceSheet = (rawSheets['Airport Choice'] || []).filter(r => matchesIata(r['Route'], activeIatas));

    Plotly.newPlot('chartChoiceBus', [{
        type: 'bar',
        x: choiceSheet.map(r => r['Route']),
        y: choiceSheet.map(r => fixEuProb(r['Probability% Business'])),
        marker: { color: GRQ_ORANGE }
    }], plotlyLayout('Business Choice Probability (%)'), { responsive: true });

    Plotly.newPlot('chartChoiceNonBus', [{
        type: 'bar',
        x: choiceSheet.map(r => r['Route']),
        y: choiceSheet.map(r => fixEuProb(r['Probability% Non-Business'])),
        marker: { color: GRQ_TEAL }
    }], plotlyLayout('Non-Business Choice Probability (%)'), { responsive: true });

    document.getElementById('tableChoice').innerHTML = buildTableHtml([
        { key: 'Route', label: 'Route' },
        { key: 'Probability% Business', label: 'Prob. Business %', render: v => fixEuProb(v).toFixed(2) + '%' },
        { key: 'Probability% Non-Business', label: 'Prob. Non-Business %', render: v => fixEuProb(v).toFixed(2) + '%' },
        { key: 'Origin Zone', label: 'Origin Zone' },
        { key: 'Trip Purpose', label: 'Trip Purpose' }
    ], choiceSheet);
}

function renderCompMap() {
    const compSheet = (rawSheets['Route Competitors'] || []).filter(r => r['Routing'] && String(r['Routing']).trim() !== '');
    const mapChoice = document.getElementById('mapRouteSelect').value;
    const mapHeight = parseInt(document.getElementById('mapHeightSelect').value, 10) || 420;
    const activeIatas = mapChoice === 'ALL' ? new Set(getActiveProposals().map(p => p.iata)) : new Set([mapChoice]);
    const filtered = compSheet.filter(r => matchesIata(r['Routing'], activeIatas));

    const origins = new Set();
    let totFreq = 0;
    let totPax = 0;
    const compOrigins = {};
    const targetDests = {};
    const lines = [];
    const grq = AIRPORT_COORDS['GRQ'];

    filtered.forEach(r => {
        const [orig, dest] = parseRoutingEndpoints(r['Routing']);
        const pax = fixEuInt(r['PAX from catchment']);
        const freq = parseFloat(r['Frequency per Week']) || 0;
        totFreq += freq;
        totPax += pax;
        if (orig && orig !== 'GRQ') origins.add(orig);

        const oC = AIRPORT_COORDS[orig];
        const dC = AIRPORT_COORDS[dest] || (mapChoice !== 'ALL' ? AIRPORT_COORDS[mapChoice] : null);

        if (oC && oC[2] !== grq[2]) {
            if (!compOrigins[oC[2]]) compOrigins[oC[2]] = { name: oC[2], lat: oC[0], lon: oC[1], pax: 0 };
            compOrigins[oC[2]].pax += Math.max(pax, 5);
        }
        if (dC) {
            if (!targetDests[dC[2]]) targetDests[dC[2]] = { name: dC[2], lat: dC[0], lon: dC[1] };
        }
        if (oC && dC && oC[2] !== grq[2] && oC[2] !== dC[2]) {
            lines.push({
                type: 'scattergeo',
                lon: [oC[1], dC[1]],
                lat: [oC[0], dC[0]],
                mode: 'lines',
                line: { width: 1.5, color: 'rgba(13, 148, 136, 0.45)' },
                hoverinfo: 'text',
                text: `${r['Routing']} | ${freq} flt/wk | ${pax.toLocaleString('nl-NL')} PAX`,
                showlegend: false
            });
        }
    });

    document.getElementById('mapMetrics').innerHTML = `
        <div class="metric-card"><div class="metric-label">Competing Departure Airports</div><div class="metric-value">${origins.size}</div></div>
        <div class="metric-card"><div class="metric-label">Aggregate Competitor Frequency</div><div class="metric-value">${Math.round(totFreq)} flt/wk</div></div>
        <div class="metric-card"><div class="metric-label">Catchment PAX Leakage</div><div class="metric-value">${totPax.toLocaleString('nl-NL')}</div></div>
    `;

    const grqLinks = Object.values(targetDests).map(d => ({
        type: 'scattergeo',
        lon: [grq[1], d.lon],
        lat: [grq[0], d.lat],
        mode: 'lines',
        line: { width: 2.3, color: 'rgba(243, 112, 33, 0.90)', dash: 'dash' },
        hoverinfo: 'text',
        text: `Proposed GRQ Link: GRQ → ${d.name}`,
        showlegend: false
    }));

    const oVals = Object.values(compOrigins);
    const maxOPax = Math.max(...oVals.map(o => o.pax), 1);
    const dVals = Object.values(targetDests);

    const traces = [
        ...lines,
        ...grqLinks,
        {
            type: 'scattergeo',
            lon: [grq[1]],
            lat: [grq[0]],
            text: [grq[2]],
            mode: 'markers+text',
            textposition: 'top center',
            name: 'GRQ Hub',
            marker: { size: 15, color: GRQ_ORANGE, symbol: 'star' }
        },
        {
            type: 'scattergeo',
            lon: oVals.map(o => o.lon),
            lat: oVals.map(o => o.lat),
            text: oVals.map(o => o.name),
            mode: 'markers+text',
            textposition: 'bottom center',
            name: 'Competing Airport',
            marker: { size: oVals.map(o => Math.max(10, Math.min(28, (o.pax / maxOPax) * 28))), color: GRQ_TEAL }
        },
        {
            type: 'scattergeo',
            lon: dVals.map(d => d.lon),
            lat: dVals.map(d => d.lat),
            text: dVals.map(d => d.name),
            mode: 'markers+text',
            textposition: 'top center',
            name: 'Target Destination',
            marker: { size: 14, color: '#F59E0B', symbol: 'diamond' }
        }
    ];

    const isDark = document.body.classList.contains('dark-mode');
    Plotly.newPlot('chartGeoMap', traces, {
        title: { text: 'Competitive Catchment & Route Network', font: { size: 14, color: isDark ? '#F1F5F9' : '#0F172A' } },
        paper_bgcolor: 'rgba(0,0,0,0)',
        geo: {
            scope: 'europe',
            resolution: 50,
            showcountries: true,
            countrycolor: 'rgba(128,128,128,0.45)',
            showland: true,
            landcolor: 'rgba(128,128,128,0.12)',
            bgcolor: 'rgba(0,0,0,0)',
            center: { lat: 47.5, lon: 6.5 },
            projection: { scale: 2.8 }
        },
        height: mapHeight,
        margin: { t: 38, b: 8, l: 0, r: 0 },
        legend: { orientation: 'h', yanchor: 'bottom', y: 1.01, xanchor: 'right', x: 1, font: { color: isDark ? '#F1F5F9' : '#0F172A' } }
    }, { responsive: true, scrollZoom: true });

    const top20 = filtered.slice(0, 20);
    Plotly.newPlot('chartCompFreq', [{
        type: 'bar',
        x: top20.map(r => r['Routing']),
        y: top20.map(r => parseFloat(r['Frequency per Week']) || 0),
        marker: { color: GRQ_TEAL }
    }], plotlyLayout('Weekly Competitor Frequency (Top 20)'), { responsive: true });

    Plotly.newPlot('chartCompPax', [{
        type: 'bar',
        x: top20.map(r => r['Routing']),
        y: top20.map(r => fixEuInt(r['PAX from catchment'])),
        marker: { color: GRQ_ORANGE }
    }], plotlyLayout('GRQ Catchment PAX by Routing (Top 20)'), { responsive: true });

    document.getElementById('tableComp').innerHTML = buildTableHtml([
        { key: 'Routing', label: 'Routing' },
        { key: 'Operating Days per Week', label: 'Days/Wk' },
        { key: 'Frequency per Week', label: 'Freq/Wk' },
        { key: 'Average Distance (KM)', label: 'Dist (KM)' },
        { key: 'Travelime (HH:MM)', label: 'Travel Time' },
        { key: 'PAX from catchment', label: 'Catchment PAX', render: v => fixEuInt(v).toLocaleString('nl-NL') },
        { key: 'Share % Business', label: 'Bus %' },
        { key: 'Share % Non-business', label: 'Non-Bus %' },
        { key: 'Catchment', label: 'Catchment' }
    ], filtered);
}

function renderLeakage() {
    const leakSheet = rawSheets['Surface Leakage'] || [];
    const showAll = document.getElementById('chkAllLeak').checked;
    const minLeak = parseInt(document.getElementById('filterLeak').value, 10) || 0;
    const activeIatas = new Set(getActiveProposals().map(p => p.iata));

    const filtered = leakSheet
        .map(r => Object.assign({}, r, { _leak: fixEuInt(r['Pax leakage']) }))
        .filter(r => r._leak >= minLeak && (showAll || activeIatas.has(String(r['Destination'] || '').trim().toUpperCase())))
        .sort((a, b) => b._leak - a._leak);

    const top20 = filtered.slice(0, 20);
    Plotly.newPlot('chartLeak', [{
        type: 'bar',
        x: top20.map(r => r['Destination']),
        y: top20.map(r => r._leak),
        text: top20.map(r => r._leak.toLocaleString('nl-NL')),
        textposition: 'auto',
        marker: { color: GRQ_ORANGE }
    }], plotlyLayout('Top Destinations by Passenger Leakage'), { responsive: true });

    document.getElementById('tableLeak').innerHTML = buildTableHtml([
        { key: 'Airport', label: 'Airport' },
        { key: 'Destination', label: 'Destination' },
        { key: 'Catchment ID', label: 'Catchment ID' },
        { key: 'Region', label: 'Region' },
        { key: 'PAX from catchment', label: 'Catchment PAX' },
        { key: '_leak', label: 'Pax Leakage', render: v => v.toLocaleString('nl-NL') }
    ], filtered);
}

function renderConnTab(activeProps) {
    const connSheet = rawSheets['Weighted Connectivity'] || [];
    const selRoutes = Array.from(document.getElementById('filterRoutes').selectedOptions).map(o => o.value);
    const expAir = expandAirlines(activeProps.flatMap(p => p.airlines));
    const filtered = (selRoutes.length > 0 && expAir.size > 0)
        ? connSheet.filter(r => expAir.has(String(r['Airline'] || '').trim().toUpperCase()))
        : connSheet;

    const cDays = filtered.filter(r => String(r['Day outbound'] || '').trim() !== 'AverageDay');
    const dayOrder = ['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'];
    const seriesNames = [...new Set(cDays.map(r => `${r['Airline']} (${String(r['Fleet '] || r['Fleet'] || '').trim()})`))];

    const traces = seriesNames.map((sName, idx) => {
        const sub = cDays.filter(r => `${r['Airline']} (${String(r['Fleet '] || r['Fleet'] || '').trim()})` === sName);
        return {
            type: 'scatter',
            mode: 'lines+markers',
            name: sName,
            x: dayOrder,
            y: dayOrder.map(d => {
                const hit = sub.find(r => String(r['Day outbound']).trim() === d);
                return hit ? parseFloat(hit['Transfer Potential']) : null;
            }),
            line: { color: GRQ_PALETTE[idx % GRQ_PALETTE.length], width: 2.5 }
        };
    });
    Plotly.newPlot('chartConnLine', traces, plotlyLayout('Transfer Potential (%) by Day of Week'), { responsive: true });

    const fleetMap = {};
    filtered.forEach(r => {
        const f = String(r['Fleet '] || r['Fleet'] || '').trim();
        if (f) fleetMap[f] = (fleetMap[f] || 0) + 1;
    });
    Plotly.newPlot('chartFleetPie', [{
        type: 'pie',
        labels: Object.keys(fleetMap),
        values: Object.values(fleetMap),
        hole: 0.45,
        marker: { colors: GRQ_PALETTE }
    }], plotlyLayout('Fleet Allocation Mix'), { responsive: true });

    const cols = filtered.length ? Object.keys(filtered[0]).map(k => ({ key: k, label: k })) : [];
    document.getElementById('tableConn').innerHTML = buildTableHtml(cols, filtered);
}

function handleFileUpload(event) {
    const files = Array.from(event.target.files);
    if (!files.length) return;
    const newSheets = {};
    let pending = files.length;

    files.forEach(file => {
        const reader = new FileReader();
        reader.onload = function(e) {
            const data = new Uint8Array(e.target.result);
            const workbook = XLSX.read(data, { type: 'array' });
            workbook.SheetNames.forEach(sheetName => {
                const rows = XLSX.utils.sheet_to_json(workbook.Sheets[sheetName], { defval: null });
                if (rows.length > 0) {
                    const trimmed = rows.map(r => {
                        const out = {};
                        Object.keys(r).forEach(k => { out[k.trim()] = r[k]; });
                        return out;
                    });
                    newSheets[sheetName] = trimmed;
                }
            });
            pending--;
            if (pending === 0) {
                rawSheets = newSheets;
                document.getElementById('loadedFileLabel').innerText = 'Geladen: ' + files.map(f => f.name).join(', ');
                initFilters();
                renderAll();
            }
        };
        reader.readAsArrayBuffer(file);
    });
}

// Initialize on load
window.addEventListener('DOMContentLoaded', () => {
    initFilters();
    renderAll();
});
</script>
</body>
</html>
