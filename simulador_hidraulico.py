import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="CAT 395 PRO SIMULATOR - Circuito Pluma A2/B2",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .block-container {padding: 0rem !important; max-width: 100% !important;}
        header, footer, #MainMenu {visibility: hidden;}
        iframe {display: block;}
    </style>
""",
    unsafe_allow_html=True,
)

html_cat_pro = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; user-select: none; }
    body { background: #090a0d; color: #f8fafc; height: 100vh; display: flex; flex-direction: column; overflow: hidden; }

    /* TOP HUD CATERPILLAR */
    .hud-bar {
        height: 42px; background: linear-gradient(180deg, #1e2025 0%, #111215 100%);
        border-bottom: 3px solid #FFCD11; display: flex; align-items: center; justify-content: space-between; padding: 0 16px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.8); z-index: 20;
    }
    .brand { display: flex; align-items: center; gap: 10px; font-weight: 900; font-size: 15px; letter-spacing: 1px; }
    .cat-box { background: #FFCD11; color: #000; padding: 2px 8px; font-weight: 900; border-radius: 2px; }
    .hud-metrics { display: flex; gap: 12px; font-size: 11px; }
    .hud-pill { background: #000; border: 1px solid #333; padding: 3px 10px; border-radius: 4px; color: #94a3b8; }
    .hud-pill b { color: #FFCD11; font-family: monospace; font-size: 12px; }

    /* MAIN VIEWPORT: LEFT SCHEMATIC + RIGHT 3D GAME WORLD */
    .viewport { display: grid; grid-template-columns: 1.05fr 1.15fr; height: 56vh; border-bottom: 4px solid #1f2229; }
    .pane { position: relative; overflow: hidden; }
    .pane-iso { background: #f8fafc; border-right: 3px solid #000; }
    .pane-3d { background: #1a2436; }

    .badge-title {
        position: absolute; top: 8px; left: 8px; z-index: 10;
        background: rgba(12, 14, 18, 0.9); color: #FFCD11; border-left: 4px solid #FFCD11;
        padding: 4px 10px; font-size: 11px; font-weight: 800; letter-spacing: 0.5px; border-radius: 0 4px 4px 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.5);
    }
    .iso-legend {
        position: absolute; bottom: 6px; left: 8px; right: 8px; z-index: 10;
        background: rgba(255,255,255,0.95); color: #0f172a; border: 1px solid #cbd5e1;
        padding: 3px 8px; border-radius: 4px; font-size: 10px; font-weight: 700; display: flex; justify-content: space-around;
    }
    .dot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 4px; }
    canvas { width: 100%; height: 100%; display: block; }

    /* REALISTIC 3D COCKPIT CABIN (BOTTOM) */
    .cockpit {
        height: calc(44vh - 42px);
        background: linear-gradient(180deg, #1c1e24 0%, #0d0e11 100%);
        display: grid; grid-template-columns: 1fr 1.15fr 1fr; gap: 12px; padding: 10px 16px;
        position: relative; box-shadow: inset 0 10px 30px rgba(0,0,0,0.9);
    }
    /* Cab Pillars & Dashboard Trim */
    .pod {
        background: linear-gradient(145deg, #252830, #16181d);
        border: 1px solid #383c47; border-top: 3px solid #FFCD11; border-radius: 10px;
        padding: 10px 14px; display: flex; flex-direction: column; justify-content: space-between;
        box-shadow: 0 8px 20px rgba(0,0,0,0.7);
    }
    .pod-header { font-size: 11px; font-weight: 800; color: #FFCD11; text-transform: uppercase; display: flex; justify-content: space-between; border-bottom: 1px solid #2e323b; padding-bottom: 4px; }

    /* Interactive 3D Joystick Graphic */
    .joy-area { display: flex; align-items: center; gap: 14px; margin: 4px 0; }
    .gimbal {
        width: 78px; height: 78px; border-radius: 50%; flex-shrink: 0;
        background: radial-gradient(circle at 35% 35%, #3a3f4b, #0c0d10 80%);
        border: 3px solid #4b5563; box-shadow: inset 0 4px 12px #000, 0 4px 10px rgba(0,0,0,0.8);
        position: relative; display: flex; align-items: center; justify-content: center;
    }
    .stick-grip {
        width: 28px; height: 42px; border-radius: 10px;
        background: linear-gradient(90deg, #111, #374151 45%, #111);
        border: 2px solid #FFCD11; position: relative; transition: transform 0.06s ease-out;
        box-shadow: 0 6px 12px rgba(0,0,0,0.9);
    }
    .stick-grip::after {
        content: ''; position: absolute; top: 4px; left: 6px; width: 12px; height: 7px;
        background: #FFCD11; border-radius: 2px;
    }
    .ctrl-stack { flex: 1; display: flex; flex-direction: column; gap: 6px; }
    .lbl-row { display: flex; justify-content: space-between; font-size: 11px; color: #e2e8f0; font-weight: 600; }
    .lbl-row span:last-child { color: #FFCD11; font-family: monospace; font-weight: 800; }
    input[type=range] { width: 100%; accent-color: #FFCD11; cursor: pointer; height: 7px; background: #0f1115; border-radius: 4px; }

    /* CAT GRADE / ADVISOR TOUCHSCREEN MONITOR */
    .cat-screen {
        background: radial-gradient(circle at 50% 0%, #0f2942 0%, #06101c 90%);
        border: 4px solid #2d3139; border-radius: 10px; padding: 8px 12px;
        display: flex; flex-direction: column; justify-content: space-between;
        box-shadow: inset 0 0 20px rgba(0, 170, 255, 0.25), 0 6px 18px rgba(0,0,0,0.85);
    }
    .scr-top { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #1e3a5f; padding-bottom: 4px; }
    .scr-title { font-size: 11px; font-weight: 900; color: #FFCD11; letter-spacing: 0.5px; }
    .scr-state { font-size: 11px; font-weight: 900; padding: 1px 6px; border-radius: 3px; background: rgba(0,0,0,0.5); }
    .telemetry-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin: 4px 0; }
    .t-box { background: rgba(13, 33, 55, 0.85); border-left: 3px solid #FFCD11; padding: 4px 8px; border-radius: 3px; }
    .t-name { font-size: 9px; color: #93c5fd; text-transform: uppercase; }
    .t-val { font-size: 14px; font-weight: 900; font-family: monospace; color: #fff; }
    .flow-desc { font-size: 10.5px; color: #e0f2fe; background: rgba(2, 132, 199, 0.2); border: 1px solid rgba(56, 189, 248, 0.3); padding: 5px 8px; border-radius: 4px; line-height: 1.25; }

    .btn-group { display: flex; gap: 6px; }
    .c-btn {
        flex: 1; padding: 6px; border-radius: 5px; font-size: 11px; font-weight: 800; cursor: pointer;
        border: 1px solid #4b5563; background: #1f2937; color: #fff; transition: 0.15s; text-transform: uppercase;
    }
    .c-btn:hover { border-color: #FFCD11; }
    .c-btn.active { background: #FFCD11; color: #000; border-color: #fff; box-shadow: 0 0 12px rgba(255,205,17,0.5); }
    .c-btn.lock-on { background: #dc2626; border-color: #f87171; color: #fff; }
</style>
</head>
<body>

    <div class="hud-bar">
        <div class="brand"><span class="cat-box">CAT</span><span>395 NEXT GEN // CIRCUITO PLUMA (3 & 48) - M0177089-01</span></div>
        <div class="hud-metrics">
            <div class="hud-pill">VÁLVULA: <b>(43) MAIN CONTROL</b></div>
            <div class="hud-pill">PUERTOS: <b>A2 (EXT) / B2 (RET)</b></div>
            <div class="hud-pill">MOTOR C18: <b id="hudRpm">1,800 RPM</b></div>
        </div>
    </div>

    <div class="viewport">
        <!-- IZQUIERDA: PLANO ESQUEMÁTICO DETALLADO DEL CIRCUITO DE PLUMA -->
        <div class="pane pane-iso">
            <div class="badge-title">1. Circuito Hidráulico Pluma: P1/P2 → Carretes BOOM(1)/(2) → Puertos A2/B2 → Cilindros (3) y (48)</div>
            <canvas id="isoCanvas"></canvas>
            <div class="iso-legend">
                <span><i class="dot" style="background:#e11d48;"></i>Alta Presión (Suministro)</span>
                <span><i class="dot" style="background:#f97316;"></i>Presión Piloto (Carretes)</span>
                <span><i class="dot" style="background:#65a30d;"></i>Aceite Bloqueado / Retención BDRV</span>
                <span><i class="dot" style="background:#0284c7;"></i>Retorno a Tanque</span>
            </div>
        </div>

        <!-- DERECHA: ESCENA REALISTA TIPO VIDEOJUEGO -->
        <div class="pane pane-3d">
            <div class="badge-title">2. Simulación 3D Cantera — Cilindros Dobles de Pluma (3 LH / 48 RH)</div>
            <canvas id="gameCanvas"></canvas>
        </div>
    </div>

    <!-- CABINA DE MANDOS REALISTA -->
    <div class="cockpit">
        <!-- CONSOLA IZQUIERDA -->
        <div class="pod">
            <div class="pod-header"><span>🕹️ Consola Izquierda (Traba & Motor)</span><span>ISO CONTROL</span></div>
            <div class="joy-area">
                <div class="gimbal"><div class="stick-grip" id="stickL"></div></div>
                <div class="ctrl-stack">
                    <div>
                        <div class="lbl-row"><span>Acelerador C18 (Dial)</span><span id="rpmTxt">1800 RPM</span></div>
                        <input type="range" id="rpmSlider" min="900" max="2100" step="100" value="1800">
                    </div>
                    <div>
                        <div class="lbl-row"><span>Desplazamiento Orugas</span><span id="driveTxt">0.0 m</span></div>
                        <input type="range" id="driveSlider" min="-100" max="100" value="0">
                    </div>
                </div>
            </div>
            <div class="btn-group">
                <button class="c-btn" id="lockBtn" onclick="toggleLock()">🔓 Traba Hidráulica: OFF</button>
                <button class="c-btn" onclick="resetAll()">↺ Reiniciar</button>
            </div>
        </div>

        <!-- PANTALLA CENTRAL CAT ADVISOR -->
        <div class="cat-screen">
            <div class="scr-top">
                <span class="scr-title">CAT GRADE & HYDRAULIC MONITOR</span>
                <span class="scr-state" id="stateBadge" style="color:#38bdf8;">NEUTRO (BDRV CERRADA)</span>
            </div>
            <div class="telemetry-grid">
                <div class="t-box"><div class="t-name">Puerto A2 (Cabeza 3 y 48)</div><div class="t-val" id="valA2">85 bar</div></div>
                <div class="t-box"><div class="t-name">Puerto B2 (Vástago 3 y 48)</div><div class="t-val" id="valB2">32 bar</div></div>
                <div class="t-box"><div class="t-name">Galería P1 → BOOM(1)</div><div class="t-val" id="valP1">35 bar</div></div>
                <div class="t-box"><div class="t-name">Galería P2 → BOOM(2)</div><div class="t-val" id="valP2">35 bar</div></div>
            </div>
            <div class="flow-desc" id="flowExplain">
                <b>Plano Completo Activo:</b> Observa las 2 galerías principales: <b>P1</b> alimenta el banco superior (AUX1, STICK2, BUCKET1, <b>BOOM1</b>, TRAVEL R) y <b>P2</b> alimenta el inferior (STICK1, AUX2, <b>BOOM2</b>, BUCKET2, TRAVEL L).
            </div>
        </div>

        <div class="pod">
            <div class="pod-header"><span>🕹️ Joystick Derecho (Control Pluma)</span><span>BOOM (1) & (2)</span></div>
            <div class="joy-area">
                <div class="ctrl-stack">
                    <div>
                        <div class="lbl-row"><span>Subir / Bajar Pluma (A2 / B2)</span><span id="boomTxt">0°</span></div>
                        <input type="range" id="boomSlider" min="-28" max="35" value="0">
                    </div>
                    <div>
                        <div class="lbl-row"><span>Ángulo Brazo STICK(1/2)</span><span id="stickTxt">0°</span></div>
                        <input type="range" id="stickSlider" min="-30" max="30" value="0">
                    </div>
                </div>
                <div class="gimbal"><div class="stick-grip" id="stickR"></div></div>
            </div>
            <div class="btn-group">
                <button class="c-btn active" id="demoBtn" onclick="toggleDemo()">⚡ Ciclo Automático Subir/Bajar Pluma</button>
            </div>
        </div>
    </div>

<script>
    const isoC = document.getElementById('isoCanvas');
    const ictx = isoC.getContext('2d');
    const gameC = document.getElementById('gameCanvas');
    const gctx = gameC.getContext('2d');

    let tick = 0, locked = false, demoMode = false, zoomBoom = false;
    let prevBoom = 0, boomState = 'HOLD', holdTimer = 0;

    function resize() {
        isoC.width = isoC.parentElement.clientWidth;
        isoC.height = isoC.parentElement.clientHeight;
        gameC.width = gameC.parentElement.clientWidth;
        gameC.height = gameC.parentElement.clientHeight;
    }
    window.addEventListener('resize', resize);
    resize();

    function setZoom(z) {
        zoomBoom = z;
        document.getElementById('btnFull').classList.toggle('active', !z);
        document.getElementById('btnZoom').classList.toggle('active', z);
    }

    function toggleLock() {
        locked = !locked;
        const b = document.getElementById('lockBtn');
        b.classList.toggle('lock-on', locked);
        b.innerText = locked ? '🔒 Traba Hidráulica: ON' : '🔓 Traba Hidráulica: OFF';
        if (locked) demoMode = false;
    }

    function toggleDemo() { if (!locked) demoMode = !demoMode; }
    function resetAll() {
        demoMode = false;
        document.getElementById('boomSlider').value = 0;
        document.getElementById('stickSlider').value = 0;
        document.getElementById('driveSlider').value = 0;
    }

    function drawPipe(ctx, pts, color, active, rev = false, w = 2.6) {
        ctx.save();
        ctx.strokeStyle = color; ctx.lineWidth = w;
        ctx.lineCap = 'round'; ctx.lineJoin = 'round';
        ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
        for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
        ctx.stroke();

        if (active) {
            ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 1.6;
            ctx.setLineDash([4, 7]);
            ctx.lineDashOffset = rev ? tick * 1.4 : -tick * 1.4;
            ctx.stroke();
        }
        ctx.restore();
    }

    function drawSpoolValve(ctx, x, y, w, h, label, isHighlight, shiftDir) {
        ctx.save();
        const offsetY = shiftDir * 6;
        ctx.strokeStyle = '#64748b'; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(x + w/2, y - 8); ctx.lineTo(x + w/2, y + offsetY); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(x + w/2, y + h + offsetY); ctx.lineTo(x + w/2, y + h + 8); ctx.stroke();

        ctx.fillStyle = isHighlight ? '#fef08a' : '#f8fafc';
        ctx.strokeStyle = isHighlight ? '#b45309' : '#334155';
        ctx.lineWidth = isHighlight ? 1.8 : 1.1;
        ctx.fillRect(x, y + offsetY, w, h);
        ctx.strokeRect(x, y + offsetY, w, h);

        const sec = h / 3;
        ctx.beginPath();
        ctx.moveTo(x, y + offsetY + sec); ctx.lineTo(x + w, y + offsetY + sec);
        ctx.moveTo(x, y + offsetY + sec * 2); ctx.lineTo(x + w, y + offsetY + sec * 2);
        ctx.stroke();

        ctx.save();
        ctx.translate(x - 4, y + h / 2);
        ctx.rotate(-Math.PI / 2);
        ctx.fillStyle = isHighlight ? '#b91c1c' : '#1e293b';
        ctx.font = isHighlight ? 'bold 8.5px Arial' : '7.5px Arial';
        ctx.textAlign = 'center';
        ctx.fillText(label, 0, 0);
        ctx.restore();
        ctx.restore();
    }
    function drawFullSchematic(boomNorm) {
        const w = isoC.width, h = isoC.height;
        ictx.clearRect(0, 0, w, h);

        ictx.save();
        if (zoomBoom) {
            ictx.translate(-w * 0.42, -h * 0.05);
            ictx.scale(1.55, 1.55);
        }

        const cRed = '#dc2626';
        const cBlue = '#0284c7';
        const cGreen = '#65a30d';
        const cPilot = '#ea580c';

        const isUp = boomState === 'UP';
        const isDown = boomState === 'DOWN';
        const isMoving = isUp || isDown;

        const bx = w * 0.14, by = h * 0.25, bw = w * 0.78, bh = h * 0.64;
        ictx.fillStyle = '#fafafa'; ictx.strokeStyle = '#334155'; ictx.lineWidth = 1.6;
        ictx.setLineDash([6, 3]); ictx.strokeRect(bx, by, bw, bh); ictx.setLineDash([]);

        ictx.fillStyle = '#0f172a'; ictx.font = 'bold 8.5px Arial'; ictx.textAlign = 'right';
        ictx.fillText('(43) VALVE GP - MAIN CONTROL (548-2438)', bx + bw - 4, by - 4);

        const p1Y = by + bh * 0.24;
        const p1Active = isMoving;
        drawPipe(ictx, [[bx + bw + 26, p1Y], [bx + 15, p1Y]], p1Active ? cRed : cBlue, p1Active, false, 2.8);
        ictx.fillStyle = p1Active ? cRed : cBlue;
        ictx.fillRect(bx + bw + 14, p1Y - 7, 22, 14);
        ictx.fillStyle = '#fff'; ictx.font = 'bold 8.5px Arial'; ictx.textAlign = 'center';
        ictx.fillText('P1', bx + bw + 25, p1Y + 3);

        const tankY = by + bh * 0.44;
        drawPipe(ictx, [[bx + 15, tankY], [bx + bw + 10, tankY]], cBlue, isMoving, true, 2.2);

        const p2Y = by + bh * 0.72;
        const p2Active = isUp;
        drawPipe(ictx, [[bx + bw + 26, p2Y], [bx + 15, p2Y]], cRed, p2Active, false, 2.8);
        ictx.fillStyle = cRed;
        ictx.fillRect(bx + bw + 14, p2Y - 7, 22, 14);
        ictx.fillStyle = '#fff'; ictx.fillText('P2', bx + bw + 25, p2Y + 3);

        const topSpools = [
            { name: 'AUXILIARY(1)', x: bx + bw * 0.08, act: false },
            { name: 'STICK(2)', x: bx + bw * 0.30, act: false },
            { name: 'BUCKET(1)', x: bx + bw * 0.54, act: false },
            { name: 'BOOM(1)', x: bx + bw * 0.71, act: isMoving },
            { name: 'TRAVEL(R)', x: bx + bw * 0.81, act: false },
            { name: 'STRAIGHT TRAVEL', x: bx + bw * 0.91, act: false }
        ];
        const spW = 18, spH = bh * 0.34;
        topSpools.forEach(s => {
            const dir = s.act ? (isUp ? -1 : 1) : 0;
            drawSpoolValve(ictx, s.x, by + bh * 0.08, spW, spH, s.name, s.act, dir);
        });

        const botSpools = [
            { name: 'STICK(1)', x: bx + bw * 0.28, act: false },
            { name: 'AUXILIARY(2)', x: bx + bw * 0.54, act: false },
            { name: 'BOOM(2)', x: bx + bw * 0.71, act: isUp },
            { name: 'BUCKET(2)', x: bx + bw * 0.81, act: false },
            { name: 'TRAVEL(L)', x: bx + bw * 0.91, act: false }
        ];
        botSpools.forEach(s => {
            const dir = s.act ? -1 : 0;
            drawSpoolValve(ictx, s.x, by + bh * 0.55, spW, spH, s.name, s.act, dir);
        });

        ictx.strokeStyle = '#64748b'; ictx.lineWidth = 1.2;
        ictx.strokeRect(bx - 42, by + bh * 0.56, 36, bh * 0.42);
        drawPipe(ictx, [[bx - 6, by + bh * 0.65], [bx + bw * 0.71, by + bh * 0.65]], (!locked && isMoving) ? cPilot : cBlue, !locked && isMoving, false, 1.6);

        const boomX = bx + bw * 0.71;
        const bdrvX = boomX - 26, bdrvY = by + 12;
        ictx.fillStyle = isDown ? '#FFCD11' : cGreen; ictx.strokeStyle = '#0f172a'; ictx.lineWidth = 1.3;
        ictx.fillRect(bdrvX, bdrvY, 22, 13); ictx.strokeRect(bdrvX, bdrvY, 22, 13);
        ictx.fillStyle = '#fff'; ictx.font = 'bold 7px Arial'; ictx.fillText('BDRV', bdrvX + 11, bdrvY + 9);

        const headColor = isUp ? cRed : (isDown ? cBlue : cGreen);
        const rodColor = isDown ? cRed : (isUp ? cBlue : cGreen);

        const cylTopY = by - 58, cylH = 38, cylW = 16;
        const c3X = boomX - 38, c48X = boomX + 26;

        drawPipe(ictx, [[boomX + 5, by + bh * 0.08], [boomX + 5, by - 14], [c3X + 8, by - 14], [c3X + 8, cylTopY + 10]], rodColor, isMoving, isUp, 2.2);
        drawPipe(ictx, [[boomX + 13, by + bh * 0.08], [boomX + 13, by - 8], [c48X + 8, by - 8], [c48X + 8, cylTopY + 30]], headColor, isMoving, isDown, 2.4);
        drawPipe(ictx, [[boomX + 18, by + bh * 0.55], [boomX + 24, by + bh * 0.55], [boomX + 24, by - 8]], isUp ? cRed : cBlue, isUp, false, 2);

        ictx.fillStyle = rodColor; ictx.fillRect(c3X - 18, by - 20, 20, 11);
        ictx.fillStyle = '#fff'; ictx.font = 'bold 7.5px Arial'; ictx.fillText('B2', c3X - 8, by - 12);

        ictx.fillStyle = headColor; ictx.fillRect(c48X + 16, by - 15, 20, 11);
        ictx.fillStyle = '#fff'; ictx.fillText('A2', c48X + 26, by - 7);

        [{ x: c3X, t: '(3) LH' }, { x: c48X, t: '(48) RH' }].forEach(c => {
            ictx.fillStyle = '#fff'; ictx.strokeStyle = '#0f172a'; ictx.lineWidth = 1.4;
            ictx.fillRect(c.x, cylTopY, cylW, cylH); ictx.strokeRect(c.x, cylTopY, cylW, cylH);
            const pY = cylTopY + cylH * (0.68 - boomNorm * 0.45);
            ictx.fillStyle = rodColor; ictx.fillRect(c.x + 1, cylTopY + 1, cylW - 2, pY - cylTopY - 1);
            ictx.fillStyle = headColor; ictx.fillRect(c.x + 1, pY + 5, cylW - 2, (cylTopY + cylH) - (pY + 5) - 1);
            ictx.fillStyle = '#fff'; ictx.fillRect(c.x + 1, pY, cylW - 2, 5);
            const rLen = 8 + boomNorm * 14;
            ictx.fillStyle = '#cbd5e1'; ictx.fillRect(c.x + 5, cylTopY - rLen, 6, rLen); ictx.strokeRect(c.x + 5, cylTopY - rLen, 6, rLen);
            ictx.fillStyle = '#0f172a'; ictx.font = 'bold 7.5px Arial'; ictx.fillText(c.t, c.x + 8, cylTopY - rLen - 3);
        });

        ictx.restore();
    }

    function drawGameScene(boomDeg, stickDeg, driveX) {
        const w = gameC.width, h = gameC.height;
        gctx.clearRect(0, 0, w, h);

        const sky = gctx.createLinearGradient(0, 0, 0, h * 0.72);
        sky.addColorStop(0, '#0f172a');
        sky.addColorStop(0.45, '#334155');
        sky.addColorStop(0.85, '#94a3b8');
        sky.addColorStop(1, '#cbd5e1');
        gctx.fillStyle = sky; gctx.fillRect(0, 0, w, h);

        const sun = gctx.createRadialGradient(w * 0.82, h * 0.22, 5, w * 0.82, h * 0.22, 85);
        sun.addColorStop(0, 'rgba(255, 250, 220, 0.9)');
        sun.addColorStop(1, 'rgba(255, 205, 17, 0)');
        gctx.fillStyle = sun; gctx.fillRect(0, 0, w, h);

        gctx.fillStyle = '#3f3832';
        gctx.beginPath(); gctx.moveTo(0, h * 0.68); gctx.lineTo(w * 0.28, h * 0.36); gctx.lineTo(w * 0.62, h * 0.56); gctx.lineTo(w * 0.92, h * 0.30); gctx.lineTo(w, h * 0.45); gctx.lineTo(w, h * 0.75); gctx.lineTo(0, h * 0.75); gctx.fill();

        const gY = h * 0.76;
        const groundGrad = gctx.createLinearGradient(0, gY, 0, h);
        groundGrad.addColorStop(0, '#6b533b');
        groundGrad.addColorStop(1, '#291f16');
        gctx.fillStyle = groundGrad; gctx.fillRect(0, gY, w, h - gY);

        const exX = w * 0.28 + driveX * 0.7;
        const exY = gY;

        gctx.fillStyle = 'rgba(0,0,0,0.55)';
        gctx.beginPath(); gctx.ellipse(exX, exY + 3, 100, 10, 0, 0, Math.PI * 2); gctx.fill();

        gctx.fillStyle = '#141518'; gctx.strokeStyle = '#3f3f46'; gctx.lineWidth = 2.5;
        gctx.beginPath(); gctx.roundRect(exX - 88, exY - 26, 176, 28, 13); gctx.fill(); gctx.stroke();
        gctx.fillStyle = '#FFCD11';
        gctx.beginPath(); gctx.arc(exX - 72, exY - 12, 10, 0, Math.PI * 2); gctx.fill();
        gctx.beginPath(); gctx.arc(exX + 72, exY - 12, 10, 0, Math.PI * 2); gctx.fill();
        for (let r = -48; r <= 48; r += 19) {
            gctx.beginPath(); gctx.arc(exX + r, exY - 6, 4.5, 0, Math.PI * 2); gctx.fill();
        }

        const bodyGrad = gctx.createLinearGradient(0, exY - 82, 0, exY - 28);
        bodyGrad.addColorStop(0, '#ffe047'); bodyGrad.addColorStop(0.5, '#FFCD11'); bodyGrad.addColorStop(1, '#c99a00');
        gctx.fillStyle = bodyGrad; gctx.strokeStyle = '#111'; gctx.lineWidth = 2;
        gctx.beginPath(); gctx.roundRect(exX - 86, exY - 78, 152, 48, [16, 4, 4, 4]); gctx.fill(); gctx.stroke();

        gctx.fillStyle = '#18181b';
        gctx.beginPath(); gctx.moveTo(exX - 84, exY - 62); gctx.lineTo(exX - 10, exY - 62); gctx.lineTo(exX - 28, exY - 36); gctx.lineTo(exX - 84, exY - 36); gctx.closePath(); gctx.fill();
        gctx.fillStyle = '#FFCD11'; gctx.font = '900 13px Arial'; gctx.fillText('CAT', exX - 76, exY - 44);
        gctx.fillStyle = '#fff'; gctx.font = 'bold 12px Arial'; gctx.fillText('395', exX - 44, exY - 44);

        gctx.fillStyle = '#18181b';
        gctx.beginPath(); gctx.roundRect(exX + 8, exY - 110, 54, 48, [6, 12, 0, 0]); gctx.fill(); gctx.stroke();
        gctx.fillStyle = '#38bdf8'; gctx.fillRect(exX + 32, exY - 104, 26, 36);

        gctx.save();
        gctx.translate(exX + 40, exY - 62);

        const boomAngle = (-38 - boomDeg) * Math.PI / 180;
        gctx.rotate(boomAngle);

        gctx.fillStyle = bodyGrad; gctx.strokeStyle = '#111'; gctx.lineWidth = 2;
        gctx.beginPath();
        gctx.moveTo(0, -14); gctx.lineTo(95, -20); gctx.lineTo(175, -9); gctx.lineTo(175, 9); gctx.lineTo(95, 7); gctx.lineTo(0, 15);
        gctx.closePath(); gctx.fill(); gctx.stroke();

        gctx.fillStyle = '#1e3a8a'; gctx.fillRect(16, 9, 72, 10);
        gctx.fillStyle = '#2563eb'; gctx.strokeStyle = '#0f172a'; gctx.lineWidth = 1.5;
        gctx.fillRect(20, 13, 74, 12); gctx.strokeRect(20, 13, 74, 12);
        const rodLen = 36 + boomDeg * 0.55;
        gctx.fillStyle = '#f1f5f9';
        gctx.fillRect(94, 15, rodLen, 7); gctx.strokeRect(94, 15, rodLen, 7);

        gctx.save();
        gctx.translate(58, 20);
        gctx.rotate(-boomAngle);
        gctx.fillStyle = '#fff'; gctx.strokeStyle = '#000'; gctx.lineWidth = 1.5;
        gctx.beginPath(); gctx.arc(-18, -32, 11, 0, Math.PI * 2); gctx.fill(); gctx.stroke();
        gctx.beginPath(); gctx.arc(18, -32, 11, 0, Math.PI * 2); gctx.fill(); gctx.stroke();
        gctx.fillStyle = '#000'; gctx.font = 'bold 10px Arial'; gctx.textAlign = 'center';
        gctx.fillText('3', -18, -28); gctx.fillText('48', 18, -28);
        gctx.restore();

        gctx.translate(175, 0);
        const stickAngle = (78 + stickDeg) * Math.PI / 180;
        gctx.rotate(stickAngle);
        gctx.fillStyle = '#2563eb'; gctx.fillRect(-80, -24, 62, 9);
        gctx.fillStyle = '#e2e8f0'; gctx.fillRect(-18, -22, 24 + stickDeg * 0.25, 5);
        gctx.fillStyle = '#FFCD11'; gctx.strokeStyle = '#111'; gctx.lineWidth = 2;
        gctx.beginPath(); gctx.moveTo(-16, -10); gctx.lineTo(120, -6); gctx.lineTo(120, 6); gctx.lineTo(-16, 10); gctx.closePath(); gctx.fill(); gctx.stroke();

        gctx.translate(120, 0);
        gctx.rotate(38 * Math.PI / 180);
        gctx.fillStyle = '#1f2937'; gctx.strokeStyle = '#FFCD11'; gctx.lineWidth = 2;
        gctx.beginPath(); gctx.moveTo(0, 0); gctx.lineTo(28, 5); gctx.quadraticCurveTo(42, 28, 15, 36); gctx.lineTo(-6, 23); gctx.closePath(); gctx.fill(); gctx.stroke();

        gctx.restore();
    }

    function loop() {
        tick++;
        if (demoMode && !locked) {
            document.getElementById('boomSlider').value = (Math.sin(tick * 0.035) * 28).toFixed(1);
        }

        const boomDeg = parseFloat(document.getElementById('boomSlider').value);
        const stickDeg = parseFloat(document.getElementById('stickSlider').value);
        const driveX = parseFloat(document.getElementById('driveSlider').value);
        const rpm = parseFloat(document.getElementById('rpmSlider').value);

        document.getElementById('boomTxt').innerText = Math.round(boomDeg) + '°';
        document.getElementById('stickTxt').innerText = Math.round(stickDeg) + '°';
        document.getElementById('driveTxt').innerText = (driveX / 20).toFixed(1) + ' m';
        document.getElementById('rpmTxt').innerText = rpm + ' RPM';
        document.getElementById('hudRpm').innerText = rpm + ' RPM';

        document.getElementById('stickL').style.transform = `translate(${driveX * 0.14}px, 0px)`;
        document.getElementById('stickR').style.transform = `translate(${stickDeg * 0.35}px, ${-boomDeg * 0.45}px)`;

        if (locked) {
            boomState = 'HOLD';
        } else if (boomDeg - prevBoom > 0.08) {
            boomState = 'UP'; holdTimer = 15;
        } else if (prevBoom - boomDeg > 0.08) {
            boomState = 'DOWN'; holdTimer = 15;
        } else if (holdTimer > 0) {
            holdTimer--;
        } else {
            boomState = 'HOLD';
        }
        prevBoom = boomDeg;

        const sb = document.getElementById('stateBadge');
        if (locked) {
            sb.innerText = 'TRABA ACTIVA'; sb.style.color = '#ef4444';
            document.getElementById('valA2').innerText = '85 bar';
            document.getElementById('valB2').innerText = '32 bar';
            document.getElementById('valP1').innerText = '35 bar';
            document.getElementById('valP2').innerText = '35 bar';
        } else if (boomState === 'UP') {
            const p = Math.round(210 + (rpm / 2100) * 140);
            sb.innerText = 'SUBIENDO PLUMA (P1 + P2 → A2)'; sb.style.color = '#FFCD11';
            document.getElementById('valA2').innerText = p + ' bar';
            document.getElementById('valB2').innerText = '18 bar';
            document.getElementById('valP1').innerText = p + ' bar';
            document.getElementById('valP2').innerText = p + ' bar';
            document.getElementById('flowExplain').innerHTML = '<b>Confluencia P1 + P2:</b> En el bloque (43), se desplazan <b>BOOM(1)</b> y <b>BOOM(2)</b> enviando aceite rojo a alta presión por el puerto <b>A2</b> hacia los cilindros (3) y (48).';
        } else if (boomState === 'DOWN') {
            sb.innerText = 'BAJANDO PLUMA (BDRV ABIERTA)'; sb.style.color = '#38bdf8';
            document.getElementById('valA2').innerText = '25 bar';
            document.getElementById('valB2').innerText = '135 bar';
            document.getElementById('valP1').innerText = '135 bar';
            document.getElementById('valP2').innerText = '35 bar';
            document.getElementById('flowExplain').innerHTML = '<b>Descenso Controlado:</b> <b>BOOM(1)</b> presuriza el puerto <b>B2</b> mientras la señal piloto abre la válvula <b>BDRV</b> drenando el puerto <b>A2</b> hacia la galería azul de tanque.';
        } else {
            sb.innerText = 'NEUTRO (BDRV CERRADA)'; sb.style.color = '#84cc16';
            document.getElementById('valA2').innerText = '85 bar';
            document.getElementById('valB2').innerText = '32 bar';
            document.getElementById('valP1').innerText = '35 bar';
            document.getElementById('valP2').innerText = '35 bar';
            document.getElementById('flowExplain').innerHTML = '<b>Plano Completo (43) Valve GP:</b> En neutro, <b>BDRV</b> bloquea el aceite verde en <b>A2</b> sosteniendo los cilindros (3) y (48). Usa el botón <b>🔍 Enfoque Pluma</b> arriba para ver el recorrido de cerca.';
        }

        const boomNorm = (boomDeg + 28) / 63;
        drawFullSchematic(boomNorm);
        drawGameScene(boomDeg, stickDeg, driveX);
        requestAnimationFrame(loop);
    }
    loop();
</script>
</body>
</html>
"""

components.html(html_cat_full, height=850, scrolling=False)
