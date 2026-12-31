import sys
import json

# We will generate the complete modern, interactive, beautiful HTML file
# with language switcher (C, Go, Rust), 12 scenarios (including 4 brand new evaluation programs),
# and an interactive Evaluation Quiz Layer with:
# - Question prompt
# - Student line number selector (click code or dropdown)
# - Student hardware component checkboxes (Registers, ALU, L1/L2, L3/RAM, SSD/Disk, Console/Net)
# - "Check Answer" button
# - Instant evaluation score, feedback, hints, hardware walkthrough, and optimization suggestion!

html_content = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Interactive Performance Profiling Lab &amp; Hardware Visualizer (C, Go, Rust)</title>
<style>
  :root {
    --bg: #f1f5f9;
    --surface: #ffffff;
    --surface-2: #f8fafc;
    --text: #0f172a;
    --muted: #475569;
    --border: #cbd5e1;
    --border-soft: #e2e8f0;
    --accent: #2563eb;
    --accent-soft: #dbeafe;
    --code-bg: #f8fafc;
    --code-text: #1e293b;
    --code-ln: #94a3b8;
    --c-color: #0284c7;
    --go-color: #0d9488;
    --rust-color: #ea580c;
    --cpu: #2563eb;
    --mem: #7c3aed;
    --disk: #ea580c;
    --io: #059669;
    --hot-0: transparent;
    --hot-1: rgba(59, 130, 246, 0.14);
    --hot-2: rgba(245, 158, 11, 0.22);
    --hot-3: rgba(239, 68, 68, 0.26);
    --pcb-bg: #e2ece7;
    --pcb-stroke: #64748b;
    --chip-bg: #ffffff;
    --chip-stroke: #475569;
    --bus-idle: #94a3b8;
    --shadow: 0 2px 8px rgba(15, 23, 42, 0.06);
    --eval-card: #f0fdf4;
    --eval-border: #86efac;
  }
  [data-theme="dark"] {
    --bg: #0b1120;
    --surface: #111827;
    --surface-2: #1e293b;
    --text: #f1f5f9;
    --muted: #94a3b8;
    --border: #334155;
    --border-soft: #1e293b;
    --accent: #60a5fa;
    --accent-soft: #1e3a8a;
    --code-bg: #0f172a;
    --code-text: #e2e8f0;
    --code-ln: #64748b;
    --hot-1: rgba(59, 130, 246, 0.22);
    --hot-2: rgba(245, 158, 11, 0.28);
    --hot-3: rgba(239, 68, 68, 0.34);
    --pcb-bg: #0f241d;
    --pcb-stroke: #475569;
    --chip-bg: #1e293b;
    --chip-stroke: #64748b;
    --bus-idle: #334155;
    --shadow: 0 2px 12px rgba(0, 0, 0, 0.45);
    --eval-card: #062e1a;
    --eval-border: #166534;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.5;
    font-size: 14.5px;
  }
  .topbar {
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    padding: 12px 20px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    position: sticky;
    top: 0;
    z-index: 20;
    box-shadow: var(--shadow);
  }
  .brand { display: flex; flex-direction: column; }
  .brand h1 { margin: 0; font-size: 1.18rem; letter-spacing: -0.02em; display: flex; align-items: center; gap: 8px; }
  .brand span { font-size: 0.78rem; color: var(--muted); }
  .top-actions { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }

  .lang-selector {
    display: flex;
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 8px;
    overflow: hidden;
  }
  .lang-btn {
    border: none;
    background: transparent;
    padding: 6px 12px;
    font-size: 0.82rem;
    font-weight: 700;
    color: var(--muted);
    cursor: pointer;
    transition: all 0.15s;
  }
  .lang-btn:hover { color: var(--text); }
  .lang-btn.active.c { background: var(--c-color); color: #fff; }
  .lang-btn.active.go { background: var(--go-color); color: #fff; }
  .lang-btn.active.rust { background: var(--rust-color); color: #fff; }

  .eval-mode-toggle {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 6px 12px;
    border-radius: 8px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    font-size: 0.82rem;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.2s;
  }
  .eval-mode-toggle.active {
    background: #16a34a;
    color: #fff;
    border-color: #15803d;
  }

  .tabs-wrapper {
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    padding: 8px 20px 0;
  }
  .tabs-label {
    font-size: 0.75rem;
    text-transform: uppercase;
    font-weight: 800;
    letter-spacing: 0.05em;
    color: var(--muted);
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .tabs {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    max-width: 1480px;
    margin: 0 auto;
  }
  .tab {
    padding: 8px 14px;
    border-radius: 8px 8px 0 0;
    border: 1px solid var(--border);
    border-bottom: 2px solid transparent;
    background: var(--surface-2);
    color: var(--muted);
    font-weight: 650;
    font-size: 0.84rem;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 8px;
    position: relative;
    transition: all 0.15s ease;
  }
  .tab:hover:not(.active) {
    background: var(--surface);
    color: var(--text);
  }
  .tab.active {
    background: var(--surface) !important;
    color: var(--accent) !important;
    font-weight: 800 !important;
    border-top: 3px solid var(--accent) !important;
    border-left: 1px solid var(--border) !important;
    border-right: 1px solid var(--border) !important;
    border-bottom: 2px solid var(--surface) !important;
    box-shadow: 0 -2px 6px rgba(37, 99, 235, 0.12), inset 0 2px 0 var(--accent);
    margin-bottom: -1px;
    z-index: 10;
  }
  [data-theme="dark"] .tab.active {
    box-shadow: 0 -2px 10px rgba(96, 165, 250, 0.2), inset 0 2px 0 var(--accent);
  }
  .tab.eval-tab {
    border-color: #86efac;
  }
  .tab.eval-tab.active {
    border-top-color: #16a34a !important;
    color: #16a34a !important;
    box-shadow: 0 -2px 6px rgba(22, 163, 74, 0.15), inset 0 2px 0 #16a34a;
  }
  .dot { width: 9px; height: 9px; border-radius: 999px; display: inline-block; }

  .container {
    max-width: 1480px;
    margin: 0 auto;
    padding: 16px 20px 32px;
  }
  .panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    box-shadow: var(--shadow);
    padding: 16px;
  }
  .controls-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 12px;
    border-bottom: 1px solid var(--border-soft);
    margin-bottom: 14px;
  }
  .btn-group { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
  button.btn {
    padding: 7px 12px;
    border-radius: 8px;
    border: 1px solid var(--border);
    background: var(--surface-2);
    color: var(--text);
    font-size: 0.82rem;
    font-weight: 650;
    cursor: pointer;
    transition: all 0.15s;
  }
  button.btn:hover:not(:disabled) { border-color: var(--accent); color: var(--accent); }
  button.btn:disabled { opacity: 0.45; cursor: not-allowed; }
  button.btn.primary {
    background: var(--accent);
    color: #fff;
    border-color: var(--accent);
  }
  button.btn.primary:hover:not(:disabled) { filter: brightness(1.08); color: #fff; }
  button.btn.toggle-on {
    background: var(--accent-soft);
    border-color: var(--accent);
    color: var(--accent);
  }
  .speed-wrap { display: flex; align-items: center; gap: 6px; font-size: 0.78rem; color: var(--muted); }

  /* Quiz Mode hides tutorial-only debugger controls, spoilers, and bottom scale */
  body.quiz-mode .controls-bar,
  body.quiz-mode .stack-box,
  body.quiz-mode .explain-card,
  body.quiz-mode .meters,
  body.quiz-mode .summary-strip,
  body.quiz-mode .scale-card {
    display: none !important;
  }

  /* Ranked Line Checkboxes in Quiz Mode */
  .quiz-rank-cell {
    display: none;
    align-items: center;
    justify-content: center;
  }
  body.quiz-mode .code-line {
    grid-template-columns: 34px 32px 1fr 76px 54px;
  }
  body.quiz-mode .quiz-rank-cell {
    display: flex;
  }
  .rank-box {
    width: 22px;
    height: 22px;
    border-radius: 6px;
    border: 2px solid var(--border);
    background: var(--surface);
    color: var(--text-muted);
    font-size: 0.75rem;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.15s;
  }
  .code-line:hover .rank-box {
    border-color: var(--accent);
  }
  .rank-box.ranked {
    background: #16a34a;
    border-color: #15803d;
    color: #fff;
    box-shadow: 0 1px 4px rgba(22, 163, 74, 0.35);
  }
  .rank-box.rank-1 {
    background: #dc2626;
    border-color: #b91c1c;
    box-shadow: 0 1px 4px rgba(220, 38, 38, 0.35);
  }
  .rank-box.rank-2 {
    background: #d97706;
    border-color: #b45309;
    box-shadow: 0 1px 4px rgba(217, 119, 6, 0.35);
  }
  .rank-summary-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    align-items: center;
    min-height: 32px;
  }
  .rank-pill {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 3px 9px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
    background: var(--surface-2);
    border: 1px solid var(--border);
  }
  .rank-pill.r1 { border-color: #dc2626; color: #dc2626; }
  .rank-pill.r2 { border-color: #d97706; color: #d97706; }
  .rank-pill.r3 { border-color: #16a34a; color: #16a34a; }

  /* Interactive Evaluation Quiz Layer Banner */
  .eval-layer-banner {
    display: none;
    background: var(--eval-card);
    border: 2px solid var(--eval-border);
    border-radius: 10px;
    padding: 14px 18px;
    margin-bottom: 16px;
    box-shadow: var(--shadow);
  }
  .eval-layer-banner.visible { display: block; }
  .eval-title {
    font-size: 1rem;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 8px;
  }
  .eval-desc { font-size: 0.88rem; margin-bottom: 12px; }
  .eval-inputs {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
    align-items: flex-start;
    background: var(--surface);
    padding: 12px 14px;
    border-radius: 8px;
    border: 1px solid var(--border);
  }
  .eval-group { display: flex; flex-direction: column; gap: 6px; min-width: 170px; }
  .eval-group label { font-size: 0.78rem; font-weight: 700; text-transform: uppercase; color: var(--muted); }
  .eval-group select, .eval-group input {
    padding: 6px 10px;
    border-radius: 6px;
    border: 1px solid var(--border);
    background: var(--surface-2);
    color: var(--text);
    font-size: 0.88rem;
  }
  .hw-checkboxes {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));
    gap: 6px;
    flex: 1;
  }
  .hw-check-label {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 0.8rem;
    cursor: pointer;
    background: var(--surface-2);
    padding: 4px 8px;
    border-radius: 6px;
    border: 1px solid var(--border-soft);
  }
  .hw-check-label:hover { border-color: var(--accent); }
  .eval-result-box {
    margin-top: 12px;
    padding: 12px 14px;
    border-radius: 8px;
    display: none;
    font-size: 0.88rem;
  }
  .eval-result-box.correct {
    display: block;
    background: #ecfdf5;
    border: 1px solid #6ee7b7;
    color: #065f46;
  }
  [data-theme="dark"] .eval-result-box.correct {
    background: #064e3b;
    border-color: #059669;
    color: #a7f3d0;
  }
  .eval-result-box.incorrect {
    display: block;
    background: #fef2f2;
    border: 1px solid #fca5a5;
    color: #991b1b;
  }
  [data-theme="dark"] .eval-result-box.incorrect {
    background: #7f1d1d;
    border-color: #dc2626;
    color: #fecaca;
  }

  .workspace {
    display: grid;
    grid-template-columns: minmax(340px, 1.05fr) minmax(360px, 1.15fr);
    gap: 16px;
    align-items: start;
  }
  .subpanel {
    background: var(--surface-2);
    border: 1px solid var(--border-soft);
    border-radius: 10px;
    overflow: hidden;
  }
  .subhead {
    padding: 8px 12px;
    border-bottom: 1px solid var(--border-soft);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    font-size: 0.8rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--muted);
    background: var(--surface);
  }
  .code-view {
    background: var(--code-bg);
    color: var(--code-text);
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.82rem;
    line-height: 1.55;
    overflow-x: auto;
    padding: 6px 0;
    outline: none;
  }
  .code-view:focus {
    box-shadow: inset 0 0 0 2px var(--accent);
  }
  .code-line {
    display: grid;
    grid-template-columns: 32px 1fr 76px 54px;
    gap: 8px;
    padding: 2px 10px;
    cursor: pointer;
    border-left: 3px solid transparent;
    align-items: center;
    transition: background 0.15s;
  }
  .code-line:hover { filter: brightness(0.96); }
  [data-theme="dark"] .code-line:hover { filter: brightness(1.15); }
  .code-line.current {
    border-left-color: var(--accent);
    outline: 1px solid var(--accent);
    outline-offset: -1px;
    font-weight: 600;
  }
  .code-line.quiz-target {
    border-left-color: #16a34a !important;
    background: rgba(34, 197, 94, 0.15) !important;
  }
  .ln { color: var(--code-ln); text-align: right; user-select: none; }
  .src { white-space: pre; overflow: hidden; text-overflow: ellipsis; }
  .time-pill {
    font-size: 0.72rem;
    text-align: right;
    color: var(--muted);
    font-variant-numeric: tabular-nums;
  }
  .heat-bar {
    height: 6px;
    background: var(--border-soft);
    border-radius: 999px;
    overflow: hidden;
  }
  .heat-fill { height: 100%; border-radius: 999px; }
  .hm-0 { background: var(--hot-0); }
  .hm-1 { background: var(--hot-1); }
  .hm-2 { background: var(--hot-2); }
  .hm-3 { background: var(--hot-3); }

  /* Call stack & step info */
  .stack-box {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    align-items: center;
    padding: 8px 12px;
    border-top: 1px solid var(--border-soft);
    font-size: 0.78rem;
    background: var(--surface);
  }
  .frame {
    padding: 2px 8px;
    border-radius: 6px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    font-family: ui-monospace, monospace;
  }
  .frame.top { background: var(--accent-soft); border-color: var(--accent); color: var(--accent); font-weight: 700; }

  .explain-card {
    margin-top: 12px;
    padding: 12px 14px;
    border-radius: 10px;
    border: 1px solid var(--border);
    background: var(--surface);
  }
  .explain-title { font-weight: 800; font-size: 0.92rem; margin-bottom: 4px; display: flex; justify-content: space-between; gap: 8px; flex-wrap: wrap; }
  .opt-box {
    margin-top: 8px;
    padding: 8px 10px;
    border-left: 3px solid var(--io);
    background: var(--surface-2);
    border-radius: 0 6px 6px 0;
    font-size: 0.84rem;
  }

  /* Motherboard SVG */
  .mb-wrap { padding: 10px; background: var(--surface-2); }
  svg#motherboard { width: 100%; height: auto; display: block; }
  .hw-box {
    fill: var(--chip-bg);
    stroke: var(--chip-stroke);
    stroke-width: 1.5;
    cursor: pointer;
    transition: fill 0.2s, stroke 0.2s, filter 0.2s;
  }
  .hw-box.active-cpu { stroke: var(--cpu); stroke-width: 3; fill: rgba(37, 99, 235, 0.2); }
  .hw-box.active-mem { stroke: var(--mem); stroke-width: 3; fill: rgba(124, 58, 237, 0.2); }
  .hw-box.active-disk { stroke: var(--disk); stroke-width: 3; fill: rgba(234, 88, 12, 0.22); }
  .hw-box.active-io { stroke: var(--io); stroke-width: 3; fill: rgba(5, 150, 105, 0.22); }
  .hw-label {
    fill: var(--text);
    font-size: 11px;
    font-weight: 700;
    pointer-events: none;
    text-anchor: middle;
  }
  .hw-sub {
    fill: var(--muted);
    font-size: 9px;
    pointer-events: none;
    text-anchor: middle;
  }
  .bus {
    fill: none;
    stroke: var(--bus-idle);
    stroke-width: 3.5;
    stroke-linecap: round;
    transition: stroke 0.2s;
  }
  .bus.active-cpu { stroke: var(--cpu); stroke-dasharray: 8 6; animation: flow 0.7s linear infinite; }
  .bus.active-mem { stroke: var(--mem); stroke-dasharray: 8 6; animation: flow 0.7s linear infinite; }
  .bus.active-disk { stroke: var(--disk); stroke-dasharray: 8 6; animation: flow 0.9s linear infinite; }
  .bus.active-io { stroke: var(--io); stroke-dasharray: 8 6; animation: flow 0.9s linear infinite; }
  @keyframes flow { to { stroke-dashoffset: -28; } }

  .hw-tooltip {
    padding: 8px 12px;
    border-top: 1px solid var(--border-soft);
    font-size: 0.82rem;
    background: var(--surface);
    color: var(--muted);
  }
  .hw-tooltip strong { color: var(--text); }

  /* Meters & Latency Scale */
  .meters {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin-top: 14px;
  }
  .meter {
    background: var(--surface-2);
    border: 1px solid var(--border-soft);
    border-radius: 8px;
    padding: 8px 10px;
  }
  .meter-top { display: flex; justify-content: space-between; font-size: 0.76rem; font-weight: 700; margin-bottom: 5px; }
  .mbar { height: 7px; background: var(--border-soft); border-radius: 999px; overflow: hidden; }
  .mfill { height: 100%; border-radius: 999px; transition: width 0.25s ease; }

  .scale-card {
    margin-top: 14px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px 16px;
    box-shadow: var(--shadow);
  }
  .scale-card h3 { margin: 0 0 8px; font-size: 0.95rem; }
  .scale-row {
    display: grid;
    grid-template-columns: 155px 1fr 125px;
    gap: 10px;
    align-items: center;
    margin-bottom: 6px;
    font-size: 0.82rem;
    padding: 3px 6px;
    border-radius: 6px;
    transition: background 0.2s;
  }
  .scale-row.lit { background: var(--accent-soft); font-weight: 700; }
  .sbar-track { height: 10px; background: var(--surface-2); border-radius: 999px; overflow: hidden; border: 1px solid var(--border-soft); }
  .sbar-fill { height: 100%; border-radius: 999px; }

  .summary-strip {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 10px;
    margin-top: 12px;
  }
  .kpi {
    background: var(--surface-2);
    border: 1px solid var(--border-soft);
    border-radius: 8px;
    padding: 10px 12px;
  }
  .kpi .k { font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); font-weight: 700; }
  .kpi .v { font-size: 1.15rem; font-weight: 800; font-variant-numeric: tabular-nums; margin-top: 2px; }

  @media (max-width: 1020px) {
    .workspace { grid-template-columns: 1fr; }
    .meters { grid-template-columns: repeat(2, 1fr); }
    .scale-row { grid-template-columns: 120px 1fr 90px; }
  }
</style>
</head>
<body>
  <header class="topbar">
    <div class="brand">
      <h1>Interactive Profiling &amp; Hardware Visualizer</h1>
      <span>Explore how C, Go, and Rust code interacts with CPU, Caches, RAM, and I/O hardware in real time.</span>
    </div>
    <div class="top-actions">
      <!-- Language Selector -->
      <div class="lang-selector">
        <button class="lang-btn active c" data-lang="c" type="button">C</button>
        <button class="lang-btn go" data-lang="go" type="button">Golang</button>
        <button class="lang-btn rust" data-lang="rust" type="button">Rust</button>
      </div>

      <!-- Evaluation Layer Toggle -->
      <button class="eval-mode-toggle" id="btnEvalMode" type="button" title="Interactive student quiz mode">
        <span>🎓 Student Quiz Mode: OFF</span>
      </button>

      <button class="btn toggle-on" id="btnHeatmap" type="button">Heatmap: ON</button>
      <button class="btn toggle-on" id="btnHwHighlights" type="button" title="Hide highlights for self-assessment (M)">HW Lights: ON</button>
      <button class="btn" id="btnOptimize" type="button">Show Optimized Code</button>
      <button class="btn" id="btnFullscreen" type="button" title="Toggle fullscreen (F)">⛶ Fullscreen</button>
      <button class="btn" id="btnTheme" type="button">Dark / Light</button>
    </div>
  </header>

  <div class="tabs-wrapper">
    <div class="tabs-label">
      <span>Scenarios &amp; Evaluation Benchmarks</span>
      <span style="font-size:0.75rem; text-transform:none; color:var(--muted); font-weight:normal;">Switch programs below</span>
    </div>
    <div class="tabs" id="tabs"></div>
  </div>

  <div class="container">
    <div class="panel">
      <!-- INTERACTIVE EVALUATION QUIZ LAYER -->
      <div class="eval-layer-banner" id="evalLayer">
        <div class="eval-title">
          <span>🎯 Student Self-Assessment: Spot Hotspot &amp; Activated Hardware</span>
          <span style="font-size:0.8rem; font-weight:600; color:#15803d;" id="quizStatusText">Question 1 / 1</span>
        </div>
        <div class="eval-desc" id="quizQuestionText">
          Click lines in the program below in order of time consumed (<strong>1</strong> = most time-consuming, <strong>2</strong> = second, etc.), check the activated hardware units, then click <strong>Check Answer</strong>.
        </div>
        <div class="eval-inputs">
          <div class="eval-group" style="min-width: 220px;">
            <label>1. Selected Hotspot Ranking (Click Code Lines):</label>
            <div class="rank-summary-pills" id="quizRankSummary">
              <span style="font-size:0.8rem; color:var(--muted);">Click lines in the code pane below...</span>
            </div>
            <button class="btn" id="btnClearQuiz" type="button" style="align-self:flex-start; padding:4px 10px; font-size:0.76rem;">Clear Selection</button>
          </div>
          <div class="eval-group" style="flex:1;">
            <label>2. Activated Hardware Units:</label>
            <div class="hw-checkboxes">
              <label class="hw-check-label"><input type="checkbox" name="hwUnit" value="reg"> Registers (~0.3 ns)</label>
              <label class="hw-check-label"><input type="checkbox" name="hwUnit" value="alu"> ALU / SIMD (~0.5 ns)</label>
              <label class="hw-check-label"><input type="checkbox" name="hwUnit" value="cu"> Branch / CU (~5 ns)</label>
              <label class="hw-check-label"><input type="checkbox" name="hwUnit" value="l1"> L1 / L2 Cache (~1-4 ns)</label>
              <label class="hw-check-label"><input type="checkbox" name="hwUnit" value="ram"> L3 / Main RAM (~100 ns)</label>
              <label class="hw-check-label"><input type="checkbox" name="hwUnit" value="chipset"> Syscall Bridge (~500 ns)</label>
              <label class="hw-check-label"><input type="checkbox" name="hwUnit" value="disk"> NVMe SSD / Disk (~100 µs)</label>
              <label class="hw-check-label"><input type="checkbox" name="hwUnit" value="io"> Console / Net I/O (~10 ms)</label>
            </div>
          </div>
          <div class="eval-group" style="align-self: center;">
            <button class="btn primary" id="btnCheckAnswer" type="button" style="padding:10px 18px; font-size:0.9rem;">Check Answer</button>
          </div>
        </div>
        <div class="eval-result-box" id="evalResult"></div>
      </div>

      <div class="controls-bar">
        <div class="btn-group">
          <button class="btn" id="btnReset" type="button" title="Reset to line 1">⟲ Reset</button>
          <button class="btn primary" id="btnStepIn" type="button" title="Step into functions &amp; syscalls">↘ Step In</button>
          <button class="btn" id="btnStepOver" type="button" title="Stay at current stack depth">→ Step Over</button>
          <button class="btn" id="btnStepOut" type="button" title="Return to caller">↗ Step Out</button>
          <button class="btn" id="btnPlay" type="button">▶ Auto-Play</button>
        </div>
        <div class="speed-wrap">
          <span>Speed</span>
          <input type="range" id="speedRange" min="400" max="2000" step="200" value="1100">
        </div>
      </div>

      <div class="workspace">
        <!-- LEFT: CODE + HEATMAP -->
        <div>
          <div class="subpanel">
            <div class="subhead">
              <span id="codeTitle">Scenario Code</span>
              <span>↑/↓ Step &nbsp;|&nbsp; Line Time &nbsp;|&nbsp; Heat</span>
            </div>
            <div class="code-view" id="codeView"></div>
            <div class="stack-box" id="callStack"></div>
          </div>

          <div class="explain-card" id="explainCard">
            <div class="explain-title">
              <span id="expTitle">Ready</span>
              <span id="expBadge" style="font-size:0.76rem; color:var(--accent);">Step 1</span>
            </div>
            <div id="expBody" style="font-size:0.88rem;"></div>
            <div class="opt-box" id="expOpt"></div>
          </div>
        </div>

        <!-- RIGHT: MOTHERBOARD VISUALIZER -->
        <div>
          <div class="subpanel">
            <div class="subhead">
              <span>Motherboard &amp; I/O Hardware Map</span>
              <span style="font-size:0.72rem; text-transform:none; font-weight:500;">Click any component to learn</span>
            </div>
            <div class="mb-wrap">
              <svg id="motherboard" viewBox="0 0 640 400" aria-label="Interactive Motherboard Diagram">
                <!-- PCB Background -->
                <rect x="8" y="8" width="624" height="384" rx="14" fill="var(--pcb-bg)" stroke="var(--pcb-stroke)" stroke-width="2"/>
                <text x="26" y="30" fill="var(--muted)" font-size="10" font-weight="700" letter-spacing="1">MOTHERBOARD (SIMULATED HARDWARE VIEW)</text>

                <!-- Buses (drawn under chips) -->
                <!-- CPU <-> RAM -->
                <path id="bus-mem" class="bus" d="M 305 140 L 395 140"/>
                <!-- CPU <-> Chipset -->
                <path id="bus-chip" class="bus" d="M 165 230 L 165 270 L 290 270"/>
                <!-- Chipset <-> Disk -->
                <path id="bus-disk" class="bus" d="M 340 295 L 340 340 L 195 340"/>
                <!-- Chipset <-> NIC/Console I/O -->
                <path id="bus-io" class="bus" d="M 410 295 L 410 340 L 455 340"/>
                <!-- Inside CPU internal links -->
                <path id="bus-cpu-int" class="bus" d="M 110 112 L 155 112 M 215 112 L 235 112 M 165 135 L 165 155"/>

                <!-- CPU Socket -->
                <rect id="hw-cpu" class="hw-box" x="28" y="50" width="278" height="182" rx="10" data-info="CPU Package|The brain of the computer. Executes C/Go/Rust instructions at ~3–5 GHz (one clock cycle ≈ 0.3 ns). Contains cores, registers, and ultra-fast caches."/>
                <text x="167" y="69" class="hw-label" font-size="11">CPU SOCKET (x86-64 Core)</text>

                <!-- Registers -->
                <rect id="hw-reg" class="hw-box" x="42" y="84" width="70" height="50" rx="6" data-info="CPU Registers (~0.3 ns)|Tiny storage slots directly inside the CPU core holding active variables (like loop counters and accumulators). Fastest memory on earth."/>
                <text x="77" y="106" class="hw-label">Registers</text>
                <text x="77" y="120" class="hw-sub">~0.3 ns</text>

                <!-- ALU / SIMD -->
                <rect id="hw-alu" class="hw-box" x="122" y="84" width="84" height="50" rx="6" data-info="ALU &amp; SIMD (~0.3–1 ns)|Arithmetic Logic Unit does +, -, ×, ÷. With SIMD (like AVX2), it crunches 4–8 numbers in a single clock cycle."/>
                <text x="164" y="106" class="hw-label">ALU / SIMD</text>
                <text x="164" y="120" class="hw-sub">~0.5 ns</text>

                <!-- Control Unit / Branch Predictor -->
                <rect id="hw-cu" class="hw-box" x="216" y="84" width="78" height="50" rx="6" data-info="Control Unit &amp; Branch Predictor|Decodes instructions and guesses which way an if() statement will go. A wrong guess flushes the pipeline (~5–15 ns penalty)."/>
                <text x="255" y="106" class="hw-label">Branch / CU</text>
                <text x="255" y="120" class="hw-sub">~5 ns miss</text>

                <!-- L1 Cache -->
                <rect id="hw-l1" class="hw-box" x="42" y="152" width="78" height="62" rx="6" data-info="L1 Cache (~1 ns)|Tiny ultra-fast memory (~32–64 KiB per core). Holds data/instructions you just used. Reading from L1 is ~100× faster than RAM."/>
                <text x="81" y="179" class="hw-label">L1 Cache</text>
                <text x="81" y="194" class="hw-sub">~1 ns · 64 KiB</text>

                <!-- L2 Cache -->
                <rect id="hw-l2" class="hw-box" x="128" y="152" width="78" height="62" rx="6" data-info="L2 Cache (~4 ns)|Larger local cache (~256 KiB–1 MiB). Good target for tiled/blocked loops so active sub-matrices stay near the core."/>
                <text x="167" y="179" class="hw-label">L2 Cache</text>
                <text x="167" y="194" class="hw-sub">~4 ns · 1 MiB</text>

                <!-- L3 Cache -->
                <rect id="hw-l3" class="hw-box" x="214" y="152" width="80" height="62" rx="6" data-info="L3 Cache (~12 ns)|Shared cache across all CPU cores (8–64 MiB). Last fast stop before going all the way out to main RAM."/>
                <text x="254" y="179" class="hw-label">L3 Cache</text>
                <text x="254" y="194" class="hw-sub">~12 ns · Shared</text>

                <!-- RAM (DDR) -->
                <rect id="hw-ram" class="hw-box" x="394" y="54" width="214" height="156" rx="10" data-info="Main Memory / RAM (~100 ns)|Gigabytes of DDR4/DDR5 memory. Holds your program, arrays, and OS page cache. ~100× slower than L1 cache, but ~1,000× faster than an SSD."/>
                <text x="501" y="76" class="hw-label">MAIN RAM (DDR4 / DDR5)</text>
                <text x="501" y="92" class="hw-sub">~100 ns per cache-line miss</text>
                <rect x="412" y="106" width="178" height="22" rx="4" fill="var(--surface)" stroke="var(--border)"/>
                <text x="501" y="121" class="hw-sub">Heap / Arrays / GC Memory</text>
                <rect x="412" y="136" width="178" height="22" rx="4" fill="var(--surface)" stroke="var(--border)"/>
                <text x="501" y="151" class="hw-sub">OS Page Cache (buffered files)</text>
                <rect x="412" y="166" width="178" height="22" rx="4" fill="var(--surface)" stroke="var(--border)"/>
                <text x="501" y="181" class="hw-sub">Kernel Socket / TTY Buffers</text>

                <!-- Bus label -->
                <text x="350" y="132" class="hw-sub">Memory Bus</text>

                <!-- Chipset / PCIe / Syscall Bridge -->
                <rect id="hw-chipset" class="hw-box" x="288" y="242" width="178" height="58" rx="8" data-info="Chipset / PCIe &amp; Kernel Bridge|Connects the CPU to slower external devices (NVMe SSD, HDD, NIC, Terminal). Crossing from user code into the OS kernel (syscall) takes ~100–500 ns."/>
                <text x="377" y="268" class="hw-label">Chipset / PCIe / OS Syscall</text>
                <text x="377" y="283" class="hw-sub">~0.5 µs kernel transition</text>

                <!-- NVMe SSD / Disk -->
                <rect id="hw-disk" class="hw-box" x="28" y="314" width="186" height="62" rx="8" data-info="NVMe SSD / Disk Storage (~100 µs)|Persistent storage. NVMe SSD reads take ~100 µs (1,000× slower than RAM). Spinning HDDs take ~10 ms (100,000× slower than RAM)!"/>
                <text x="121" y="340" class="hw-label">NVMe SSD / Disk Drive</text>
                <text x="121" y="356" class="hw-sub">SSD ~100 µs · HDD ~10 ms</text>

                <!-- Console / Network I/O -->
                <rect id="hw-io" class="hw-box" x="454" y="314" width="154" height="62" rx="8" data-info="Console &amp; Network I/O (NIC / TTY)|Sends bytes to your terminal screen or across the network. Terminal flush ≈ 50–500 µs; network round-trip ≈ 1–100 ms."/>
                <text x="531" y="340" class="hw-label">NIC / Console I/O</text>
                <text x="531" y="356" class="hw-sub">TTY ~100 µs · Net ~10 ms</text>
              </svg>
            </div>
            <div class="hw-tooltip" id="hwTooltip">
              <strong>Tip:</strong> Step through the code or click any motherboard block above to inspect what it does and how fast it is.
            </div>
          </div>

          <div class="meters">
            <div class="meter">
              <div class="meter-top"><span style="color:var(--cpu)">CPU</span><span id="mCpuTxt">0%</span></div>
              <div class="mbar"><div class="mfill" id="mCpuBar" style="width:0%; background:var(--cpu);"></div></div>
            </div>
            <div class="meter">
              <div class="meter-top"><span style="color:var(--mem)">RAM / Cache</span><span id="mMemTxt">0%</span></div>
              <div class="mbar"><div class="mfill" id="mMemBar" style="width:0%; background:var(--mem);"></div></div>
            </div>
            <div class="meter">
              <div class="meter-top"><span style="color:var(--disk)">Disk I/O</span><span id="mDiskTxt">0%</span></div>
              <div class="mbar"><div class="mfill" id="mDiskBar" style="width:0%; background:var(--disk);"></div></div>
            </div>
            <div class="meter">
              <div class="meter-top"><span style="color:var(--io)">Console/Net</span><span id="mIoTxt">0%</span></div>
              <div class="mbar"><div class="mfill" id="mIoBar" style="width:0%; background:var(--io);"></div></div>
            </div>
          </div>

          <div class="summary-strip">
            <div class="kpi"><div class="k">Current Step Cost</div><div class="v" id="kStep">—</div></div>
            <div class="kpi"><div class="k">Cumulative Time</div><div class="v" id="kTotal">0 ns</div></div>
            <div class="kpi"><div class="k">Scenario Total</div><div class="v" id="kScnTotal">—</div></div>
          </div>
        </div>
      </div>
    </div>

    <!-- RELATIVE LATENCY SCALE -->
    <section class="scale-card">
      <h3>Relative Resource Access Time ("Why Small Code Changes Create 100× Speedups")</h3>
      <div id="scaleList"></div>
    </section>
  </div>

<script>
const SCALE = [
  { id: "reg",  label: "CPU Register / ALU",   time: "0.3 – 0.5 ns", pct: 4,   color: "var(--cpu)",  note: "1× baseline (blink of an eye)" },
  { id: "l1",   label: "L1 Cache Hit",         time: "~1 ns",        pct: 10,  color: "var(--cpu)",  note: "3× register" },
  { id: "l2",   label: "L2 Cache Hit",         time: "~4 ns",        pct: 18,  color: "var(--mem)",  note: "10× register" },
  { id: "l3",   label: "L3 Cache Hit",         time: "~12 ns",       pct: 26,  color: "var(--mem)",  note: "30× register" },
  { id: "ram",  label: "Main RAM (DRAM)",      time: "~100 ns",      pct: 42,  color: "var(--mem)",  note: "100× L1 cache!" },
  { id: "sys",  label: "OS Syscall / Context", time: "~500 ns",      pct: 55,  color: "var(--io)",   note: "Crossing user → kernel" },
  { id: "ssd",  label: "NVMe SSD Read",        time: "~100 µs",      pct: 78,  color: "var(--disk)", note: "1,000× slower than RAM" },
  { id: "net",  label: "HDD / Network RTT",    time: "~10 ms",       pct: 100, color: "var(--io)",   note: "100,000× slower than RAM!" }
];

// Comprehensive database of scenarios across C, Go, Rust
// Includes original 4 + 4 memory/multithread + 4 Brand-New Evaluation Programs
const DATABASE = {
  c: [
    {
      id: "cpu",
      name: "1. CPU Branch Misprediction",
      kind: "cpu",
      quiz: {
        hotLn: 10,
        hw: ["cu", "alu"],
        hint: "Look at the condition inside compute_step(). When data is random even/odd, which CPU unit guesses wrong?",
        explanation: "Line 10 does `if (x % 2 == 0)`. Unpredictable branches cause the Branch Predictor to mispredict 50% of the time, flushing the pipeline and wasting ~5-15 ns per iteration!",
        optTip: "Convert to branchless bitwise math or sort data so the branch becomes 100% predictable, enabling SIMD AVX2."
      },
      unopt: {
        title: "cpu_branch_heavy.c (Unoptimized — branch mispredictions)",
        totalLabel: "185 ms",
        lines: [
          { ln: 1, code: "int main(void) {" },
          { ln: 2, code: "  double sum = 0.0;" },
          { ln: 3, code: "  for (int i = 0; i < 10000000; i++) {" },
          { ln: 4, code: "    sum += compute_step(data[i]);" },
          { ln: 5, code: "  }" },
          { ln: 6, code: "  printf(\"sum=%.2f\\n\", sum);" },
          { ln: 7, code: "  return 0;" },
          { ln: 8, code: "}" },
          { ln: 9, code: "double compute_step(int x) {" },
          { ln:10, code: "  if (x % 2 == 0) return x * 1.5;" },
          { ln:11, code: "  return x * 0.5 + 3.0;" },
          { ln:12, code: "}" }
        ],
        heat: { 2:0, 3:1, 4:2, 6:1, 7:0, 10:3, 11:2 },
        lineTime: { 2:"1 ns", 3:"15 ms", 4:"25 ms", 6:"80 µs", 7:"1 ns", 10:"110 ms", 11:"35 ms" },
        steps: [
          { ln: 2, stack:["main()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[20,5,0,0], title:"Initialize accumulator in a CPU register",
            body:"`sum = 0.0` lives directly inside a fast CPU register (~0.3 ns). Almost free!",
            opt:"Good: local variables stay in registers rather than RAM." },
          { ln: 3, stack:["main()"], cost:"15 ms", cum:15e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[70,5,0,0], title:"Loop counter over 10 million iterations",
            body:"Every iteration increments `i` in a register and checks `i < 10000000` in Branch / CU.",
            opt:"Compiler flags like `-O3` can unroll this loop to reduce counter overhead." },
          { ln: 4, stack:["main()"], cost:"25 ms", cum:40e6, hw:["hw-l1","hw-cu","hw-alu"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[65,30,0,0], title:"Read `data[i]` from L1 cache and call `compute_step()`",
            body:"Sequential read hits L1 cache (~1 ns), then jumps to `compute_step()` via Control Unit.",
            opt:"Small helper functions can be marked `static inline` so the compiler avoids call/return overhead." },
          { ln:10, stack:["main()","compute_step()"], cost:"110 ms", cum:150e6, hw:["hw-cu","hw-alu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[100,10,0,0], title:"HOTSPOT: Unpredictable `if (x % 2 == 0)` branch!",
            body:"If `data[i]` is random even/odd, the CPU's Branch Predictor guesses wrong ~50% of the time! Every wrong guess throws away work in the CPU pipeline (~5–15 ns wasted per item).",
            opt:"Fix: replace the `if` with branchless math or sort/partition data so branches stay predictable, and enable `-O3 -march=native` for SIMD." },
          { ln:11, stack:["main()","compute_step()"], cost:"35 ms", cum:185e6, hw:["hw-alu","hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[90,5,0,0], title:"Floating-point multiply & add in ALU and return",
            body:"Executes scalar multiply/add inside the ALU without SIMD vectorization, then returns to `main()`.",
            opt:"Without the branch, GCC vectorizes this loop with AVX2 FMA instructions (4× faster!)." },
          { ln: 6, stack:["main()"], cost:"80 µs", cum:185.08e6, hw:["hw-chipset","hw-io","hw-ram"], bus:["bus-chip","bus-io","bus-mem"], kind:"io", scale:"sys",
            meters:[10,5,0,65], title:"Print final summary once to console",
            body:"One single `printf()` outside the loop formats into a buffer and writes to the terminal.",
            opt:"Great habit: print summaries once, never inside a hot loop." },
          { ln: 7, stack:["main()"], cost:"1 ns", cum:185.08e6, hw:["hw-reg","hw-cu"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,0,0,0], title:"Return 0 from `main()`",
            body:"Places exit status `0` in return register and exits cleanly.",
            opt:"Done." }
        ]
      },
      opt: {
        title: "cpu_branchless_simd.c (Optimized — branchless + -O3 -march=native)",
        totalLabel: "18 ms (10.3× faster!)",
        lines: [
          { ln: 1, code: "int main(void) {" },
          { ln: 2, code: "  double sum = 0.0;" },
          { ln: 3, code: "  for (int i = 0; i < 10000000; i++) {" },
          { ln: 4, code: "    int is_even = !(data[i] & 1);" },
          { ln: 5, code: "    double m = is_even ? 1.5 : 0.5; // cmov / SIMD" },
          { ln: 6, code: "    sum += data[i] * m + (!is_even) * 3.0;" },
          { ln: 7, code: "  }" },
          { ln: 8, code: "  printf(\"sum=%.2f\\n\", sum);" },
          { ln: 9, code: "}" }
        ],
        heat: { 2:0, 3:1, 4:1, 5:1, 6:2, 8:0 },
        lineTime: { 2:"1 ns", 3:"3 ms", 4:"3 ms", 5:"3 ms", 6:"9 ms", 8:"80 µs" },
        steps: [
          { ln: 2, stack:["main()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[15,0,0,0], title:"Initialize `sum` in register", body:"Accumulator sits in a CPU register.", opt:"Zero RAM overhead." },
          { ln: 3, stack:["main()"], cost:"3 ms", cum:3e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[50,5,0,0], title:"Vectorized loop counter", body:"Unrolled loop counter increments 4 items per step.", opt:"Predictable loop branch." },
          { ln: 4, stack:["main()"], cost:"3 ms", cum:6e6, hw:["hw-alu","hw-l1"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[85,20,0,0], title:"Bitwise `& 1` check (no branch!)", body:"Replaces modulo `% 2` and `if` with a single bitwise op.", opt:"No pipeline flushes." },
          { ln: 5, stack:["main()"], cost:"3 ms", cum:9e6, hw:["hw-alu","hw-reg"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[85,10,0,0], title:"Branchless conditional move (`cmov` / mask)", body:"Selects `1.5` or `0.5` without jumping, keeping the CPU pipeline full.", opt:"Enables SIMD vectorization." },
          { ln: 6, stack:["main()"], cost:"9 ms", cum:18e6, hw:["hw-alu","hw-reg","hw-l1"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[98,15,0,0], title:"Vectorized SIMD FMA execution", body:"GCC emits AVX2 instructions processing 4 elements per cycle — cutting total runtime from 185 ms down to ~18 ms!", opt:"10.3× faster using the exact same CPU core." },
          { ln: 8, stack:["main()"], cost:"80 µs", cum:18.08e6, hw:["hw-chipset","hw-io","hw-ram"], bus:["bus-chip","bus-io","bus-mem"], kind:"io", scale:"sys",
            meters:[10,5,0,60], title:"Print final summary once", body:"Single console output at the end.", opt:"Always verify output matches the unoptimized checksum!" }
        ]
      }
    },

    {
      id: "mem",
      name: "2. Memory Cache-Miss (Matrix)",
      kind: "mem",
      quiz: {
        hotLn: 6,
        hw: ["ram", "l1", "alu"],
        hint: "Notice how matrix B is indexed in the inner k loop. In row-major layout, what happens when k changes?",
        explanation: "Line 6 does `sum += A[i*N+k] * B[k*N+j]`. In row-major memory, B[k*N+j] jumps 8,192 bytes on every single step, defeating 64-byte cache lines and causing continuous RAM stalls!",
        optTip: "Reorder loops to i-k-j or tile into 64×64 blocks (32 KiB) so active sub-matrices stay in fast L1/L2 cache."
      },
      unopt: {
        title: "matmul_naive.c (Unoptimized — i-j-k cache misses)",
        totalLabel: "7,621 ms (our actual C run!)",
        lines: [
          { ln: 1, code: "void matmul_naive(double *A, double *B, double *C, int N) {" },
          { ln: 2, code: "  for (int i = 0; i < N; i++)" },
          { ln: 3, code: "    for (int j = 0; j < N; j++) {" },
          { ln: 4, code: "      double sum = 0.0;" },
          { ln: 5, code: "      for (int k = 0; k < N; k++) {" },
          { ln: 6, code: "        sum += A[i*N+k] * B[k*N+j]; // B jumps 8 KB!" },
          { ln: 7, code: "      }" },
          { ln: 8, code: "      C[i*N+j] = sum;" },
          { ln: 9, code: "    }" },
          { ln:10, code: "}" }
        ],
        heat: { 2:0, 3:1, 4:0, 5:1, 6:3, 8:1 },
        lineTime: { 2:"1 ms", 3:"4 ms", 4:"1 ms", 5:"15 ms", 6:"7,590 ms", 8:"10 ms" },
        steps: [
          { ln: 2, stack:["main()","matmul_naive()"], cost:"1 ms", cum:1e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,5,0,0], title:"Outer row loop `i`", body:"Walks each row of output matrix `C` (`0..1023`).", opt:"Outer loops run rarely — focus optimization on the innermost loop." },
          { ln: 3, stack:["main()","matmul_naive()"], cost:"4 ms", cum:5e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[30,5,0,0], title:"Middle column loop `j`", body:"Iterates `j` across columns (`1024 × 1024 = 1M` iterations).", opt:"Counter `j` stays in a CPU register." },
          { ln: 4, stack:["main()","matmul_naive()"], cost:"1 ms", cum:6e6, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[15,0,0,0], title:"Zero out accumulator `sum`", body:"`sum = 0.0` lives in a register.", opt:"Already optimal." },
          { ln: 5, stack:["main()","matmul_naive()"], cost:"15 ms", cum:21e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[45,5,0,0], title:"Innermost loop `k` (1 billion iterations!)", body:"Executes `1024³ ≈ 1.07 billion` loop checks in Branch / CU and Register.", opt:"All real work happens inside this loop." },
          { ln: 6, stack:["main()","matmul_naive()"], cost:"7,590 ms", cum:7611e6, hw:["hw-ram","hw-l3","hw-l2","hw-l1","hw-alu"], bus:["bus-mem","bus-cpu-int"], kind:"mem", scale:"ram",
            meters:[12,100,0,0], title:"HOTSPOT: Constant DRAM Cache Misses on `B[k*N+j]`!",
            body:"Reading `B` column-by-column jumps `1024 × 8 = 8,192 bytes` per step. The CPU fetches a 64-byte cache line, uses 8 bytes, and stalls ~100 ns waiting on RAM!",
            opt:"Reorder loops to `i-k-j` or tile into `64×64` blocks (32 KiB each) so active tiles stay inside L1/L2 cache!" },
          { ln: 8, stack:["main()","matmul_naive()"], cost:"10 ms", cum:7621e6, hw:["hw-l1","hw-ram"], bus:["bus-mem"], kind:"mem", scale:"l1",
            meters:[20,40,0,0], title:"Write result to `C[i*N+j]`", body:"Writes final `sum` once per `(i, j)` pair.", opt:"Verify correctness with a checksum." }
        ]
      },
      opt: {
        title: "matmul_tiled.c (Optimized — 64×64 L1/L2 cache tiles)",
        totalLabel: "125 ms (61.1× faster — our actual C run!)",
        lines: [
          { ln: 1, code: "void matmul_tiled(double *A, double *B, double *C, int N, int BS) {" },
          { ln: 2, code: "  for (int ii = 0; ii < N; ii += BS)" },
          { ln: 3, code: "    for (int kk = 0; kk < N; kk += BS)" },
          { ln: 4, code: "      for (int jj = 0; jj < N; jj += BS)" },
          { ln: 5, code: "        for (int i = ii; i < min(ii+BS,N); i++)" },
          { ln: 6, code: "          for (int k = kk; k < min(kk+BS,N); k++) {" },
          { ln: 7, code: "            double aik = A[i*N+k];" },
          { ln: 8, code: "            for (int j = jj; j < min(jj+BS,N); j++)" },
          { ln: 9, code: "              C[i*N+j] += aik * B[k*N+j]; // L1 hit + SIMD!" },
          { ln:10, code: "          }" },
          { ln:11, code: "}" }
        ],
        heat: { 2:0, 3:0, 4:0, 5:1, 6:1, 7:1, 8:1, 9:2 },
        lineTime: { 2:"<1 ms", 3:"<1 ms", 4:"<1 ms", 5:"2 ms", 6:"6 ms", 7:"5 ms", 8:"12 ms", 9:"100 ms" },
        steps: [
          { ln: 2, stack:["main()","matmul_tiled()"], cost:"<1 ms", cum:0.2e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[15,5,0,0], title:"Outer tile loop `ii`", body:"Steps by block size `BS=64` across rows.", opt:"Partitions matrix into cache-sized chunks." },
          { ln: 3, stack:["main()","matmul_tiled()"], cost:"<1 ms", cum:0.4e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[15,5,0,0], title:"Tile depth loop `kk`", body:"Steps by `BS=64` across `k`.", opt:"Keeps working set inside L2 cache." },
          { ln: 4, stack:["main()","matmul_tiled()"], cost:"<1 ms", cum:0.6e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[15,5,0,0], title:"Tile column loop `jj`", body:"Each `64×64` tile is 32 KiB — 3 tiles fit comfortably in L2 cache.", opt:"Sweep BS = 16, 32, 64, 128 to tune for your CPU." },
          { ln: 5, stack:["main()","matmul_tiled()"], cost:"2 ms", cum:2.6e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,5,0,0], title:"Intra-tile row loop `i`", body:"Walks rows inside the current `64×64` block.", opt:"Small bounds keep overhead tiny." },
          { ln: 6, stack:["main()","matmul_tiled()"], cost:"6 ms", cum:8.6e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[35,10,0,0], title:"Intra-tile `k` loop", body:"Selects row `k` of `B` inside the tile.", opt:"Loop order `i-k-j` enables stride-1 access below." },
          { ln: 7, stack:["main()","matmul_tiled()"], cost:"5 ms", cum:13.6e6, hw:["hw-reg","hw-l1"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[45,25,0,0], title:"Hoist `aik = A[i*N+k]` into a register", body:"Read once from L1 cache and reused across the whole tile row.", opt:"Broadcast into a SIMD register." },
          { ln: 8, stack:["main()","matmul_tiled()"], cost:"12 ms", cum:25.6e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[50,10,0,0], title:"Innermost stride-1 loop `j`", body:"Vectorized loop over 64 contiguous doubles.", opt:"Compiler unrolls & vectorizes with AVX2." },
          { ln: 9, stack:["main()","matmul_tiled()"], cost:"100 ms", cum:125.6e6, hw:["hw-l1","hw-l2","hw-alu"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[92,35,0,0], title:"L1/L2 Cache Hits + AVX2 SIMD!", body:"Both `B` and `C` walk sequentially (stride 1). Runtime drops from **7,621 ms → 125 ms (61.1× faster!)**", opt:"Next level: add OpenMP multithreading across all cores." }
        ]
      }
    },

    {
      id: "disk",
      name: "3. Disk I/O Syscall Storm",
      kind: "disk",
      quiz: {
        hotLn: 5,
        hw: ["chipset", "disk", "ram"],
        hint: "How many bytes are requested per read() system call? How many times will the operating system be called?",
        explanation: "Lines 5 & 6 call read()/write() with 1 single byte! For a 10MB file, that triggers 10,000,000 user->kernel transitions, burning over 4 seconds purely in OS syscall overhead.",
        optTip: "Use a 32 KiB - 64 KiB buffer to cut system calls down from 10,000,000 to just ~160!"
      },
      unopt: {
        title: "copy_unbuffered.c (Unoptimized — 1 byte per syscall!)",
        totalLabel: "~4,200 ms for 10 MB file",
        lines: [
          { ln: 1, code: "int main(void) {" },
          { ln: 2, code: "  int fd_in  = open(\"big.dat\", O_RDONLY);" },
          { ln: 3, code: "  int fd_out = open(\"out.dat\", O_WRONLY|O_CREAT, 0644);" },
          { ln: 4, code: "  char ch;" },
          { ln: 5, code: "  while (read(fd_in, &ch, 1) == 1) { // 10M syscalls!" },
          { ln: 6, code: "    write(fd_out, &ch, 1);           // 10M syscalls!" },
          { ln: 7, code: "  }" },
          { ln: 8, code: "  close(fd_in); close(fd_out);" },
          { ln: 9, code: "}" }
        ],
        heat: { 2:1, 3:1, 4:0, 5:3, 6:3, 8:1 },
        lineTime: { 2:"150 µs", 3:"200 µs", 4:"1 ns", 5:"2,050 ms", 6:"2,150 ms", 8:"100 µs" },
        steps: [
          { ln: 2, stack:["main()","open()"], cost:"150 µs", cum:1.5e5, hw:["hw-chipset","hw-disk"], bus:["bus-chip","bus-disk"], kind:"disk", scale:"ssd",
            meters:[5,10,60,0], title:"Open input file on SSD", body:"OS looks up `big.dat` metadata on disk (~150 µs on NVMe SSD; ~10 ms on HDD).", opt:"Opening once outside loops is great." },
          { ln: 3, stack:["main()","open()"], cost:"200 µs", cum:3.5e5, hw:["hw-chipset","hw-disk"], bus:["bus-chip","bus-disk"], kind:"disk", scale:"ssd",
            meters:[5,10,65,0], title:"Create/open output file on SSD", body:"Allocates directory entry and file descriptor for `out.dat`.", opt:"Done once." },
          { ln: 4, stack:["main()"], cost:"1 ns", cum:3.5e5, hw:["hw-reg","hw-l1"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,5,0,0], title:"Reserve 1-byte `ch` variable on stack", body:"Tiny 1-byte stack slot — practically zero cost.", opt:"Using 1 byte as a transfer buffer is the root cause of the slowdown below." },
          { ln: 5, stack:["main()","syscall: read(1)"], cost:"2,050 ms", cum:2050.35e6, hw:["hw-chipset","hw-ram","hw-disk","hw-cu"], bus:["bus-chip","bus-disk","bus-mem"], kind:"disk", scale:"sys",
            meters:[35,20,100,0], title:"HOTSPOT: 10 million tiny `read()` syscalls!",
            body:"Reading 1 byte at a time crosses the user→kernel wall 10 million times (~200–500 ns each) and checks `== 1` in Branch / CU.",
            opt:"Read in large chunks (64 KiB) — drops syscalls from 10,000,000 to just 160!" },
          { ln: 6, stack:["main()","syscall: write(1)"], cost:"2,150 ms", cum:4200.35e6, hw:["hw-chipset","hw-ram","hw-disk"], bus:["bus-chip","bus-disk","bus-mem"], kind:"disk", scale:"ssd",
            meters:[30,20,100,0], title:"HOTSPOT: 10 million tiny `write()` syscalls!",
            body:"Writes 1 byte per OS call. Huge kernel overhead.",
            opt:"Use `fread`/`fwrite` or a 64 KiB `buf[]`." },
          { ln: 8, stack:["main()","close()"], cost:"100 µs", cum:4200.45e6, hw:["hw-chipset","hw-disk"], bus:["bus-chip","bus-disk"], kind:"disk", scale:"ssd",
            meters:[5,5,30,0], title:"Close file descriptors", body:"Flushes metadata and releases OS handles.", opt:"Always close file descriptors." }
        ]
      },
      opt: {
        title: "copy_buffered.c (Optimized — 64 KiB chunk buffer)",
        totalLabel: "~12 ms for 10 MB file (350× faster!)",
        lines: [
          { ln: 1, code: "int main(void) {" },
          { ln: 2, code: "  int fd_in  = open(\"big.dat\", O_RDONLY);" },
          { ln: 3, code: "  int fd_out = open(\"out.dat\", O_WRONLY|O_CREAT, 0644);" },
          { ln: 4, code: "  char buf[65536]; // 64 KiB buffer" },
          { ln: 5, code: "  ssize_t n;" },
          { ln: 6, code: "  while ((n = read(fd_in, buf, sizeof(buf))) > 0)" },
          { ln: 7, code: "    write(fd_out, buf, n); // only ~160 syscalls!" },
          { ln: 8, code: "  close(fd_in); close(fd_out);" },
          { ln: 9, code: "}" }
        ],
        heat: { 2:1, 3:1, 4:0, 5:0, 6:2, 7:2, 8:0 },
        lineTime: { 2:"150 µs", 3:"200 µs", 4:"10 ns", 5:"1 ns", 6:"5.5 ms", 7:"6.1 ms", 8:"100 µs" },
        steps: [
          { ln: 2, stack:["main()","open()"], cost:"150 µs", cum:1.5e5, hw:["hw-chipset","hw-disk"], bus:["bus-chip","bus-disk"], kind:"disk", scale:"ssd",
            meters:[5,10,50,0], title:"Open input file", body:"Opens `big.dat` once.", opt:"Minimal overhead." },
          { ln: 3, stack:["main()","open()"], cost:"200 µs", cum:3.5e5, hw:["hw-chipset","hw-disk"], bus:["bus-chip","bus-disk"], kind:"disk", scale:"ssd",
            meters:[5,10,50,0], title:"Open output file", body:"Opens `out.dat` once.", opt:"Minimal overhead." },
          { ln: 4, stack:["main()"], cost:"10 ns", cum:3.5e5, hw:["hw-l1","hw-l2","hw-ram"], bus:["bus-mem"], kind:"mem", scale:"l2",
            meters:[5,35,0,0], title:"Allocate 64 KiB buffer on stack", body:"Fits inside L2 cache while streaming chunks.", opt:"32–64 KiB is a great sweet spot for disk I/O." },
          { ln: 5, stack:["main()"], cost:"1 ns", cum:3.5e5, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,0,0,0], title:"Declare byte-count variable `n`", body:"Stored in a CPU register.", opt:"Zero cost." },
          { ln: 6, stack:["main()","syscall: read(64K)"], cost:"5.5 ms", cum:5.85e6, hw:["hw-disk","hw-ram","hw-chipset","hw-cu"], bus:["bus-disk","bus-mem","bus-chip"], kind:"disk", scale:"ssd",
            meters:[10,45,75,0], title:"Only ~160 `read()` syscalls instead of 10M!", body:"Limited purely by NVMe SSD / Page Cache bandwidth instead of syscall overhead.", opt:"350× faster with 2 lines changed!" },
          { ln: 7, stack:["main()","syscall: write(64K)"], cost:"6.1 ms", cum:11.95e6, hw:["hw-disk","hw-ram","hw-chipset"], bus:["bus-disk","bus-mem","bus-chip"], kind:"disk", scale:"ssd",
            meters:[10,45,75,0], title:"Bulk `write()` to OS page cache / SSD", body:"Kernel batches large contiguous writes smoothly to the NVMe controller.", opt:"For huge files, `sendfile()` / `mmap()` can skip extra copies." },
          { ln: 8, stack:["main()","close()"], cost:"100 µs", cum:12.05e6, hw:["hw-chipset","hw-disk"], bus:["bus-chip","bus-disk"], kind:"disk", scale:"ssd",
            meters:[5,5,25,0], title:"Close file descriptors", body:"Cleanly closes handles.", opt:"Done." }
        ]
      }
    },

    {
      id: "io",
      name: "4. Console / Net I/O Flushing",
      kind: "io",
      quiz: {
        hotLn: 4,
        hw: ["chipset", "io", "ram"],
        hint: "Flushing after every single line turns an in-memory buffer append into an immediate kernel/driver write.",
        explanation: "Line 4 calls `fflush(stdout)`. Forcing 100,000 terminal flushes burns 1.5 seconds in driver transitions instead of batching.",
        optTip: "Use `setvbuf(stdout, buf, _IOFBF, 65536)` to buffer output and flush once at the end!"
      },
      unopt: {
        title: "log_per_line.c (Unoptimized — flushing per item)",
        totalLabel: "~1,800 ms for 100,000 log lines",
        lines: [
          { ln: 1, code: "int main(void) {" },
          { ln: 2, code: "  for (int i = 0; i < 100000; i++) {" },
          { ln: 3, code: "    printf(\"item=%d val=%d\\n\", i, i * 2);" },
          { ln: 4, code: "    fflush(stdout); // forces immediate I/O!" },
          { ln: 5, code: "  }" },
          { ln: 6, code: "  return 0;" },
          { ln: 7, code: "}" }
        ],
        heat: { 2:0, 3:2, 4:3, 6:0 },
        lineTime: { 2:"1 ms", 3:"240 ms", 4:"1,560 ms", 6:"1 ns" },
        steps: [
          { ln: 2, stack:["main()"], cost:"1 ms", cum:1e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[20,0,0,0], title:"Loop counter over 100,000 lines", body:"Increments `i` in a register and checks `i < 100000` in Branch / CU (< 1 ms total).", opt:"Never blame the loop before profiling." },
          { ln: 3, stack:["main()","printf()"], cost:"240 ms", cum:241e6, hw:["hw-alu","hw-l1","hw-ram"], bus:["bus-mem","bus-cpu-int"], kind:"mem", scale:"ram",
            meters:[40,35,0,25], title:"Format string into RAM buffer", body:"Converts integers (`i`, `i * 2`) to ASCII text inside stdout's RAM buffer.", opt:"Formatting is much cheaper than flushing I/O." },
          { ln: 4, stack:["main()","fflush() → write()"], cost:"1,560 ms", cum:1801e6, hw:["hw-chipset","hw-io","hw-ram"], bus:["bus-chip","bus-io","bus-mem"], kind:"io", scale:"net",
            meters:[10,15,0,100], title:"HOTSPOT: 100,000 forced console/socket flushes!",
            body:"`fflush()` immediately hands every line to the OS terminal/NIC driver via Chipset / Syscall.",
            opt:"Batch output in memory and flush once every 64 KiB!" },
          { ln: 6, stack:["main()"], cost:"1 ns", cum:1801e6, hw:["hw-reg","hw-cu"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,0,0,0], title:"Return 0 from `main()`", body:"Clean program exit.", opt:"Done." }
        ]
      },
      opt: {
        title: "log_batched.c (Optimized — batched output buffer)",
        totalLabel: "~18 ms (100× faster!)",
        lines: [
          { ln: 1, code: "int main(void) {" },
          { ln: 2, code: "  static char buf[65536];" },
          { ln: 3, code: "  setvbuf(stdout, buf, _IOFBF, sizeof(buf));" },
          { ln: 4, code: "  for (int i = 0; i < 100000; i++) {" },
          { ln: 5, code: "    printf(\"item=%d val=%d\\n\", i, i * 2);" },
          { ln: 6, code: "  }" },
          { ln: 7, code: "  fflush(stdout); // flush ONCE at the end!" },
          { ln: 8, code: "}" }
        ],
        heat: { 2:0, 3:0, 4:0, 5:2, 7:1 },
        lineTime: { 2:"10 ns", 3:"50 ns", 4:"1 ms", 5:"16 ms", 7:"1 ms" },
        steps: [
          { ln: 2, stack:["main()"], cost:"10 ns", cum:10, hw:["hw-l2","hw-ram"], bus:["bus-mem"], kind:"mem", scale:"l2",
            meters:[5,20,0,0], title:"Reserve 64 KiB static output buffer", body:"Allocated once in static RAM.", opt:"Zero heap churn." },
          { ln: 3, stack:["main()","setvbuf()"], cost:"50 ns", cum:60, hw:["hw-ram","hw-l1"], bus:["bus-mem"], kind:"mem", scale:"l2",
            meters:[5,20,0,0], title:"Attach full buffer (`_IOFBF`)", body:"Tells stdio: 'Wait until 64 KiB fills up before calling the OS.'", opt:"Turns 100k syscalls into ~40 bulk transfers." },
          { ln: 4, stack:["main()"], cost:"1 ms", cum:1e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[20,0,0,0], title:"Loop 100,000 times", body:"Predictable loop counter in register + Branch/CU.", opt:"Minimal overhead." },
          { ln: 5, stack:["main()","printf()"], cost:"16 ms", cum:17e6, hw:["hw-alu","hw-l2","hw-ram"], bus:["bus-mem","bus-cpu-int"], kind:"cpu", scale:"l2",
            meters:[65,35,0,10], title:"Append lines directly into RAM buffer", body:"Stays in fast user-space memory with almost zero kernel stalls (100× faster!).", opt:"CPU formats text without waiting on devices." },
          { ln: 7, stack:["main()","fflush() → write()"], cost:"1 ms", cum:18e6, hw:["hw-chipset","hw-io","hw-ram"], bus:["bus-chip","bus-io","bus-mem"], kind:"io", scale:"ssd",
            meters:[10,10,0,55], title:"Single bulk flush at the end", body:"One smooth transfer to the console/NIC driver.", opt:"Same batching pattern works for databases and network sockets." }
        ]
      }
    },

    {
      id: "alloc",
      name: "5. Heap malloc/free Churn",
      kind: "mem",
      quiz: {
        hotLn: 4,
        hw: ["ram", "cpu"],
        hint: "Calling malloc() 1 million times inside a loop spends almost all runtime searching free-lists rather than doing work.",
        explanation: "Line 4 calls `malloc(64 * sizeof(int))` in every iteration. Allocator bookkeeping, free-list traversal, and metadata locking waste over 400 ms.",
        optTip: "Allocate the temporary buffer ONCE outside the loop (or on the stack), dropping runtime from 420 ms to 18 ms (23× faster)."
      },
      unopt: {
        title: "malloc_churn.c (Unoptimized — 1M heap allocations)",
        totalLabel: "~420 ms",
        lines: [
          { ln: 1, code: "int main(void) {" },
          { ln: 2, code: "  long total = 0;" },
          { ln: 3, code: "  for (int i = 0; i < 1000000; i++) {" },
          { ln: 4, code: "    int *tmp = malloc(64 * sizeof(int)); // heap!" },
          { ln: 5, code: "    fill_and_sum(tmp, &total);" },
          { ln: 6, code: "    free(tmp); // returns chunk to allocator" },
          { ln: 7, code: "  }" },
          { ln: 8, code: "  printf(\"total=%ld\\n\", total);" },
          { ln: 9, code: "}" }
        ],
        heat: { 2:0, 3:1, 4:3, 5:1, 6:3, 8:0 },
        lineTime: { 2:"1 ns", 3:"2 ms", 4:"245 ms", 5:"18 ms", 6:"155 ms", 8:"80 µs" },
        steps: [
          { ln: 2, stack:["main()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Initialize `total` in a CPU register", body:"`long total = 0;` is stored directly in a CPU register (~0.3 ns).", opt:"Good: keeping accumulators in registers is as fast as hardware gets." },
          { ln: 3, stack:["main()"], cost:"2 ms", cum:2e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,5,0,0], title:"Loop 1 million times", body:"Increments `i` in a register and checks `i < 1000000` in Branch / CU.", opt:"Focus on what happens inside the loop body." },
          { ln: 4, stack:["main()","malloc(256B)"], cost:"245 ms", cum:247e6, hw:["hw-cpu","hw-ram","hw-l2"], bus:["bus-mem","bus-cpu-int"], kind:"mem", scale:"ram",
            meters:[55,95,0,0], title:"HOTSPOT: 1M calls to `malloc()`!", body:"Allocator free-list lookup and metadata locks eat 245 ms.", opt:"Allocate one reusable buffer OUTSIDE the loop!" },
          { ln: 5, stack:["main()","fill_and_sum()"], cost:"18 ms", cum:265e6, hw:["hw-alu","hw-l1"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[60,25,0,0], title:"Actual useful math inside `fill_and_sum()`", body:"The real work takes only 18 ms (< 5% of total runtime)!", opt:"Profilers spot allocator overhead dwarfing real work." },
          { ln: 6, stack:["main()","free()"], cost:"155 ms", cum:420e6, hw:["hw-cpu","hw-ram"], bus:["bus-mem"], kind:"mem", scale:"ram",
            meters:[45,85,0,0], title:"HOTSPOT: 1M calls to `free()`!", body:"Coalescing chunks back into the heap eats another 37% of runtime.", opt:"Reuse a single buffer or arena." },
          { ln: 8, stack:["main()","printf()"], cost:"80 µs", cum:420.08e6, hw:["hw-chipset","hw-io","hw-ram"], bus:["bus-chip","bus-io","bus-mem"], kind:"io", scale:"sys",
            meters:[10,5,0,60], title:"Print final total once", body:"Single summary output at the end.", opt:"Clean and fast." }
        ]
      },
      opt: {
        title: "malloc_reused.c (Optimized — single buffer reused)",
        totalLabel: "~18 ms (23× faster!)",
        lines: [
          { ln: 1, code: "int main(void) {" },
          { ln: 2, code: "  long total = 0;" },
          { ln: 3, code: "  int tmp[64]; // allocated ONCE on stack!" },
          { ln: 4, code: "  for (int i = 0; i < 1000000; i++) {" },
          { ln: 5, code: "    fill_and_sum(tmp, &total);" },
          { ln: 6, code: "  }" },
          { ln: 7, code: "  printf(\"total=%ld\\n\", total);" },
          { ln: 8, code: "}" }
        ],
        heat: { 2:0, 3:0, 4:0, 5:2, 7:0 },
        lineTime: { 2:"1 ns", 3:"1 ns", 4:"2 ms", 5:"16 ms", 7:"80 µs" },
        steps: [
          { ln: 2, stack:["main()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Initialize `total` in a CPU register", body:"Zero-cost register initialization.", opt:"Optimal." },
          { ln: 3, stack:["main()"], cost:"1 ns", cum:2, hw:["hw-l1","hw-reg"], bus:[], kind:"cpu", scale:"l1",
            meters:[10,15,0,0], title:"Reserve 256 bytes ONCE on the stack", body:"Just moves the stack pointer — zero allocator locks.", opt:"For >64 KiB buffers, call `malloc()` once before the loop." },
          { ln: 4, stack:["main()"], cost:"2 ms", cum:2e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,5,0,0], title:"Loop 1 million times", body:"Increments `i` in register and checks `i < 1000000` in Branch / CU.", opt:"Predictable loop branch." },
          { ln: 5, stack:["main()","fill_and_sum()"], cost:"16 ms", cum:18e6, hw:["hw-alu","hw-l1"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[90,20,0,0], title:"100% of time spent on real work!", body:"`tmp` stays hot in L1 cache (23× faster).", opt:"Deterministic speed." },
          { ln: 7, stack:["main()","printf()"], cost:"80 µs", cum:18.08e6, hw:["hw-chipset","hw-io","hw-ram"], bus:["bus-chip","bus-io","bus-mem"], kind:"io", scale:"sys",
            meters:[10,5,0,60], title:"Print final total once", body:"Single summary output.", opt:"Done." }
        ]
      }
    },

    {
      id: "strcat",
      name: "6. O(N²) strcat Rescan",
      kind: "cpu",
      quiz: {
        hotLn: 4,
        hw: ["ram", "l1", "alu"],
        hint: "Because C strings have no length field, strcat() must start at index 0 and walk forward until it sees '\\0'.",
        explanation: "Line 4 calls `strcat()`. By iteration 50,000, it has rescanned over 7.5 Billion bytes just to append 6 bytes (Schlemiel the Painter's algorithm).",
        optTip: "Track the end cursor `len += 6` and use `memcpy(buf + len, ...)` for an instant 2,375× speedup."
      },
      unopt: {
        title: "strcat_loop.c (Unoptimized — rescans from byte 0!)",
        totalLabel: "~950 ms for 50,000 appends",
        lines: [
          { ln: 1, code: "int main(void) {" },
          { ln: 2, code: "  char buf[2000000] = \"\";" },
          { ln: 3, code: "  for (int i = 0; i < 50000; i++) {" },
          { ln: 4, code: "    strcat(buf, \"hello,\"); // scans from index 0!" },
          { ln: 5, code: "  }" },
          { ln: 6, code: "  printf(\"len=%zu\\n\", strlen(buf));" },
          { ln: 7, code: "}" }
        ],
        heat: { 2:0, 3:0, 4:3, 6:1 },
        lineTime: { 2:"1 ms", 3:"1 ms", 4:"947 ms", 6:"1 ms" },
        steps: [
          { ln: 2, stack:["main()"], cost:"1 ms", cum:1e6, hw:["hw-ram","hw-l2"], bus:["bus-mem"], kind:"mem", scale:"ram",
            meters:[10,30,0,0], title:"Reserve 2 MB buffer", body:"Reserves 2 MB string buffer in RAM/stack.", opt:"Buffer size itself is fine." },
          { ln: 3, stack:["main()"], cost:"1 ms", cum:2e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[20,5,0,0], title:"Loop 50,000 times", body:"Increments `i` in register and checks `i < 50000` in Branch / CU.", opt:"Loop counter is tiny." },
          { ln: 4, stack:["main()","strcat()"], cost:"947 ms", cum:949e6, hw:["hw-l1","hw-l2","hw-ram","hw-alu"], bus:["bus-mem","bus-cpu-int"], kind:"mem", scale:"ram",
            meters:[85,80,0,0], title:"HOTSPOT: O(N²) quadratic rescan!", body:"`strcat()` walks from index 0 every time — rescanning 7.5 GB across memory just to append 300 KB!", opt:"Track end pointer `len` and use `memcpy()`." },
          { ln: 6, stack:["main()","strlen() → printf()"], cost:"1 ms", cum:950e6, hw:["hw-l1","hw-l2","hw-chipset","hw-io"], bus:["bus-cpu-int","bus-chip","bus-io"], kind:"io", scale:"sys",
            meters:[25,25,0,50], title:"Scan length and print summary once", body:"`strlen()` scans the 300 KB string once, then `printf()` prints to console.", opt:"If you tracked `len`, you wouldn't even need `strlen()`!" }
        ]
      },
      opt: {
        title: "strcat_cursor.c (Optimized — track end pointer)",
        totalLabel: "~0.4 ms (2,375× faster!)",
        lines: [
          { ln: 1, code: "int main(void) {" },
          { ln: 2, code: "  char buf[2000000];" },
          { ln: 3, code: "  size_t len = 0;" },
          { ln: 4, code: "  for (int i = 0; i < 50000; i++) {" },
          { ln: 5, code: "    memcpy(buf + len, \"hello,\", 6);" },
          { ln: 6, code: "    len += 6; // jump straight to the end!" },
          { ln: 7, code: "  }" },
          { ln: 8, code: "  buf[len] = '\\0';" },
          { ln: 9, code: "}" }
        ],
        heat: { 2:0, 3:0, 4:0, 5:1, 6:0, 8:0 },
        lineTime: { 2:"10 ns", 3:"1 ns", 4:"50 µs", 5:"320 µs", 6:"20 µs", 8:"1 ns" },
        steps: [
          { ln: 2, stack:["main()"], cost:"10 ns", cum:10, hw:["hw-ram"], bus:["bus-mem"], kind:"mem", scale:"ram",
            meters:[5,15,0,0], title:"Reserve 2 MB buffer (uninitialized)", body:"No upfront zero-fill needed.", opt:"Fast reservation." },
          { ln: 3, stack:["main()"], cost:"1 ns", cum:11, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Track length cursor `len = 0` in register", body:"Remembers exact end of string.", opt:"Wrap `(ptr, len, cap)` in a string builder." },
          { ln: 4, stack:["main()"], cost:"50 µs", cum:5e4, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[30,0,0,0], title:"Loop 50,000 times", body:"Register counter + Branch / CU check.", opt:"Clean." },
          { ln: 5, stack:["main()","memcpy()"], cost:"320 µs", cum:3.7e5, hw:["hw-l1","hw-alu"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[70,25,0,0], title:"Write directly at `buf + len`", body:"Copies only 300 KB total (2,375× faster than `strcat`).", opt:"O(1) per append." },
          { ln: 6, stack:["main()"], cost:"20 µs", cum:3.9e5, hw:["hw-reg","hw-alu"], bus:[], kind:"cpu", scale:"reg",
            meters:[20,0,0,0], title:"Advance cursor `len += 6`", body:"Single register add.", opt:"Zero scanning." },
          { ln: 8, stack:["main()"], cost:"1 ns", cum:3.9e5, hw:["hw-l1"], bus:[], kind:"mem", scale:"l1",
            meters:[5,10,0,0], title:"Null-terminate once at the end", body:"Writes `'\\0'` at `buf[len]`.", opt:"Done." }
        ]
      }
    },

    {
      id: "list",
      name: "7. Linked List vs. Contiguous Array",
      kind: "mem",
      quiz: {
        hotLn: 4,
        hw: ["ram", "l3", "l2"],
        hint: "Following p = p->next dereferences pointers scattered in arbitrary heap addresses.",
        explanation: "Line 4 does `p = p->next`. Pointer chasing across scattered heap addresses causes constant ~100 ns DRAM stalls that defeat hardware prefetchers.",
        optTip: "Use contiguous flat arrays `arr[i]` so hardware prefetchers stream 16 ints per 64-byte cache line (61× faster)."
      },
      unopt: {
        title: "linked_list_sum.c (Unoptimized — pointer chasing)",
        totalLabel: "~110 ms for 2M nodes",
        lines: [
          { ln: 1, code: "struct Node { int val; struct Node *next; };" },
          { ln: 2, code: "long sum_list(struct Node *head) {" },
          { ln: 3, code: "  long sum = 0;" },
          { ln: 4, code: "  for (struct Node *p = head; p != NULL; p = p->next) {" },
          { ln: 5, code: "    sum += p->val; // random heap address!" },
          { ln: 6, code: "  }" },
          { ln: 7, code: "  return sum;" },
          { ln: 8, code: "}" }
        ],
        heat: { 3:0, 4:3, 5:2, 7:0 },
        lineTime: { 3:"1 ns", 4:"88 ms", 5:"22 ms", 7:"1 ns" },
        steps: [
          { ln: 3, stack:["main()","sum_list()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Initialize `sum = 0` in register", body:"Lives directly in a CPU register.", opt:"Fast setup." },
          { ln: 4, stack:["main()","sum_list()"], cost:"88 ms", cum:88e6, hw:["hw-ram","hw-l3","hw-l2","hw-l1","hw-cu"], bus:["bus-mem","bus-cpu-int"], kind:"mem", scale:"ram",
            meters:[10,100,0,0], title:"HOTSPOT: Pointer chasing (`p = p->next`) + branch check!", body:"Each `p->next` jumps to an unpredictable heap address (~100 ns DRAM stall) while Branch/CU checks `p != NULL`.", opt:"Use contiguous arrays instead of linked lists." },
          { ln: 5, stack:["main()","sum_list()"], cost:"22 ms", cum:110e6, hw:["hw-alu","hw-l1"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[30,40,0,0], title:"Add `p->val` to `sum`", body:"1 integer add once the node arrives in L1 cache.", opt:"Arithmetic is cheap; waiting on RAM is expensive." },
          { ln: 7, stack:["main()","sum_list()"], cost:"1 ns", cum:110e6, hw:["hw-reg","hw-cu"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,0,0,0], title:"Return `sum`", body:"Returns result in register.", opt:"Done." }
        ]
      },
      opt: {
        title: "array_sum.c (Optimized — contiguous array + SIMD)",
        totalLabel: "~1.8 ms (61× faster!)",
        lines: [
          { ln: 1, code: "long sum_array(const int *arr, size_t n) {" },
          { ln: 2, code: "  long sum = 0;" },
          { ln: 3, code: "  for (size_t i = 0; i < n; i++) {" },
          { ln: 4, code: "    sum += arr[i]; // stride 1 + prefetch + SIMD!" },
          { ln: 5, code: "  }" },
          { ln: 6, code: "  return sum;" },
          { ln: 7, code: "}" }
        ],
        heat: { 2:0, 3:0, 4:2, 6:0 },
        lineTime: { 2:"1 ns", 3:"0.2 ms", 4:"1.6 ms", 6:"1 ns" },
        steps: [
          { ln: 2, stack:["main()","sum_array()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Initialize `sum = 0` in register", body:"Register accumulator.", opt:"Optimal." },
          { ln: 3, stack:["main()","sum_array()"], cost:"0.2 ms", cum:2e5, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[30,0,0,0], title:"Vectorized loop over `n` elements", body:"Predictable counter + Branch / CU.", opt:"Hardware prefetcher predicts stride-1 reads." },
          { ln: 4, stack:["main()","sum_array()"], cost:"1.6 ms", cum:1.8e6, hw:["hw-l1","hw-l2","hw-alu"], bus:["bus-mem","bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[85,45,0,0], title:"Sequential cache-line streaming + SIMD", body:"Each 64-byte line holds 16 ints (61× faster).", opt:"Contiguous layout wins." },
          { ln: 6, stack:["main()","sum_array()"], cost:"1 ns", cum:1.8e6, hw:["hw-reg","hw-cu"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,0,0,0], title:"Return `sum`", body:"Returns result in register.", opt:"Done." }
        ]
      }
    },

    {
      id: "false",
      name: "8. Multicore False Sharing",
      kind: "disk",
      quiz: {
        hotLn: 4,
        hw: ["l3", "l2", "l1"],
        hint: "Are variables `c.a` and `c.b` located in the same 64-byte cache line? What happens when two cores write to the same line?",
        explanation: "Line 4 & Line 7 modify `c.a` and `c.b`. Because both variables reside inside the SAME 64-byte cache line, Core 0 and Core 1 constantly invalidate each other's L1 cache (cache-line ping-pong)!",
        optTip: "Use `alignas(64)` padding or accumulate in a thread-local register variable and store once at completion (9.7× faster)."
      },
      unopt: {
        title: "false_sharing.c (Unoptimized — shared 64B cache line)",
        totalLabel: "~310 ms (2 threads fighting!)",
        lines: [
          { ln: 1, code: "struct Counters { long a; long b; }; // same 64B line!" },
          { ln: 2, code: "struct Counters c = {0, 0};" },
          { ln: 3, code: "void *worker_a(void *_) {" },
          { ln: 4, code: "  for (long i = 0; i < 50000000; i++) c.a++; // ping-pong!" },
          { ln: 5, code: "}" },
          { ln: 6, code: "void *worker_b(void *_) {" },
          { ln: 7, code: "  for (long i = 0; i < 50000000; i++) c.b++; // ping-pong!" },
          { ln: 8, code: "}" }
        ],
        heat: { 2:0, 4:3, 7:3 },
        lineTime: { 2:"10 ns", 4:"310 ms", 7:"310 ms" },
        steps: [
          { ln: 2, stack:["main()"], cost:"10 ns", cum:10, hw:["hw-ram"], bus:["bus-mem"], kind:"mem", scale:"ram",
            meters:[5,15,0,0], title:"Allocate global `Counters c`", body:"Both `c.a` and `c.b` sit side-by-side inside the same 64-byte cache line.", opt:"Separate fields by 64 bytes if multiple threads write to them." },
          { ln: 4, stack:["thread_A","worker_a()"], cost:"310 ms", cum:310e6, hw:["hw-l1","hw-l2","hw-l3","hw-cu","hw-alu"], bus:["bus-cpu-int","bus-mem"], kind:"disk", scale:"l3",
            meters:[40,100,0,0], title:"HOTSPOT: Cache-line invalidation on Core 0!", body:"Core 0 increments `c.a` while Core 1 invalidates the same 64-byte line via L3 cache.", opt:"Pad struct with `alignas(64)`." },
          { ln: 7, stack:["thread_B","worker_b()"], cost:"310 ms", cum:310e6, hw:["hw-l1","hw-l2","hw-l3","hw-cu","hw-alu"], bus:["bus-cpu-int","bus-mem"], kind:"disk", scale:"l3",
            meters:[40,100,0,0], title:"HOTSPOT: Core 1 steals the cache line right back!", body:"Two threads end up slower than 1 thread due to cache-line ping-pong.", opt:"Accumulate in a local variable first!" }
        ]
      },
      opt: {
        title: "no_false_sharing.c (Optimized — alignas(64) padding)",
        totalLabel: "~32 ms (9.7× faster!)",
        lines: [
          { ln: 1, code: "#include <stdalign.h>" },
          { ln: 2, code: "struct Counters {" },
          { ln: 3, code: "  alignas(64) long a; // own 64-byte cache line" },
          { ln: 4, code: "  alignas(64) long b; // own 64-byte cache line" },
          { ln: 5, code: "};" },
          { ln: 6, code: "void *worker_a(void *_) {" },
          { ln: 7, code: "  long local = 0;" },
          { ln: 8, code: "  for (long i = 0; i < 50000000; i++) local++;" },
          { ln: 9, code: "  c.a = local; // write ONCE at the end!" },
          { ln:10, code: "}" }
        ],
        heat: { 3:0, 4:0, 7:0, 8:2, 9:0 },
        lineTime: { 7:"1 ns", 8:"32 ms", 9:"10 ns" },
        steps: [
          { ln: 7, stack:["thread_A","worker_a()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Create thread-local `local = 0` in register", body:"Private to Core 0 — zero sharing with Core 1.", opt:"Best pattern for per-thread counters." },
          { ln: 8, stack:["thread_A","worker_a()"], cost:"32 ms", cum:32e6, hw:["hw-reg","hw-alu","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[100,0,0,0], title:"Full parallel speed with zero cache bouncing!", body:"Both cores run independently in registers + ALU + Branch/CU (9.7× faster).", opt:"Zero L3 coherence traffic." },
          { ln: 9, stack:["thread_A","worker_a()"], cost:"10 ns", cum:32e6, hw:["hw-l1"], bus:["bus-mem"], kind:"mem", scale:"l1",
            meters:[10,15,0,0], title:"Write final sum to `c.a` ONCE", body:"Stores into Core 0's own 64-byte cache line (`alignas(64)`).", opt:"Done." }
        ]
      }
    },

    {
      id: "eval_str_find",
      name: "9. [Quiz] Repeated Substring Scan",
      kind: "cpu",
      isQuiz: true,
      quiz: {
        hotLn: 5,
        hw: ["ram", "l1", "alu"],
        hint: "Inside the loop, strstr() scans the entire 500KB text from index 0 on every iteration!",
        explanation: "Line 5 repeatedly scans 500,000 bytes from the very beginning of the document in every step, causing severe O(N*M) cache thrashing across L3 and RAM.",
        optTip: "Advance the search pointer p = strstr(p + 1, ...) so each character is checked once (O(N)), or use Boyer-Moore/KMP algorithm."
      },
      unopt: {
        title: "eval_scan_text.c (Find keyword occurrences in 500KB document)",
        totalLabel: "~840 ms for 5,000 matches",
        lines: [
          { ln: 1, code: "int count_matches(const char *doc, const char *word) {" },
          { ln: 2, code: "  int count = 0;" },
          { ln: 3, code: "  size_t doc_len = strlen(doc);" },
          { ln: 4, code: "  for (int i = 0; i < 5000; i++) {" },
          { ln: 5, code: "    if (strstr(doc, word) != NULL) { // scans from index 0 every time!" },
          { ln: 6, code: "      count++;" },
          { ln: 7, code: "    }" },
          { ln: 8, code: "  }" },
          { ln: 9, code: "  return count;" },
          { ln:10, code: "}" }
        ],
        heat: { 2:0, 3:1, 4:1, 5:3, 6:0, 9:0 },
        lineTime: { 2:"1 ns", 3:"40 µs", 4:"1 ms", 5:"838 ms", 6:"10 µs", 9:"1 ns" },
        steps: [
          { ln: 2, stack:["count_matches()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Initialize counter in register", body:"Variable `count = 0` lives in a fast CPU register.", opt:"Optimal." },
          { ln: 3, stack:["count_matches()","strlen()"], cost:"40 µs", cum:4e4, hw:["hw-l1","hw-l2","hw-alu"], bus:["bus-cpu-int"], kind:"mem", scale:"l2",
            meters:[40,60,0,0], title:"Calculate document length", body:"Scans 500KB text once across L2 cache.", opt:"Normal pre-check." },
          { ln: 4, stack:["count_matches()"], cost:"1 ms", cum:1.04e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[30,5,0,0], title:"Loop 5,000 search iterations", body:"Increments `i` in register and checks `i < 5000` in Branch / CU.", opt:"Focus on the inner search call." },
          { ln: 5, stack:["count_matches()","strstr()"], cost:"838 ms", cum:839e6, hw:["hw-ram","hw-l1","hw-alu","hw-cu"], bus:["bus-mem","bus-cpu-int"], kind:"cpu", scale:"ram",
            meters:[90,85,0,0], title:"HOTSPOT: 5,000 rescans from index 0!", body:"Each call scans 500,000 bytes from scratch across RAM (2.5 GB total scanned!).", opt:"Advance search cursor so you only scan through the document once!" },
          { ln: 6, stack:["count_matches()"], cost:"10 µs", cum:839.01e6, hw:["hw-reg","hw-alu"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Increment match count", body:"Register addition when match is found.", opt:"Almost free." },
          { ln: 9, stack:["count_matches()"], cost:"1 ns", cum:839.01e6, hw:["hw-reg","hw-cu"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,0,0,0], title:"Return total count", body:"Returns result in register.", opt:"Clean exit." }
        ]
      },
      opt: {
        title: "eval_scan_text_fast.c (Linear cursor scan)",
        totalLabel: "~0.6 ms (1,400× faster!)",
        lines: [
          { ln: 1, code: "int count_matches_fast(const char *doc, const char *word) {" },
          { ln: 2, code: "  int count = 0;" },
          { ln: 3, code: "  size_t wlen = strlen(word);" },
          { ln: 4, code: "  const char *p = doc;" },
          { ln: 5, code: "  while ((p = strstr(p, word)) != NULL) {" },
          { ln: 6, code: "    count++;" },
          { ln: 7, code: "    p += wlen; // advance cursor forward!" },
          { ln: 8, code: "  }" },
          { ln: 9, code: "  return count;" },
          { ln:10, code: "}" }
        ],
        heat: { 2:0, 3:0, 4:0, 5:2, 6:0, 7:0, 9:0 },
        lineTime: { 2:"1 ns", 3:"10 ns", 4:"1 ns", 5:"0.55 ms", 6:"10 µs", 7:"10 µs", 9:"1 ns" },
        steps: [
          { ln: 2, stack:["count_matches_fast()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Initialize `count = 0` in register", body:"Register setup.", opt:"Optimal." },
          { ln: 3, stack:["count_matches_fast()"], cost:"10 ns", cum:11, hw:["hw-reg","hw-l1"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,5,0,0], title:"Measure keyword length once", body:"Stays in CPU register.", opt:"Reused to advance cursor." },
          { ln: 4, stack:["count_matches_fast()"], cost:"1 ns", cum:12, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Initialize scanning pointer `p`", body:"Points to document start.", opt:"Optimal pointer traversal." },
          { ln: 5, stack:["count_matches_fast()","strstr()"], cost:"0.55 ms", cum:5.5e5, hw:["hw-l1","hw-l2","hw-alu","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[80,30,0,0], title:"Single pass streaming through document", body:"Processes the 500KB string once (1,400× faster!).", opt:"Optimal streaming search." },
          { ln: 6, stack:["count_matches_fast()"], cost:"10 µs", cum:5.6e5, hw:["hw-reg","hw-alu"], bus:[], kind:"cpu", scale:"reg",
            meters:[15,0,0,0], title:"Increment `count`", body:"Register increment.", opt:"Fast." },
          { ln: 7, stack:["count_matches_fast()"], cost:"10 µs", cum:5.7e5, hw:["hw-reg","hw-alu"], bus:[], kind:"cpu", scale:"reg",
            meters:[20,0,0,0], title:"Advance cursor by keyword length", body:"Pointer jump skips rescanning previous bytes.", opt:"Guarantees O(N) complexity." },
          { ln: 9, stack:["count_matches_fast()"], cost:"1 ns", cum:5.7e5, hw:["hw-reg","hw-cu"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,0,0,0], title:"Return total matches", body:"Returns in register.", opt:"Done." }
        ]
      }
    }
  ],

  go: [
    {
      id: "go_mem",
      name: "1. Slice Traversal & Bounds Checking",
      kind: "mem",
      quiz: {
        hotLn: 6,
        hw: ["ram", "l1", "cu"],
        hint: "In Go, nested loops with column indexing on flat slices cause both cache misses and runtime bounds checking.",
        explanation: "Line 6 accesses `b[k*n + j]`. This strided access causes L3/RAM cache misses while Go's runtime verifies indices remain in slice capacity.",
        optTip: "Pre-slice row pointers (sub-slices) to hoist bounds checks out of inner loops and achieve stride-1 cache hits."
      },
      unopt: {
        title: "matmul.go (Naive column jumps in Go)",
        totalLabel: "7,056 ms (our measured Go benchmark!)",
        lines: [
          { ln: 1, code: "func matmulNaive(a, b, c []float64, n int) {" },
          { ln: 2, code: "  for i := 0; i < n; i++ {" },
          { ln: 3, code: "    for j := 0; j < n; j++ {" },
          { ln: 4, code: "      sum := 0.0" },
          { ln: 5, code: "      for k := 0; k < n; k++ {" },
          { ln: 6, code: "        sum += a[i*n+k] * b[k*n+j] // bounds checks + 8KB stride!" },
          { ln: 7, code: "      }" },
          { ln: 8, code: "      c[i*n+j] = sum" },
          { ln: 9, code: "    }" },
          { ln:10, code: "  }" },
          { ln:11, code: "}" }
        ],
        heat: { 2:0, 3:1, 4:0, 5:1, 6:3, 8:1 },
        lineTime: { 2:"1 ms", 3:"4 ms", 4:"1 ms", 5:"12 ms", 6:"7,028 ms", 8:"10 ms" },
        steps: [
          { ln: 2, stack:["main()","matmulNaive()"], cost:"1 ms", cum:1e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[20,5,0,0], title:"Outer row loop `i`", body:"Iterates `i` from `0..n-1` using register + Branch / CU.", opt:"Outer loop is cheap." },
          { ln: 3, stack:["main()","matmulNaive()"], cost:"4 ms", cum:5e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,5,0,0], title:"Middle column loop `j`", body:"Iterates `j` across columns.", opt:"Counter stays in register." },
          { ln: 4, stack:["main()","matmulNaive()"], cost:"1 ms", cum:6e6, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[15,0,0,0], title:"Initialize `sum := 0.0`", body:"Zeroes float64 accumulator in register.", opt:"Fast." },
          { ln: 5, stack:["main()","matmulNaive()"], cost:"12 ms", cum:18e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[40,5,0,0], title:"Inner loop `k` (1B iterations)", body:"Increments `k` and checks `k < n` in Branch / CU.", opt:"Focus optimization inside this loop." },
          { ln: 6, stack:["main()","matmulNaive()"], cost:"7,028 ms", cum:7046e6, hw:["hw-ram","hw-l3","hw-l1","hw-cu","hw-alu"], bus:["bus-mem","bus-cpu-int"], kind:"mem", scale:"ram",
            meters:[18,98,0,0], title:"HOTSPOT: 8KB memory stride + Go slice bounds checking",
            body:"Column-wise read stalls CPU on DRAM lines while Go compiler checks slice bounds in Branch / CU.",
            opt:"Reorder loops to i-k-j and pre-slice row blocks to eliminate bounds checks." },
          { ln: 8, stack:["main()","matmulNaive()"], cost:"10 ms", cum:7056e6, hw:["hw-l1","hw-ram"], bus:["bus-mem"], kind:"mem", scale:"l1",
            meters:[20,40,0,0], title:"Store `sum` into `c[i*n+j]`", body:"Writes result once per `(i, j)` pair.", opt:"Verify with checksum." }
        ]
      },
      opt: {
        title: "matmul_ikj.go (Reordered sub-slices in Go)",
        totalLabel: "786 ms (9× faster!)",
        lines: [
          { ln: 1, code: "func matmulIKJ(a, b, c []float64, n int) {" },
          { ln: 2, code: "  for i := 0; i < n; i++ {" },
          { ln: 3, code: "    ci := c[i*n : i*n+n] // bounds check hoisted!" },
          { ln: 4, code: "    for k := 0; k < n; k++ {" },
          { ln: 5, code: "      aik := a[i*n+k]" },
          { ln: 6, code: "      bk := b[k*n : k*n+n]" },
          { ln: 7, code: "      for j := 0; j < n; j++ {" },
          { ln: 8, code: "        ci[j] += aik * bk[j] // stride 1 sequential!" },
          { ln: 9, code: "      }" },
          { ln:10, code: "    }" },
          { ln:11, code: "  }" },
          { ln:12, code: "}" }
        ],
        heat: { 2:0, 3:1, 4:0, 5:0, 6:1, 7:1, 8:2 },
        lineTime: { 2:"1 ms", 3:"4 ms", 4:"2 ms", 5:"1 ms", 6:"8 ms", 7:"10 ms", 8:"760 ms" },
        steps: [
          { ln: 2, stack:["main()","matmulIKJ()"], cost:"1 ms", cum:1e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[20,5,0,0], title:"Outer loop `i`", body:"Walks rows of `A` and `C`.", opt:"Fast." },
          { ln: 3, stack:["main()","matmulIKJ()"], cost:"4 ms", cum:5e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,10,0,0], title:"Pre-slice row `ci` (hoists bounds check!)", body:"Go checks slice bounds once per row instead of inside the inner loop.", opt:"Great Go optimization idiom." },
          { ln: 4, stack:["main()","matmulIKJ()"], cost:"2 ms", cum:7e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,5,0,0], title:"Middle loop `k`", body:"Iterates `k` across shared inner dimension.", opt:"Enables sequential `j` below." },
          { ln: 5, stack:["main()","matmulIKJ()"], cost:"1 ms", cum:8e6, hw:["hw-reg","hw-l1"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[30,15,0,0], title:"Hoist `aik` into register", body:"Reused across entire row `j`.", opt:"Register-resident scalar." },
          { ln: 6, stack:["main()","matmulIKJ()"], cost:"8 ms", cum:16e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[30,10,0,0], title:"Pre-slice row `bk`", body:"Hoists bounds check for `B`.", opt:"Keeps inner loop clean." },
          { ln: 7, stack:["main()","matmulIKJ()"], cost:"10 ms", cum:26e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[45,5,0,0], title:"Inner stride-1 loop `j`", body:"Loops sequentially across contiguous elements.", opt:"Hardware prefetcher shines here." },
          { ln: 8, stack:["main()","matmulIKJ()"], cost:"760 ms", cum:786e6, hw:["hw-l1","hw-l2","hw-alu"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[88,40,0,0], title:"Sequential slice reads in L1/L2 cache", body:"Streams memory sequentially (9× faster than naive).", opt:"Profile with `go tool pprof -http=:8080`." }
        ]
      }
    },

    {
      id: "go_gc",
      name: "2. Goroutine GC & Escape to Heap",
      kind: "mem",
      quiz: {
        hotLn: 5,
        hw: ["ram", "cpu"],
        hint: "Returning a pointer or passing an interface forces the Go runtime compiler to escape variables from stack to heap, triggering garbage collection.",
        explanation: "Line 5 does `&Metric{...}` inside a loop. This escapes to heap memory, creating 10 million heap objects that trigger frequent Go Garbage Collector pauses.",
        optTip: "Pass by value on the stack or use `sync.Pool` to reuse object instances without GC pressure."
      },
      unopt: {
        title: "escape_analysis.go (Heap allocations & GC pauses)",
        totalLabel: "~1,450 ms for 10M events",
        lines: [
          { ln: 1, code: "type Metric struct { ID int; Val float64 }" },
          { ln: 2, code: "func processEvents(n int) float64 {" },
          { ln: 3, code: "  sum := 0.0" },
          { ln: 4, code: "  for i := 0; i < n; i++ {" },
          { ln: 5, code: "    m := &Metric{ID: i, Val: float64(i) * 1.5} // escapes to heap!" },
          { ln: 6, code: "    sum += record(m)" },
          { ln: 7, code: "  }" },
          { ln: 8, code: "  return sum" },
          { ln: 9, code: "}" }
        ],
        heat: { 3:0, 4:1, 5:3, 6:1, 8:0 },
        lineTime: { 3:"1 ns", 4:"4 ms", 5:"1,280 ms", 6:"160 ms", 8:"1 ns" },
        steps: [
          { ln: 3, stack:["processEvents()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Initialize `sum := 0.0` in register", body:"Accumulator sits in a CPU register.", opt:"Fast." },
          { ln: 4, stack:["processEvents()"], cost:"4 ms", cum:4e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,5,0,0], title:"Loop 10 million events", body:"Increments `i` and checks `i < n` in Branch / CU.", opt:"Loop itself is cheap." },
          { ln: 5, stack:["processEvents()","runtime.newobject()"], cost:"1,280 ms", cum:1284e6, hw:["hw-ram","hw-cpu"], bus:["bus-mem"], kind:"mem", scale:"ram",
            meters:[45,98,0,0], title:"HOTSPOT: 10M heap allocations & GC mark/sweep!", body:"Taking `&Metric{...}` escapes to the heap, triggering Go GC background workers and RAM traffic.", opt:"Inspect with `go build -gcflags='-m'`." },
          { ln: 6, stack:["processEvents()","record()"], cost:"160 ms", cum:1444e6, hw:["hw-alu","hw-l1","hw-ram","hw-cu"], bus:["bus-mem","bus-cpu-int"], kind:"mem", scale:"l2",
            meters:[40,55,0,0], title:"Dereference pointer `m` and add to `sum`", body:"Reads `m.Val` from heap memory and adds in ALU.", opt:"Pass struct by value to stay on stack." },
          { ln: 8, stack:["processEvents()"], cost:"1 ns", cum:1444e6, hw:["hw-reg","hw-cu"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,0,0,0], title:"Return `sum`", body:"Returns final float64 in register.", opt:"Done." }
        ]
      },
      opt: {
        title: "stack_value.go (Zero-allocation stack values)",
        totalLabel: "~22 ms (65× faster!)",
        lines: [
          { ln: 1, code: "type Metric struct { ID int; Val float64 }" },
          { ln: 2, code: "func processEventsFast(n int) float64 {" },
          { ln: 3, code: "  sum := 0.0" },
          { ln: 4, code: "  for i := 0; i < n; i++ {" },
          { ln: 5, code: "    m := Metric{ID: i, Val: float64(i) * 1.5} // stays on stack!" },
          { ln: 6, code: "    sum += recordVal(m)" },
          { ln: 7, code: "  }" },
          { ln: 8, code: "  return sum" },
          { ln: 9, code: "}" }
        ],
        heat: { 3:0, 4:1, 5:1, 6:1, 8:0 },
        lineTime: { 3:"1 ns", 4:"4 ms", 5:"9 ms", 6:"9 ms", 8:"1 ns" },
        steps: [
          { ln: 3, stack:["processEventsFast()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Initialize `sum := 0.0`", body:"Register accumulator.", opt:"Optimal." },
          { ln: 4, stack:["processEventsFast()"], cost:"4 ms", cum:4e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[30,0,0,0], title:"Loop 10 million times", body:"Register counter + Branch / CU.", opt:"Fast." },
          { ln: 5, stack:["processEventsFast()"], cost:"9 ms", cum:13e6, hw:["hw-reg","hw-l1","hw-alu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[85,15,0,0], title:"Zero heap allocation — local stack struct", body:"Allocated instantly in CPU registers/L1 stack without GC involvement.", opt:"65× speedup with clean Go code." },
          { ln: 6, stack:["processEventsFast()","recordVal()"], cost:"9 ms", cum:22e6, hw:["hw-alu","hw-reg"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[80,10,0,0], title:"Add value in ALU", body:"No pointer indirection needed.", opt:"Pure register/L1 speed." },
          { ln: 8, stack:["processEventsFast()"], cost:"1 ns", cum:22e6, hw:["hw-reg","hw-cu"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,0,0,0], title:"Return `sum`", body:"Clean return.", opt:"Done." }
        ]
      }
    },

    {
      id: "eval_go_chan",
      name: "3. [Quiz] Unbuffered Channel Lock Contention",
      kind: "io",
      isQuiz: true,
      quiz: {
        hotLn: 5,
        hw: ["cu", "ram"],
        hint: "Sending into an unbuffered channel (`ch <- item`) blocks the sending goroutine until a receiver is ready, forcing context switching.",
        explanation: "Line 5 does `ch <- val` on an unbuffered channel. Because capacity is 0, every single send forces the Go scheduler to park and wake goroutines across OS threads (~1 µs overhead per item)!",
        optTip: "Use a buffered channel `make(chan int, 1000)` or batch items into slice chunks to avoid scheduler thrashing."
      },
      unopt: {
        title: "eval_channels.go (Unbuffered channel ping-pong)",
        totalLabel: "~680 ms for 500,000 items",
        lines: [
          { ln: 1, code: "func streamEvents(items []int) {" },
          { ln: 2, code: "  ch := make(chan int) // UNBUFFERED channel!" },
          { ln: 3, code: "  go consumer(ch)" },
          { ln: 4, code: "  for _, val := range items {" },
          { ln: 5, code: "    ch <- val // blocks and yields thread every item!" },
          { ln: 6, code: "  }" },
          { ln: 7, code: "  close(ch)" },
          { ln: 8, code: "}" }
        ],
        heat: { 2:0, 3:0, 4:1, 5:3, 7:0 },
        lineTime: { 2:"200 ns", 3:"1 µs", 4:"2 ms", 5:"675 ms", 7:"10 µs" },
        steps: [
          { ln: 2, stack:["streamEvents()"], cost:"200 ns", cum:200, hw:["hw-ram"], bus:["bus-mem"], kind:"mem", scale:"ram",
            meters:[10,20,0,0], title:"Allocate unbuffered channel (capacity 0)", body:"Channel has no internal buffer, so sender and receiver must rendezvous on every item.", opt:"Give channels a buffer capacity when throughput matters." },
          { ln: 3, stack:["streamEvents()","runtime.newproc()"], cost:"1 µs", cum:1200, hw:["hw-cu","hw-ram"], bus:["bus-mem"], kind:"io", scale:"sys",
            meters:[15,20,0,25], title:"Spawn consumer goroutine", body:"Creates a lightweight 2 KB goroutine stack in RAM and schedules it.", opt:"Spawning goroutines once is cheap." },
          { ln: 4, stack:["streamEvents()"], cost:"2 ms", cum:2e6, hw:["hw-reg","hw-cu","hw-l1"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[25,15,0,0], title:"Range loop over `items` slice", body:"Reads `val` sequentially from `items` in L1 cache and checks loop end in Branch / CU.", opt:"Sequential slice iteration is fast." },
          { ln: 5, stack:["streamEvents()","runtime.chansend()"], cost:"675 ms", cum:677e6, hw:["hw-cu","hw-ram","hw-chipset"], bus:["bus-cpu-int","bus-mem"], kind:"io", scale:"sys",
            meters:[35,60,0,85], title:"HOTSPOT: 500k context switches on unbuffered channel!", body:"Sender parks, Go scheduler switches context, receiver unparks — 675 ms wasted.", opt:"Use buffered channel to eliminate 99% of scheduling pauses." },
          { ln: 7, stack:["streamEvents()","close()"], cost:"10 µs", cum:677.01e6, hw:["hw-ram","hw-cu"], bus:["bus-mem"], kind:"io", scale:"sys",
            meters:[10,10,0,20], title:"Close channel", body:"Signals consumer that no more items will arrive.", opt:"Done." }
        ]
      },
      opt: {
        title: "eval_channels_buffered.go (Batch buffered channel)",
        totalLabel: "~14 ms (48× faster!)",
        lines: [
          { ln: 1, code: "func streamEventsFast(items []int) {" },
          { ln: 2, code: "  ch := make(chan int, 4096) // 4096 buffer capacity!" },
          { ln: 3, code: "  go consumer(ch)" },
          { ln: 4, code: "  for _, val := range items {" },
          { ln: 5, code: "    ch <- val // non-blocking memory write!" },
          { ln: 6, code: "  }" },
          { ln: 7, code: "  close(ch)" },
          { ln: 8, code: "}" }
        ],
        heat: { 2:0, 3:0, 4:1, 5:1, 7:0 },
        lineTime: { 2:"500 ns", 3:"1 µs", 4:"2 ms", 5:"11 ms", 7:"10 µs" },
        steps: [
          { ln: 2, stack:["streamEventsFast()"], cost:"500 ns", cum:500, hw:["hw-ram","hw-l2"], bus:["bus-mem"], kind:"mem", scale:"ram",
            meters:[10,25,0,0], title:"Allocate 4096-slot ring buffer", body:"Creates a 32 KiB ring buffer in RAM/L2 cache.", opt:"Fits comfortably in L2 cache." },
          { ln: 3, stack:["streamEventsFast()","runtime.newproc()"], cost:"1 µs", cum:1500, hw:["hw-cu","hw-ram"], bus:["bus-mem"], kind:"io", scale:"sys",
            meters:[15,20,0,20], title:"Spawn consumer goroutine", body:"Runs concurrently with producer.", opt:"Good." },
          { ln: 4, stack:["streamEventsFast()"], cost:"2 ms", cum:2e6, hw:["hw-reg","hw-cu","hw-l1"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[30,15,0,0], title:"Range loop over `items`", body:"Sequential read in L1 cache.", opt:"Fast." },
          { ln: 5, stack:["streamEventsFast()"], cost:"11 ms", cum:13e6, hw:["hw-l1","hw-l2"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[80,20,0,10], title:"Smooth ring-buffer writes", body:"Batches items in L2 cache without goroutine parking (48× faster).", opt:"High throughput." },
          { ln: 7, stack:["streamEventsFast()","close()"], cost:"10 µs", cum:13.01e6, hw:["hw-ram","hw-cu"], bus:["bus-mem"], kind:"io", scale:"sys",
            meters:[10,10,0,15], title:"Close channel", body:"Signals consumer to drain remaining items and exit.", opt:"Done." }
        ]
      }
    }
  ],

  rust: [
    {
      id: "rust_bounds",
      name: "1. Vec Indexing vs. Iterators",
      kind: "cpu",
      quiz: {
        hotLn: 6,
        hw: ["cu", "alu", "l1"],
        hint: "Rust checks array bounds on indexed slice accesses `vec[j]` unless the compiler can prove bounds or you use iterators.",
        explanation: "Line 6 uses indexing `c[i*n + j] += ...`. Rust inserts safety bounds checks which can inhibit full SIMD loop auto-vectorization.",
        optTip: "Use slice chunks or `.iter_mut().zip(b)` which proves bounds at compile-time and unlocks AVX2 auto-vectorization."
      },
      unopt: {
        title: "matmul_indexed.rs (Indexed accesses with bounds checking)",
        totalLabel: "582 ms (our measured Rust ikj!)",
        lines: [
          { ln: 1, code: "fn matmul_ikj(a: &[f64], b: &[f64], c: &mut [f64], n: usize) {" },
          { ln: 2, code: "  for i in 0..n {" },
          { ln: 3, code: "    for k in 0..n {" },
          { ln: 4, code: "      let aik = a[i * n + k];" },
          { ln: 5, code: "      for j in 0..n {" },
          { ln: 6, code: "        c[i * n + j] += aik * b[k * n + j]; // bounds checks!" },
          { ln: 7, code: "      }" },
          { ln: 8, code: "    }" },
          { ln: 9, code: "  }" },
          { ln:10, code: "}" }
        ],
        heat: { 2:0, 3:0, 4:1, 5:1, 6:3 },
        lineTime: { 2:"1 ms", 3:"2 ms", 4:"12 ms", 5:"15 ms", 6:"550 ms" },
        steps: [
          { ln: 2, stack:["main()","matmul_ikj()"], cost:"1 ms", cum:1e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[20,5,0,0], title:"Outer row loop `i in 0..n`", body:"Counter `i` stays in register; loop condition checked in Branch / CU.", opt:"Fast." },
          { ln: 3, stack:["main()","matmul_ikj()"], cost:"2 ms", cum:3e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,5,0,0], title:"Middle loop `k in 0..n`", body:"Iterates `k` across columns of `A`.", opt:"Loop order `i-k-j` is cache-friendly." },
          { ln: 4, stack:["main()","matmul_ikj()"], cost:"12 ms", cum:15e6, hw:["hw-reg","hw-l1","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[35,15,0,0], title:"Hoist `aik = a[i * n + k]`", body:"Reads `a` from L1 cache into a register (with bounds check).", opt:"Scalar reused across inner loop." },
          { ln: 5, stack:["main()","matmul_ikj()"], cost:"15 ms", cum:30e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[45,5,0,0], title:"Inner loop `j in 0..n` (1B iterations)", body:"Increments `j` in register and checks `j < n` in Branch / CU.", opt:"Indexing inside this loop blocks full SIMD." },
          { ln: 6, stack:["main()","matmul_ikj()"], cost:"550 ms", cum:580e6, hw:["hw-cu","hw-alu","hw-l1"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[90,25,0,0], title:"HOTSPOT: Indexed inner loop with slice bounds checks", body:"Rust verifies `i*n+j` and `k*n+j` are in bounds in Branch / CU. Without `target-cpu=native`, SIMD uses SSE2 only.", opt:"Compile with `RUSTFLAGS='-C target-cpu=native'` and use slice iterators." }
        ]
      },
      opt: {
        title: "matmul_iter.rs (Zero-cost iterator with SIMD)",
        totalLabel: "145 ms (4× faster!)",
        lines: [
          { ln: 1, code: "fn matmul_iter(a: &[f64], b: &[f64], c: &mut [f64], n: usize) {" },
          { ln: 2, code: "  for i in 0..n {" },
          { ln: 3, code: "    let c_row = &mut c[i * n..i * n + n];" },
          { ln: 4, code: "    for k in 0..n {" },
          { ln: 5, code: "      let aik = a[i * n + k];" },
          { ln: 6, code: "      let b_row = &b[k * n..k * n + n];" },
          { ln: 7, code: "      for (c_elem, &b_val) in c_row.iter_mut().zip(b_row) {" },
          { ln: 8, code: "        *c_elem += aik * b_val; // zero bounds check + AVX2!" },
          { ln: 9, code: "      }" },
          { ln:10, code: "    }" },
          { ln:11, code: "  }" },
          { ln:12, code: "}" }
        ],
        heat: { 2:0, 3:1, 4:0, 5:0, 6:1, 7:1, 8:2 },
        lineTime: { 2:"0.5 ms", 3:"2 ms", 4:"1 ms", 5:"1 ms", 6:"2 ms", 7:"4 ms", 8:"135 ms" },
        steps: [
          { ln: 2, stack:["main()","matmul_iter()"], cost:"0.5 ms", cum:0.5e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[20,5,0,0], title:"Outer loop `i in 0..n`", body:"Walks matrix rows.", opt:"Fast." },
          { ln: 3, stack:["main()","matmul_iter()"], cost:"2 ms", cum:2.5e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,10,0,0], title:"Pre-slice `c_row` once per row", body:"Proves slice length to LLVM once outside inner loop.", opt:"Idiomatic zero-bounds-check Rust." },
          { ln: 4, stack:["main()","matmul_iter()"], cost:"1 ms", cum:3.5e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,5,0,0], title:"Middle loop `k in 0..n`", body:"Iterates `k`.", opt:"Clean." },
          { ln: 5, stack:["main()","matmul_iter()"], cost:"1 ms", cum:4.5e6, hw:["hw-reg","hw-l1"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[30,10,0,0], title:"Hoist `aik` into register", body:"Scalar broadcast for SIMD.", opt:"Fast." },
          { ln: 6, stack:["main()","matmul_iter()"], cost:"2 ms", cum:6.5e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,10,0,0], title:"Pre-slice `b_row` once per `k`", body:"Gives LLVM exact slice length.", opt:"Eliminates inner checks." },
          { ln: 7, stack:["main()","matmul_iter()"], cost:"4 ms", cum:10.5e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[45,10,0,0], title:"Zip iterators `c_row.iter_mut().zip(b_row)`", body:"LLVM fuses iterator and unrolls loop without bounds checks.", opt:"Zero-cost abstraction." },
          { ln: 8, stack:["main()","matmul_iter()"], cost:"135 ms", cum:145.5e6, hw:["hw-alu","hw-l1","hw-reg"], bus:["bus-cpu-int"], kind:"cpu", scale:"l1",
            meters:[98,20,0,0], title:"Vectorized iterator FMA in AVX registers", body:"Zero bounds checks + full AVX2 SIMD (4× faster!).", opt:"True zero-cost abstraction." }
        ]
      }
    },

    {
      id: "eval_rust_clone",
      name: "2. [Quiz] Accidental Deep Heap Cloning",
      kind: "mem",
      isQuiz: true,
      quiz: {
        hotLn: 5,
        hw: ["ram", "cu"],
        hint: "Calling .clone() on a large vector or string inside a loop duplicates heap memory on every single pass.",
        explanation: "Line 5 calls `payload.clone()`. In Rust, String/Vec clone performs a deep heap reallocation and copy via system allocator, completely dominating CPU time.",
        optTip: "Borrow by reference `&payload` or use an immutable reference counted `Arc<str>` to share data without copying."
      },
      unopt: {
        title: "eval_clone.rs (Hidden heap clones in loop)",
        totalLabel: "~410 ms for 200,000 items",
        lines: [
          { ln: 1, code: "fn filter_records(payload: &String, count: usize) -> usize {" },
          { ln: 2, code: "  let mut total = 0;" },
          { ln: 3, code: "  for i in 0..count {" },
          { ln: 4, code: "    // Accidental full heap duplicate every iteration!" },
          { ln: 5, code: "    let copy_str = payload.clone();" },
          { ln: 6, code: "    total += copy_str.len() + i;" },
          { ln: 7, code: "  }" },
          { ln: 8, code: "  total" },
          { ln: 9, code: "}" }
        ],
        heat: { 2:0, 3:1, 5:3, 6:0, 8:0 },
        lineTime: { 2:"1 ns", 3:"2 ms", 5:"405 ms", 6:"3 ms", 8:"1 ns" },
        steps: [
          { ln: 2, stack:["filter_records()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Initialize `total = 0` in register", body:"Register setup.", opt:"Fast." },
          { ln: 3, stack:["filter_records()"], cost:"2 ms", cum:2e6, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[25,5,0,0], title:"Loop `i in 0..count`", body:"Increments `i` in register and checks `i < count` in Branch / CU.", opt:"Loop counter is tiny." },
          { ln: 5, stack:["filter_records()","String::clone()"], cost:"405 ms", cum:407e6, hw:["hw-ram","hw-cpu"], bus:["bus-mem"], kind:"mem", scale:"ram",
            meters:[40,95,0,0], title:"HOTSPOT: 200,000 heap memory reallocations!", body:"Allocates and copies heap bytes 200k times via allocator + RAM.", opt:"Pass a shared borrow `&str` instead of cloning." },
          { ln: 6, stack:["filter_records()"], cost:"3 ms", cum:410e6, hw:["hw-alu","hw-reg"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[20,5,0,0], title:"Add `copy_str.len() + i`", body:"Simple integer addition in ALU, then drops `copy_str`.", opt:"Just reading `payload.len()` needs zero cloning." },
          { ln: 8, stack:["filter_records()"], cost:"1 ns", cum:410e6, hw:["hw-reg","hw-cu"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,0,0,0], title:"Return `total`", body:"Returns result in register.", opt:"Done." }
        ]
      },
      opt: {
        title: "eval_borrow.rs (Zero-copy shared borrow)",
        totalLabel: "~1.2 ms (340× faster!)",
        lines: [
          { ln: 1, code: "fn filter_records_fast(payload: &str, count: usize) -> usize {" },
          { ln: 2, code: "  let mut total = 0;" },
          { ln: 3, code: "  let p_len = payload.len(); // read once in register" },
          { ln: 4, code: "  for i in 0..count {" },
          { ln: 5, code: "    total += p_len + i;" },
          { ln: 6, code: "  }" },
          { ln: 7, code: "  total" },
          { ln: 8, code: "}" }
        ],
        heat: { 2:0, 3:0, 4:1, 5:1, 7:0 },
        lineTime: { 2:"1 ns", 3:"1 ns", 4:"0.6 ms", 5:"0.6 ms", 7:"1 ns" },
        steps: [
          { ln: 2, stack:["filter_records_fast()"], cost:"1 ns", cum:1, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Initialize `total = 0` in register", body:"Register setup.", opt:"Fast." },
          { ln: 3, stack:["filter_records_fast()"], cost:"1 ns", cum:2, hw:["hw-reg"], bus:[], kind:"cpu", scale:"reg",
            meters:[10,0,0,0], title:"Read `payload.len()` once into register", body:"Slice length is stored in the fat pointer `&str` — O(1).", opt:"Zero heap cloning." },
          { ln: 4, stack:["filter_records_fast()"], cost:"0.6 ms", cum:6e5, hw:["hw-reg","hw-cu"], bus:["bus-cpu-int"], kind:"cpu", scale:"reg",
            meters:[40,0,0,0], title:"Loop `i in 0..count`", body:"Register counter + Branch / CU.", opt:"Fast." },
          { ln: 5, stack:["filter_records_fast()"], cost:"0.6 ms", cum:1.2e6, hw:["hw-reg","hw-alu"], bus:[], kind:"cpu", scale:"reg",
            meters:[95,0,0,0], title:"Pure register addition — zero allocation", body:"Ownership & borrowing prevents all heap traffic (340× faster).", opt:"Idiomatic zero-cost Rust." },
          { ln: 7, stack:["filter_records_fast()"], cost:"1 ns", cum:1.2e6, hw:["hw-reg","hw-cu"], bus:[], kind:"cpu", scale:"reg",
            meters:[5,0,0,0], title:"Return `total`", body:"Returns result in register.", opt:"Done." }
        ]
      }
    }
  ]
};

let state = {
  lang: "c",
  scnId: "cpu",
  opt: false,
  heatmap: true,
  hwHighlights: true,
  evalMode: false,
  quizSelectedLines: [],
  quizSubmitted: false,
  stepIdx: 0,
  timer: null
};

function fmtTime(ns) {
  if (ns < 1000) return `${ns.toFixed(0)} ns`;
  if (ns < 1e6) return `${(ns / 1000).toFixed(1)} µs`;
  if (ns < 1e9) return `${(ns / 1e6).toFixed(2)} ms`;
  return `${(ns / 1e9).toFixed(2)} s`;
}

function currentScenario() {
  const list = DATABASE[state.lang];
  return list.find(s => s.id === state.scnId) || list[0];
}

function activeData() {
  const scn = currentScenario();
  return scn[state.opt ? "opt" : "unopt"];
}

function updateTabSelection() {
  const tabsEl = document.getElementById("tabs");
  if (!tabsEl) return;
  tabsEl.querySelectorAll(".tab").forEach(b => {
    const isAct = b.dataset.id === state.scnId;
    b.classList.toggle("active", isAct);
    b.setAttribute("aria-selected", isAct ? "true" : "false");
  });
}

function renderTabs() {
  const list = DATABASE[state.lang];
  const tabsEl = document.getElementById("tabs");
  tabsEl.innerHTML = list.map(s => {
    const isAct = s.id === state.scnId;
    const isQuiz = !!s.isQuiz;
    const dotColor = s.kind === "cpu" ? "var(--cpu)" : (s.kind === "mem" ? "var(--mem)" : (s.kind === "disk" ? "var(--disk)" : "var(--io)"));
    return `<button class="tab ${isAct ? "active" : ""} ${isQuiz ? "eval-tab" : ""}" data-id="${s.id}" type="button" role="tab" aria-selected="${isAct ? "true" : "false"}">
      <span class="dot" style="background:${dotColor}"></span>${s.name}
    </button>`;
  }).join("");

  tabsEl.querySelectorAll(".tab").forEach(b => {
    b.addEventListener("click", (e) => {
      e.preventDefault();
      stopPlay();
      state.scnId = b.dataset.id;
      state.stepIdx = 0;
      resetQuizState();
      updateTabSelection();
      render();
    });
  });
}

function renderScale(activeId) {
  const wrap = document.getElementById("scaleList");
  wrap.innerHTML = SCALE.map(s => `
    <div class="scale-row ${s.id === activeId ? "lit" : ""}">
      <span>${s.label}</span>
      <div class="sbar-track"><div class="sbar-fill" style="width:${s.pct}%; background:${s.color};"></div></div>
      <span style="text-align:right; font-variant-numeric:tabular-nums;" title="${s.note}">${s.time}</span>
    </div>
  `).join("");
}

function resetQuizState() {
  state.quizSelectedLines = [];
  state.quizSubmitted = false;
  document.querySelectorAll('input[name="hwUnit"]').forEach(cb => cb.checked = false);
  const resBox = document.getElementById("evalResult");
  if (resBox) {
    resBox.className = "eval-result-box";
    resBox.innerHTML = "";
  }
}

function updateQuizLayer() {
  const scn = currentScenario();
  const banner = document.getElementById("evalLayer");

  if (!state.evalMode) {
    banner.classList.remove("visible");
    return;
  }
  banner.classList.add("visible");

  const summary = document.getElementById("quizRankSummary");
  if (summary) {
    if (state.quizSelectedLines.length === 0) {
      summary.innerHTML = `<span style="font-size:0.8rem; color:var(--muted);">Click lines in the code pane below...</span>`;
    } else {
      summary.innerHTML = state.quizSelectedLines.map((ln, idx) =>
        `<span class="rank-pill">${idx + 1}${idx === 0 ? "st" : idx === 1 ? "nd" : idx === 2 ? "rd" : "th"}: Line ${ln}</span>`
      ).join("");
    }
  }

  if (scn.quiz) {
    document.getElementById("quizStatusText").textContent = `Quiz Target: ${scn.name}`;
    document.getElementById("quizQuestionText").innerHTML =
      `<strong>Scenario:</strong> <em>${scn.unopt.title}</em>. ` +
      `Click lines in the program below in order of time consumed (<strong>1</strong> = most time-consuming, <strong>2</strong> = second, etc.), check the activated hardware units, then click <strong>Check Answer</strong>.`;
  }
}

function render() {
  document.body.classList.toggle("quiz-mode", state.evalMode);
  const scn = currentScenario();
  const data = state.evalMode ? scn.unopt : activeData();
  const step = data.steps[state.stepIdx] || data.steps[0];
  document.getElementById("codeTitle").textContent = data.title;
  document.getElementById("kScnTotal").textContent = state.evalMode && !state.quizSubmitted ? "Quiz Active" : data.totalLabel;

  const showHeat = state.heatmap && (!state.evalMode || state.quizSubmitted);

  // Code lines + heatmap + quiz rank checkboxes
  const codeView = document.getElementById("codeView");
  codeView.setAttribute("tabindex", "0");
  codeView.innerHTML = data.lines.map(l => {
    const h = data.heat[l.ln] || 0;
    const isCur = !state.evalMode && (l.ln === step.ln);
    const rank = state.quizSelectedLines.indexOf(l.ln) + 1;
    const rankCls = rank === 1 ? "ranked rank-1" : rank === 2 ? "ranked rank-2" : rank > 0 ? "ranked" : "";
    const cls = `code-line ${showHeat ? "hm-" + h : "hm-0"} ${isCur ? "current" : ""}`;
    const barW = h === 3 ? 100 : h === 2 ? 62 : h === 1 ? 26 : 0;
    const barC = h === 3 ? "#ef4444" : h === 2 ? "#f59e0b" : "#3b82f6";
    const t = data.lineTime[l.ln] || "";
    return `<div class="${cls}" data-ln="${l.ln}">
      <span class="quiz-rank-cell"><span class="rank-box ${rankCls}">${rank > 0 ? rank : ""}</span></span>
      <span class="ln">${l.ln}</span>
      <span class="src">${l.code.replace(/&/g,"&amp;").replace(/</g,"&lt;")}</span>
      <span class="time-pill">${showHeat ? t : ""}</span>
      <span class="heat-bar">${showHeat ? `<div class="heat-fill" style="width:${barW}%;background:${barC}"></div>` : ""}</span>
    </div>`;
  }).join("");

  codeView.querySelectorAll(".code-line").forEach(el => {
    el.addEventListener("click", () => {
      codeView.focus();
      const ln = Number(el.dataset.ln);
      if (state.evalMode) {
        const pos = state.quizSelectedLines.indexOf(ln);
        if (pos >= 0) {
          state.quizSelectedLines.splice(pos, 1);
        } else {
          state.quizSelectedLines.push(ln);
        }
        render();
        return;
      }
      const idx = data.steps.findIndex(s => s.ln === ln);
      if (idx >= 0) { state.stepIdx = idx; render(); }
    });
  });

  // Call stack
  document.getElementById("callStack").innerHTML =
    `<strong style="color:var(--muted);margin-right:4px;">Call Stack:</strong>` +
    step.stack.map((f, i) => `<span class="frame ${i === step.stack.length - 1 ? "top" : ""}">${f}</span>`).join("<span>→</span>");

  // Explanation card
  document.getElementById("expTitle").textContent = step.title;
  document.getElementById("expBadge").textContent = `Step ${state.stepIdx + 1} / ${data.steps.length} · Line ${step.ln}`;
  document.getElementById("expBody").textContent = step.body;
  document.getElementById("expOpt").innerHTML = `<strong>Optimization Tip:</strong> ${step.opt}`;

  // KPIs
  document.getElementById("kStep").textContent = step.cost;
  document.getElementById("kTotal").textContent = fmtTime(step.cum);

  // Meters
  const [mc, mm, md, mi] = step.meters;
  if (state.hwHighlights) {
    document.getElementById("mCpuTxt").textContent = mc + "%";
    document.getElementById("mCpuBar").style.width = mc + "%";
    document.getElementById("mMemTxt").textContent = mm + "%";
    document.getElementById("mMemBar").style.width = mm + "%";
    document.getElementById("mDiskTxt").textContent = md + "%";
    document.getElementById("mDiskBar").style.width = md + "%";
    document.getElementById("mIoTxt").textContent = mi + "%";
    document.getElementById("mIoBar").style.width = mi + "%";
  } else {
    document.getElementById("mCpuTxt").textContent = "?";
    document.getElementById("mCpuBar").style.width = "0%";
    document.getElementById("mMemTxt").textContent = "?";
    document.getElementById("mMemBar").style.width = "0%";
    document.getElementById("mDiskTxt").textContent = "?";
    document.getElementById("mDiskBar").style.width = "0%";
    document.getElementById("mIoTxt").textContent = "?";
    document.getElementById("mIoBar").style.width = "0%";
  }

  // Motherboard highlights
  document.querySelectorAll(".hw-box").forEach(el => {
    el.classList.remove("active-cpu","active-mem","active-disk","active-io");
  });
  document.querySelectorAll(".bus").forEach(el => {
    el.classList.remove("active-cpu","active-mem","active-disk","active-io");
  });
  if (state.evalMode) {
    if (state.quizSubmitted && scn.quiz) {
      const hotStep = data.steps.find(s => s.ln === scn.quiz.hotLn) || step;
      const actCls = "active-" + hotStep.kind;
      hotStep.hw.forEach(id => { const el = document.getElementById(id); if (el) el.classList.add(actCls); });
      hotStep.bus.forEach(id => { const el = document.getElementById(id); if (el) el.classList.add(actCls); });
      document.getElementById("hwTooltip").innerHTML =
        `<strong>Hotspot Hardware Revealed (Line ${scn.quiz.hotLn}):</strong> ${hotStep.title}.`;
    } else {
      document.getElementById("hwTooltip").innerHTML =
        "<strong>Student Quiz Mode:</strong> Click lines in order of time consumed, check the activated hardware units above, and click <em>Check Answer</em>.";
    }
  } else if (state.hwHighlights) {
    const actCls = "active-" + step.kind;
    step.hw.forEach(id => { const el = document.getElementById(id); if (el) el.classList.add(actCls); });
    step.bus.forEach(id => { const el = document.getElementById(id); if (el) el.classList.add(actCls); });
    renderScale(step.scale);
  } else {
    renderScale("");
    document.getElementById("hwTooltip").innerHTML =
      "<strong>Self-Assessment Mode:</strong> Hardware &amp; I/O highlights are hidden. Guess which components this line activates, then click <em>HW Lights</em> (or press <strong>M</strong>) to reveal!";
  }

  // Buttons
  document.getElementById("btnStepOut").disabled = step.stack.length <= 1;
  document.getElementById("btnOptimize").textContent = state.opt ? "Show Unoptimized Code" : "Show Optimized Code";
  document.getElementById("btnOptimize").classList.toggle("toggle-on", state.opt);
  document.getElementById("btnHeatmap").textContent = `Heatmap: ${state.heatmap ? "ON" : "OFF"}`;
  document.getElementById("btnHeatmap").classList.toggle("toggle-on", state.heatmap);
  const btnHw = document.getElementById("btnHwHighlights");
  btnHw.textContent = state.hwHighlights ? "HW Lights: ON" : "HW Lights: OFF (Quiz)";
  btnHw.classList.toggle("toggle-on", state.hwHighlights);

  updateQuizLayer();
}

function stopPlay() {
  if (state.timer) { clearInterval(state.timer); state.timer = null; }
  document.getElementById("btnPlay").textContent = "▶ Auto-Play";
}

function stepBack() {
  const steps = activeData().steps;
  state.stepIdx = (state.stepIdx - 1 + steps.length) % steps.length;
  render();
}

function stepIn() {
  const steps = activeData().steps;
  state.stepIdx = (state.stepIdx + 1) % steps.length;
  render();
}

function stepOver() {
  const steps = activeData().steps;
  const curDepth = steps[state.stepIdx].stack.length;
  for (let i = state.stepIdx + 1; i < steps.length; i++) {
    if (steps[i].stack.length <= curDepth) { state.stepIdx = i; render(); return; }
  }
  state.stepIdx = 0;
  render();
}

function stepOut() {
  const steps = activeData().steps;
  const curDepth = steps[state.stepIdx].stack.length;
  if (curDepth <= 1) return;
  for (let i = state.stepIdx + 1; i < steps.length; i++) {
    if (steps[i].stack.length < curDepth) { state.stepIdx = i; render(); return; }
  }
  state.stepIdx = 0;
  render();
}

// Clear Quiz Selection
document.getElementById("btnClearQuiz").addEventListener("click", () => {
  resetQuizState();
  render();
});

// Check Answer Handler for Quiz Layer
document.getElementById("btnCheckAnswer").addEventListener("click", () => {
  const scn = currentScenario();
  if (!scn.quiz) return;

  const selLines = state.quizSelectedLines;
  const selectedHw = Array.from(document.querySelectorAll('input[name="hwUnit"]:checked')).map(cb => cb.value);
  const resBox = document.getElementById("evalResult");

  if (selLines.length === 0) {
    resBox.className = "eval-result-box incorrect";
    resBox.innerHTML = `<strong>⚠️ Incomplete selection:</strong> Click at least one line in the code preview below to rank the bottleneck.`;
    return;
  }
  if (selectedHw.length === 0) {
    resBox.className = "eval-result-box incorrect";
    resBox.innerHTML = `<strong>⚠️ Incomplete selection:</strong> Please check at least one activated Hardware Unit.`;
    return;
  }

  const primaryLn = selLines[0];
  const isLineCorrect = primaryLn === scn.quiz.hotLn;
  const matchedHw = scn.quiz.hw.filter(h => selectedHw.includes(h));
  const missedHw = scn.quiz.hw.filter(h => !selectedHw.includes(h));
  const extraHw = selectedHw.filter(h => !scn.quiz.hw.includes(h));
  const isHwGood = matchedHw.length > 0 && missedHw.length === 0;

  const rankStr = selLines.map((ln, idx) => `#${idx + 1}: Line ${ln}`).join(", ");
  const hwSummary = `Matched: ${matchedHw.length ? matchedHw.join(", ") : "none"}` +
    (missedHw.length ? ` · Missed: ${missedHw.join(", ")}` : "") +
    (extraHw.length ? ` · Extra: ${extraHw.join(", ")}` : "");

  if (isLineCorrect && isHwGood) {
    resBox.className = "eval-result-box correct";
    resBox.innerHTML = `
      <div style="font-size:1.02rem; font-weight:800; margin-bottom:6px;">🎉 Excellent Analysis! Spot on!</div>
      <p style="margin:0 0 6px;"><strong>Your Ranking:</strong> ${rankStr} — <strong>Line ${primaryLn}</strong> is indeed the #1 hotspot.</p>
      <p style="margin:0 0 6px;"><strong>Hardware Check:</strong> ${hwSummary}</p>
      <p style="margin:0 0 8px;"><strong>Why:</strong> ${scn.quiz.explanation}</p>
      <div style="background:rgba(255,255,255,0.4); padding:6px 10px; border-radius:6px;"><strong>💡 Suggested Optimization:</strong> ${scn.quiz.optTip}</div>
    `;
  } else {
    resBox.className = "eval-result-box incorrect";
    resBox.innerHTML = `
      <div style="font-size:1rem; font-weight:800; margin-bottom:4px;">🧐 ${isLineCorrect && matchedHw.length > 0 ? "Partially Correct — Review Hardware!" : "Not Quite — Let's Examine Deeper:"}</div>
      <p style="margin:0 0 6px;"><strong>Your Ranking:</strong> ${rankStr} — ${isLineCorrect ? `✅ Line ${primaryLn} is the #1 hotspot!` : `❌ Line ${primaryLn} is not the primary bottleneck. (Expected #1: <strong>Line ${scn.quiz.hotLn}</strong>)`}</p>
      <p style="margin:0 0 6px;"><strong>Hardware Check:</strong> ${hwSummary} (Expected: <code>${scn.quiz.hw.join(", ")}</code>)</p>
      <p style="margin:0 0 6px;"><strong>Teacher Tip:</strong> ${scn.quiz.hint}</p>
      <p style="margin:0 0 8px;"><strong>Why:</strong> ${scn.quiz.explanation}</p>
      <div style="background:rgba(255,255,255,0.4); padding:6px 10px; border-radius:6px;"><strong>💡 Suggested Optimization:</strong> ${scn.quiz.optTip}</div>
    `;
  }

  state.quizSubmitted = true;
  state.hwHighlights = true;
  render();
});

// Language Switcher
document.querySelectorAll(".lang-btn").forEach(btn => {
  btn.addEventListener("click", () => {
    stopPlay();
    document.querySelectorAll(".lang-btn").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    state.lang = btn.dataset.lang;
    state.scnId = DATABASE[state.lang][0].id;
    state.stepIdx = 0;
    resetQuizState();
    renderTabs();
    render();
  });
});

// Quiz Mode Toggle
const btnEval = document.getElementById("btnEvalMode");
btnEval.addEventListener("click", () => {
  state.evalMode = !state.evalMode;
  btnEval.classList.toggle("active", state.evalMode);
  btnEval.querySelector("span").textContent = state.evalMode ? "🎓 Student Quiz Mode: ON" : "🎓 Student Quiz Mode: OFF";
  resetQuizState();
  if (state.evalMode) {
    state.hwHighlights = false; // Hide lights in quiz mode until Check Answer
  } else {
    state.hwHighlights = true;
  }
  render();
});

// Keyboard shortcuts
document.addEventListener("keydown", (e) => {
  const tag = (document.activeElement && document.activeElement.tagName) || "";
  if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;
  if (e.key === "ArrowDown") {
    e.preventDefault();
    stopPlay();
    stepIn();
  } else if (e.key === "ArrowUp") {
    e.preventDefault();
    stopPlay();
    stepBack();
  } else if (e.key === " ") {
    e.preventDefault();
    document.getElementById("btnPlay").click();
  } else if (e.key.toLowerCase() === "o") {
    stopPlay();
    state.opt = !state.opt;
    state.stepIdx = 0;
    render();
  } else if (e.key.toLowerCase() === "h") {
    state.heatmap = !state.heatmap;
    render();
  } else if (e.key.toLowerCase() === "m") {
    state.hwHighlights = !state.hwHighlights;
    render();
  } else if (e.key.toLowerCase() === "q") {
    btnEval.click();
  } else if (e.key.toLowerCase() === "f") {
    toggleFullscreen();
  }
});

// Fullscreen toggle
const btnFullscreen = document.getElementById("btnFullscreen");
function toggleFullscreen() {
  if (!document.fullscreenElement) {
    document.documentElement.requestFullscreen?.().catch(() => {});
  } else {
    document.exitFullscreen?.().catch(() => {});
  }
}
btnFullscreen.addEventListener("click", toggleFullscreen);
document.addEventListener("fullscreenchange", () => {
  const isFull = !!document.fullscreenElement;
  btnFullscreen.textContent = isFull ? "✕ Exit Fullscreen" : "⛶ Fullscreen";
  btnFullscreen.classList.toggle("toggle-on", isFull);
});

// Wire controls
document.getElementById("btnReset").addEventListener("click", () => { stopPlay(); state.stepIdx = 0; render(); });
document.getElementById("btnStepIn").addEventListener("click", () => { stopPlay(); stepIn(); });
document.getElementById("btnStepOver").addEventListener("click", () => { stopPlay(); stepOver(); });
document.getElementById("btnStepOut").addEventListener("click", () => { stopPlay(); stepOut(); });
document.getElementById("btnPlay").addEventListener("click", () => {
  if (state.timer) { stopPlay(); return; }
  const delay = Number(document.getElementById("speedRange").value);
  document.getElementById("btnPlay").textContent = "⏸ Pause";
  state.timer = setInterval(stepIn, delay);
});
document.getElementById("btnHeatmap").addEventListener("click", () => { state.heatmap = !state.heatmap; render(); });
document.getElementById("btnHwHighlights").addEventListener("click", () => { state.hwHighlights = !state.hwHighlights; render(); });
document.getElementById("btnOptimize").addEventListener("click", () => { stopPlay(); state.opt = !state.opt; state.stepIdx = 0; render(); });

// Motherboard tooltip click
document.querySelectorAll(".hw-box").forEach(el => {
  el.addEventListener("click", () => {
    const [title, desc] = (el.dataset.info || "|").split("|");
    document.getElementById("hwTooltip").innerHTML = `<strong>${title}:</strong> ${desc}`;
  });
});

// Theme persistence
const savedTheme = localStorage.getItem("cprof_theme") || "light";
document.documentElement.setAttribute("data-theme", savedTheme);
document.getElementById("btnTheme").addEventListener("click", () => {
  const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", next);
  localStorage.setItem("cprof_theme", next);
});

// Initialize
renderTabs();
render();
</script>
</body>
</html>
'''

with open("c_profiling_tutorial.html", "w", encoding="utf-8") as f:
    f.write(html_content)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Generated both c_profiling_tutorial.html and index.html successfully!")
