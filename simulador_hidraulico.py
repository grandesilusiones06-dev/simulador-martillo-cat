import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="CAT 395 CAD & COCKPIT SIMULATOR - M0177089-01",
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

html_cat_cad = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<style>
    @import url('https://googleapis.com');
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Inter', sans-serif; user-select: none; }
    body { background: #101216; color: #f8fafc; height: 100vh; display: flex; flex-direction: column; overflow: hidden; }

    /* TOP BAR */
    .topbar {
        height: 38px; background: linear-gradient(90deg, #15181e, #222630, #15181e);
        border-bottom: 3px solid #FFCD11; display: flex; align-items: center; justify-content: space-between; padding: 0 14px;
    }
    .brand { display: flex; align-items: center; gap: 8px; font-family: 'Chakra Petch', sans-serif; font-size: 14px; font-weight: 700; }
    .cat-pill { background: #FFCD11; color: #000; padding: 1px 7px; border-radius: 3px; font-weight: 900; }
    .hud-pills { display: flex; gap: 8px; font-size: 11px; }
    .pill { background: #090a0d; border: 1px solid #333; padding: 2px 9px; border-radius: 4px; color: #94a3b8; }
    .pill b { color: #FFCD11; font-family: 'Chakra Petch', sans-serif; }

    /* 3-COLUMN WORKSPACE */
    .workspace {
        height: calc(100vh - 38px);
        display: grid;
        grid-template-columns: 335px 1.1fr 1fr;
        gap: 6px;
        padding: 6px;
        background: #0a0b0e;
    }

    /* 1. LEFT PANEL: REALISTIC TOP-DOWN OPERATOR CABIN */
    .cabin-panel {
        background: radial-gradient(circle at 50% 45%, #2b2f38 0%, #14161b 85%);
        border: 1px solid #383d4a; border-top: 3px solid #FFCD11; border-radius: 8px;
        display: flex; flex-direction: column; justify-content: space-between; padding: 6px; position: relative; overflow: hidden;
    }
    .cab-tag {
        font-family: 'Chakra Petch', sans-serif; font-size: 10px; font-weight: 700; color: #FFCD11;
        text-align: center; background: rgba(0,0,0,0.6); padding: 2px; border-radius: 4px; border: 1px solid rgba(255,205,17,0.3);
    }

    .cab-upper { display: flex; flex-direction: column; align-items: center; position: relative; margin-top: 2px; }
    .dash-monitor {
        width: 132px; height: 52px; background: #181b20; border: 3px solid #3f4451; border-radius: 6px;
        padding: 3px; box-shadow: 0 4px 12px rgba(0,0,0,0.8); z-index: 2;
    }
    .dash-lcd {
        width: 100%; height: 100%; background: radial-gradient(circle, #0c2d48, #051320);
        border-radius: 3px; display: flex; justify-content: space-around; align-items: center; padding: 2px;
    }
    .dial-gauge {
        width: 36px; height: 36px; border-radius: 50%; border: 2px solid #38bdf8;
        display: flex; flex-direction: column; align-items: center; justify-content: center;
        background: rgba(0,0,0,0.5);
    }
    .dial-val { font-family: 'Chakra Petch', sans-serif; font-size: 10px; font-weight: 700; color: #FFCD11; line-height: 1; }
    .dial-lbl { font-size: 6.5px; color: #93c5fd; font-weight: 700; }

    .lever-deck {
        width: 100%; display: flex; justify-content: space-between; align-items: flex-start;
        margin-top: -10px; padding: 0 2px; z-index: 5;
    }
    .lever-bank {
        background: linear-gradient(180deg, #FFCD11 0%, #c99a00 100%);
        border: 2px solid #111; border-radius: 6px; padding: 5px 4px;
        box-shadow: 0 6px 14px rgba(0,0,0,0.85); width: 110px;
    }
    .bank-title { font-size: 7.5px; font-weight: 900; color: #000; text-align: center; margin-bottom: 3px; text-transform: uppercase; }
    .levers-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3px; }
    .lever-slot {
        background: #181a1f; border-radius: 4px; padding: 3px 1px;
        display: flex; flex-direction: column; align-items: center; border: 1px solid #333;
    }
    .num-badge {
        background: #fff; color: #000; font-size: 7.5px; font-weight: 900;
        width: 13px; height: 13px; border-radius: 50%; display: flex; align-items: center; justify-content: center;
        margin-bottom: 2px;
    }
    input[type=range].mech-lever {
        writing-mode: bt-lr; -webkit-appearance: slider-vertical;
        width: 14px; height: 56px; accent-color: #FFCD11; cursor: grab;
    }
    .lever-tag { font-size: 6.5px; color: #e2e8f0; font-weight: 700; margin-top: 2px; text-align: center; }

    .wheel-wrap {
        width: 84px; height: 84px; border-radius: 50%; border: 8px solid #181a1f;
        box-shadow: 0 0 0 2px #4b5563, 0 8px 16px rgba(0,0,0,0.9);
        position: relative; display: flex; align-items: center; justify-content: center; margin-top: 14px;
    }
    .wheel-hub {
        width: 32px; height: 20px; background: #1f232b; border: 1.5px solid #FFCD11;
        border-radius: 4px; display: flex; align-items: center; justify-content: center;
        font-size: 7px; font-weight: 900; color: #FFCD11;
    }

    .cab-floor {
        display: grid; grid-template-columns: 1fr 1.1fr 1fr; gap: 6px; align-items: end;
        background: #121418; border-top: 2px solid #2b303b; border-radius: 6px; padding: 6px;
    }
    .side-pod {
        background: #1b1e24; border: 1px solid #333844; border-radius: 6px; padding: 5px;
        display: flex; flex-direction: column; align-items: center; gap: 4px;
    }
    .pedal-row { display: flex; gap: 6px; align-items: flex-end; justify-content: center; }
    .pedal-btn {
        background: repeating-linear-gradient(0deg, #272a30, #272a30 3px, #111317 3px, #111317 6px);
        border: 1.5px solid #64748b; border-radius: 4px; color: #fff; font-weight: 800; font-size: 8px;
        cursor: pointer; display: flex; flex-direction: column; align-items: center; justify-content: space-between;
        padding: 3px; transition: 0.1s; box-shadow: 0 3px 6px #000;
    }
    .pedal-btn:active, .pedal-btn.pressed { transform: scale(0.94); border-color: #FFCD11; box-shadow: 0 0 10px rgba(255,205,17,0.5); }
    .p-brake { width: 32px; height: 42px; }
    .p-accel { width: 30px; height: 62px; border-color: #FFCD11; }

    .seat-rim {
        height: 20px; background: linear-gradient(180deg, #2d3139, #15171c);
        border: 1px solid #475569; border-radius: 12px 12px 2px 2px;
        display: flex; align-items: center; justify-content: center; font-size: 8px; color: #94a3b8; font-weight: 700;
    }

    /* 2. CENTER PANEL: MANUAL STYLE GOLD CAD EXCAVATOR WITH BLUE CYLINDERS */
    .center-cad {
        background: #ffffff; border: 1px solid #374151; border-top: 3px solid #FFCD11;
        border-radius: 8px; position: relative; display: flex; flex-direction: column; overflow: hidden;
    }
    .cad-header {
        position: absolute; top: 8px; left: 8px; right: 8px; z-index: 10;
        display: flex; justify-content: space-between; align-items: center; pointer-events: none;
    }
    .cad-badge {
        background: rgba(17, 24, 39, 0.92); color: #FFCD11; padding: 4px 10px;
        border-radius: 5px; font-family: 'Chakra Petch', sans-serif; font-size: 10.5px; font-weight: 700;
        border-left: 3px solid #FFCD11;
    }
    .cam-bar {
        position: absolute; bottom: 8px; left: 8px; right: 8px; z-index: 10;
        background: rgba(17, 24, 39, 0.92); padding: 4px; border-radius: 6px;
        display: flex; gap: 4px; justify-content: center;
    }
    .cam-btn {
        background: #1f2937; color: #e5e7eb; border: 1px solid #4b5563;
        padding: 3px 8px; border-radius: 4px; font-size: 9px; font-weight: 700; cursor: pointer;
    }
    .cam-btn.active { background: #FFCD11; color: #000; border-color: #FFCD11; }

    /* 3. RIGHT PANEL: FULL HYDRAULIC SCHEMATIC */
    .right-iso {
        background: #ffffff; border: 1px solid #374151; border-top: 3px solid #FFCD11;
        border-radius: 8px; position: relative; display: flex; flex-direction: column; overflow: hidden;
    }
    .iso-status-bar {
        position: absolute; bottom: 6px; left: 8px; right: 8px; z-index: 10;
        background: #0f172a; color: #f8fafc; padding: 5px 10px; border-radius: 5px;
        font-size: 9.5px; border-left: 4px solid #FFCD11;
    }
    canvas { width: 100%; height: 100%; display: block; }
</style>
</head>
<body>

    <div class="topbar">
        <div class="brand"><span class="cat-pill">CAT</span><span>395 EXCAVATOR // MANUAL CAD 3D & CABINA DE OPERADOR (M0177089-01)</span></div>
        <div class="hud-pills">
            <div class="pill">PUERTO A2: <b id="hudA2">85 bar</b></div>
            <div class="pill">PUERTO B2: <b id="hudB2">32 bar</b></div>
            <div class="pill">MOTOR C18: <b id="hudRpm">1800 RPM</b></div>
        </div>
    </div>

    <div class="workspace">
        <!-- COLUMNA 1: CABINA VISTA SUPERIOR REALISTA -->
        <div class="cabin-panel">
            <div class="cab-tag">PUESTO DEL OPERADOR (VISTA SUPERIOR)</div>

            <div class="cab-upper">
                <div class="dash-monitor">
                    <div class="dash-lcd">
                        <div class="dial-gauge">
                            <span class="dial-val" id="lcdP1">35</span>
                            <span class="dial-lbl">BAR P1</span>
                        </div>
                        <div class="dial-gauge">
                            <span class="dial-val" id="lcdRpm">1.8k</span>
                            <span class="dial-lbl">RPM</span>
                        </div>
                    </div>
                </div>

                <div class="lever-deck">
                    <div class="lever-bank">
                        <div class="bank-title">Banco Izquierdo</div>
                        <div class="levers-grid">
                            <div class="lever-slot">
                                <span class="num-badge">1</span>
                                <input type="range" class="mech-lever" id="levStick" min="-30" max="30" value="0">
                                <span class="lever-tag">BRAZO</span>
                            </div>
                            <div class="lever-slot">
                                <span class="num-badge">2</span>
                                <input type="range" class="mech-lever" id="levBucket" min="-35" max="35" value="0">
                                <span class="lever-tag">CUCH.</span>
                            </div>
                            <div class="lever-slot">
                                <span class="num-badge">3</span>
                                <input type="range" class="mech-lever" id="levAux" min="-20" max="20" value="0">
                                <span class="lever-tag">AUX</span>
                            </div>
                        </div>
                    </div>

                    <div class="wheel-wrap"><div class="wheel-hub">CAT</div></div>

                    <div class="lever-bank">
                        <div class="bank-title">Banco Derecho</div>
                        <div class="levers-grid">
                            <div class="lever-slot">
                                <span class="num-badge">6</span>
                                <input type="range" class="mech-lever" id="levSwing" min="-25" max="25" value="0">
                                <span class="lever-tag">GIRO</span>
                            </div>
                            <div class="lever-slot">
                                <span class="num-badge">9</span>
                                <input type="range" class="mech-lever" id="levAuto" min="0" max="1" step="1" value="0">
                                <span class="lever-tag">AUTO</span>
                            </div>
                            <div class="lever-slot" style="border-color:#FFCD11;">
                                <span class="num-badge" style="background:#ef4444;color:#fff;">10</span>
                                <input type="range" class="mech-lever" id="levBoom" min="-28" max="35" value="0">
                                <span class="lever-tag" style="color:#FFCD11;">PLUMA</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="cab-floor">
                <div class="side-pod">
                    <span style="font-size:8px; color:#FFCD11; font-weight:800;">CONSOLA IZQ</span>
                    <button class="pedal-btn" style="width:100%; height:26px;" onclick="resetAll()">↺ CENTRAR</button>
                    <button class="pedal-btn" id="lockBtn" style="width:100%; height:26px;" onclick="toggleLock()">🔓 TRABA OFF</button>
                </div>

                <div class="pedal-row">
                    <button class="pedal-btn p-brake" id="btnBrake" onmousedown="brakeOn(true)" onmouseup="brakeOn(false)">
                        <span class="num-badge">13</span>
                        <span>FRENO</span>
                    </button>
                    <button class="pedal-btn p-accel" id="btnAccel" onmousedown="accelOn(true)" onmouseup="accelOn(false)">
                        <span class="num-badge">14</span>
                        <span>ACEL.</span>
                    </button>
                </div>

                <div class="side-pod">
                    <div style="display:flex; align-items:center; gap:3px;">
                        <span class="num-badge">7</span>
                        <span style="font-size:8px; color:#FFCD11; font-weight:800;">ORUGAS</span>
                    </div>
                    <input type="range" id="levTravel" min="-80" max="110" value="0" style="width:100%; accent-color:#FFCD11; cursor:pointer;">
                    <span style="font-size:7.5px; color:#94a3b8;">REV ◄ ► FWD</span>
                </div>
            </div>

            <div class="seat-rim">ASIENTO NEUMÁTICO DEL OPERADOR</div>
        </div>

        <div class="center-cad">
            <div class="cad-header">
                <div class="cad-badge">CAT 395 CAD 3D — CILINDROS HIDRÁULICOS (3, 48, 5, 4)</div>
                <div class="cad-badge" id="camLabel">VISTA: GENERAL</div>
            </div>
            <canvas id="cadCanvas"></canvas>
            <div class="cam-bar">
                <button class="cam-btn active" onclick="setCam('ISO', this)">Vista Completa</button>
                <button class="cam-btn" onclick="setCam('ZOOM', this)">Zoom Cilindros (3, 48, 5, 4)</button>
                <button class="cam-btn" onclick="toggleAutoBtn()">⚡ Auto-Ciclo Pluma</button>
            </div>
        </div>

        <div class="right-iso">
            <div class="cad-header">
                <div class="cad-badge">PLANO OFICIAL (43) VALVE GP - MAIN CONTROL</div>
            </div>
            <canvas id="isoCanvas"></canvas>
            <div class="iso-status-bar" id="logicBar">
                <b>Estado Neutro:</b> Mueve la <b>Palanca 10 (PLUMA)</b> o activa la <b>Palanca 9 (AUTO)</b> para mover los cilindros azules (3) y (48).
            </div>
        </div>
    </div>
<script>
    const cadC = document.getElementById('cadCanvas');
    const cctx = cadC.getContext('2d');
    const isoC = document.getElementById('isoCanvas');
    const ictx = isoC.getContext('2d');

    let tick = 0, locked = false, camView = 'ISO', rpm = 1800, isAccel = false, isBrake = false;
    let prevBoom = 0, boomState = 'HOLD', holdTimer = 0;

    function resize() {
        cadC.width = cadC.parentElement.clientWidth;
        cadC.height = cadC.parentElement.clientHeight;
        isoC.width = isoC.parentElement.clientWidth;
        isoC.height = isoC.parentElement.clientHeight;
    }
    window.addEventListener('resize', resize);
    resize();

    function setCam(v, btn) {
        camView = v;
        document.querySelectorAll('.cam-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        document.getElementById('camLabel').innerText = 'VISTA: ' + btn.innerText.toUpperCase();
    }

    function toggleLock() {
        locked = !locked;
        const b = document.getElementById('lockBtn');
        b.innerText = locked ? '🔒 TRABA ON' : '🔓 TRABA OFF';
        b.style.borderColor = locked ? '#ef4444' : '#64748b';
        if (locked) document.getElementById('levAuto').value = 0;
    }

    function toggleAutoBtn() {
        if (locked) return;
        const el = document.getElementById('levAuto');
        el.value = el.value == '1' ? '0' : '1';
    }

    function accelOn(state) { isAccel = state; document.getElementById('btnAccel').classList.toggle('pressed', state); }
    function brakeOn(state) { isBrake = state; document.getElementById('btnBrake').classList.toggle('pressed', state); }

    function resetAll() {
        document.getElementById('levBoom').value = 0;
        document.getElementById('levStick').value = 0;
        document.getElementById('levBucket').value = 0;
        document.getElementById('levTravel').value = 0;
        document.getElementById('levAuto').value = 0;
    }

    function drawCallout(ctx, x1, y1, x2, y2, num) {
        ctx.save();
        ctx.strokeStyle = '#1e293b'; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
        ctx.fillStyle = '#ffffff';
        ctx.beginPath(); ctx.arc(x2, y2, 10, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        ctx.fillStyle = '#0f172a'; ctx.font = 'bold 9.5px Inter'; ctx.textAlign = 'center';
        ctx.fillText(num, x2, y2 + 3.5);
        ctx.restore();
    }

    function drawPipe(ctx, pts, color, active, rev = false, w = 2.4) {
        ctx.save();
        ctx.strokeStyle = color; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
        ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
        for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
        ctx.stroke();
        if (active) {
            ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 1.4; ctx.setLineDash([4, 6]);
            ctx.lineDashOffset = rev ? tick * 1.4 : -tick * 1.4;
            ctx.stroke();
        }
        ctx.restore();
    }

    function drawSpool(ctx, x, y, w, h, label, active, dir) {
        ctx.save();
        const dy = dir * 5;
        ctx.fillStyle = active ? '#fef08a' : '#ffffff';
        ctx.strokeStyle = active ? '#d97706' : '#475569';
        ctx.lineWidth = active ? 1.8 : 1.1;
        ctx.fillRect(x, y + dy, w, h); ctx.strokeRect(x, y + dy, w, h);
        const s = h / 3;
        ctx.beginPath();
        ctx.moveTo(x, y + dy + s); ctx.lineTo(x + w, y + dy + s);
        ctx.moveTo(x, y + dy + s*2); ctx.lineTo(x + w, y + dy + s*2); ctx.stroke();

        ctx.save();
        ctx.translate(x - 3, y + h/2); ctx.rotate(-Math.PI/2);
        ctx.fillStyle = active ? '#dc2626' : '#334155';
        ctx.font = active ? 'bold 8px Inter' : '7px Inter'; ctx.textAlign = 'center';
        ctx.fillText(label, 0, 0);
        ctx.restore(); ctx.restore();
    }

    function renderHydraulicPlan(action, boomDeg) {
        const w = isoC.width, h = isoC.height;
        ictx.clearRect(0, 0, w, h);

        const cRed = '#ef4444', cBlue = '#0ea5e9', cGreen = '#84cc16';
        const isUp = action === 'BOOM_UP', isDown = action === 'BOOM_DOWN';
        const isStick = action === 'STICK', isBucket = action === 'BUCKET', isTravel = action === 'TRAVEL';
        const isMoving = action !== 'NEUTRO';

        const bx = w * 0.12, by = h * 0.28, bw = w * 0.80, bh = h * 0.60;
        ictx.fillStyle = '#f8fafc'; ictx.strokeStyle = '#64748b'; ictx.lineWidth = 1.4;
        ictx.setLineDash([5, 3]); ictx.strokeRect(bx, by, bw, bh); ictx.setLineDash([]);

        ictx.fillStyle = '#0f172a'; ictx.font = 'bold 8px Inter'; ictx.textAlign = 'right';
        ictx.fillText('(43) VALVE GP - MAIN CONTROL (548-2438)', bx + bw - 4, by - 4);

        const p1Y = by + bh * 0.24, tankY = by + bh * 0.45, p2Y = by + bh * 0.74;
        drawPipe(ictx, [[bx + bw + 22, p1Y], [bx + 10, p1Y]], isMoving ? cRed : cBlue, isMoving, false, 2.5);
        ictx.fillStyle = isMoving ? cRed : cBlue; ictx.fillRect(bx + bw + 10, p1Y - 7, 20, 14);
        ictx.fillStyle = '#fff'; ictx.font = 'bold 8px Inter'; ictx.textAlign = 'center'; ictx.fillText('P1', bx + bw + 20, p1Y + 3);

        drawPipe(ictx, [[bx + 10, tankY], [bx + bw + 8, tankY]], cBlue, isMoving, true, 2);

        drawPipe(ictx, [[bx + bw + 22, p2Y], [bx + 10, p2Y]], (isUp || isStick || isTravel) ? cRed : cBlue, isUp || isStick || isTravel, false, 2.5);
        ictx.fillStyle = cRed; ictx.fillRect(bx + bw + 10, p2Y - 7, 20, 14);
        ictx.fillStyle = '#fff'; ictx.fillText('P2', bx + bw + 20, p2Y + 3);

        const spW = 15, spH = bh * 0.33;
        [
            { n: 'AUX(1)', x: bx + bw*0.08, a: false, d: 0 },
            { n: 'STICK(2)', x: bx + bw*0.28, a: isStick, d: -1 },
            { n: 'BUCKET(1)', x: bx + bw*0.50, a: isBucket, d: -1 },
            { n: 'BOOM(1)', x: bx + bw*0.68, a: isUp || isDown, d: isUp ? -1 : 1 },
            { n: 'TRAVEL(R)', x: bx + bw*0.80, a: isTravel, d: 1 },
            { n: 'STRAIGHT', x: bx + bw*0.91, a: false, d: 0 }
        ].forEach(s => drawSpool(ictx, s.x, by + bh*0.08, spW, spH, s.n, s.a, s.a ? s.d : 0));

        [
            { n: 'STICK(1)', x: bx + bw*0.26, a: isStick, d: -1 },
            { n: 'AUX(2)', x: bx + bw*0.50, a: false, d: 0 },
            { n: 'BOOM(2)', x: bx + bw*0.68, a: isUp, d: -1 },
            { n: 'BUCKET(2)', x: bx + bw*0.80, a: isBucket, d: -1 },
            { n: 'TRAVEL(L)', x: bx + bw*0.91, a: isTravel, d: 1 }
        ].forEach(s => drawSpool(ictx, s.x, by + bh*0.56, spW, spH, s.n, s.a, s.a ? s.d : 0));

        const boomX = bx + bw * 0.68;
        const bdrvX = boomX - 28, bdrvY = by + 10;
        ictx.fillStyle = isDown ? '#FFCD11' : cGreen; ictx.strokeStyle = '#0f172a'; ictx.lineWidth = 1.2;
        ictx.fillRect(bdrvX, bdrvY, 24, 12); ictx.strokeRect(bdrvX, bdrvY, 24, 12);
        ictx.fillStyle = isDown ? '#000' : '#fff'; ictx.font = 'bold 7px Inter'; ictx.fillText('BDRV', bdrvX + 12, bdrvY + 9);

        const headC = isUp ? cRed : (isDown ? cBlue : cGreen);
        const rodC = isDown ? cRed : (isUp ? cBlue : cGreen);
        const cylY = by - 52, cylH = 34, cylW = 15;
        const c3X = boomX - 42, c48X = boomX + 28;
        const boomNorm = (boomDeg + 28) / 63;

        drawPipe(ictx, [[boomX + 4, by + bh*0.08], [boomX + 4, by - 14], [c3X + 7, by - 14], [c3X + 7, cylY + 9]], rodC, isUp || isDown, isUp, 2.2);
        drawPipe(ictx, [[boomX + 12, by + bh*0.08], [boomX + 12, by - 7], [c48X + 7, by - 7], [c48X + 7, cylY + 26]], headC, isUp || isDown, isDown, 2.4);
        drawPipe(ictx, [[boomX + 16, by + bh*0.56], [boomX + 22, by + bh*0.56], [boomX + 22, by - 7]], isUp ? cRed : cBlue, isUp, false, 1.8);

        ictx.fillStyle = rodC; ictx.beginPath(); ictx.roundRect(c3X - 24, by - 20, 20, 11, 4); ictx.fill();
        ictx.fillStyle = '#fff'; ictx.font = 'bold 7.5px Inter'; ictx.fillText('B2', c3X - 14, by - 12);

        ictx.fillStyle = headC; ictx.beginPath(); ictx.roundRect(c48X + 18, by - 13, 20, 11, 4); ictx.fill();
        ictx.fillStyle = '#fff'; ictx.fillText('A2', c48X + 28, by - 5);

        [{ x: c3X, t: '(3) LH' }, { x: c48X, t: '(48) RH' }].forEach(c => {
            ictx.fillStyle = '#fff'; ictx.strokeStyle = '#0f172a'; ictx.lineWidth = 1.3;
            ictx.fillRect(c.x, cylY, cylW, cylH); ictx.strokeRect(c.x, cylY, cylW, cylH);
            const pY = cylY + cylH * (0.68 - boomNorm * 0.45);
            ictx.fillStyle = rodC; ictx.fillRect(c.x + 1, cylY + 1, cylW - 2, pY - cylY - 1);
            ictx.fillStyle = headC; ictx.fillRect(c.x + 1, pY + 4, cylW - 2, (cylY + cylH) - (pY + 4) - 1);
            ictx.fillStyle = '#fff'; ictx.fillRect(c.x + 1, pY, cylW - 2, 4);
            const rL = 7 + boomNorm * 13;
            ictx.fillStyle = '#cbd5e1'; ictx.fillRect(c.x + 5, cylY - rL, 5, rL); ictx.strokeRect(c.x + 5, cylY - rL, 5, rL);
            ictx.fillStyle = '#0f172a'; ictx.font = 'bold 7.5px Inter'; ictx.fillText(c.t, c.x + 7, cylY - rL - 3);
        });
    }
    function renderManualCAD3D(boomDeg, stickDeg, bucketDeg, drivePos) {
        const w = cadC.width, h = cadC.height;
        cctx.clearRect(0, 0, w, h);

        cctx.fillStyle = '#ffffff';
        cctx.fillRect(0, 0, w, h);

        cctx.save();
        if (camView === 'ZOOM') {
            cctx.translate(-w * 0.34, -h * 0.08);
            cctx.scale(1.55, 1.55);
        }

        const cx = w * 0.38 + drivePos * 0.5;
        const cy = h * 0.72;

        const goldBody = '#d9a426';
        const goldDark = '#a67912';
        const goldLight = '#f0c24b';
        const hydBlue = '#1d4ed8';
        const hydBlueLight = '#3b82f6';
        const edgeColor = '#272011';

        cctx.fillStyle = 'rgba(0, 0, 0, 0.08)';
        cctx.beginPath(); cctx.ellipse(cx + 15, cy + 8, 120, 14, 0, 0, Math.PI * 2); cctx.fill();

        const drawGoldTrack = (ox, oy) => {
            cctx.fillStyle = goldDark; cctx.strokeStyle = edgeColor; cctx.lineWidth = 1.5;
            cctx.beginPath(); cctx.roundRect(ox - 88, oy - 24, 176, 26, 12); cctx.fill(); cctx.stroke();
            cctx.fillStyle = goldBody;
            cctx.beginPath(); cctx.roundRect(ox - 80, oy - 19, 160, 16, 8); cctx.fill(); cctx.stroke();
            cctx.fillStyle = goldLight;
            cctx.beginPath(); cctx.arc(ox - 72, oy - 11, 9, 0, Math.PI*2); cctx.fill(); cctx.stroke();
            cctx.beginPath(); cctx.arc(ox + 72, oy - 11, 9, 0, Math.PI*2); cctx.fill(); cctx.stroke();
            for (let r = -48; r <= 48; r += 16) {
                cctx.beginPath(); cctx.arc(ox + r, oy - 6, 4, 0, Math.PI*2); cctx.fill(); cctx.stroke();
            }
        };
        drawGoldTrack(cx - 18, cy - 12);
        drawGoldTrack(cx, cy);

        cctx.fillStyle = goldBody; cctx.strokeStyle = edgeColor; cctx.lineWidth = 1.6;
        cctx.beginPath(); cctx.roundRect(cx - 86, cy - 76, 152, 48, [14, 4, 4, 4]); cctx.fill(); cctx.stroke();
        cctx.fillStyle = goldLight;
        cctx.fillRect(cx - 80, cy - 75, 138, 10);

        cctx.fillStyle = '#475569'; cctx.fillRect(cx - 46, cy - 62, 48, 22); cctx.strokeRect(cx - 46, cy - 62, 48, 22);
        cctx.fillStyle = hydBlueLight;
        cctx.beginPath(); cctx.arc(cx - 32, cy - 51, 7, 0, Math.PI*2); cctx.fill(); cctx.stroke();
        cctx.beginPath(); cctx.arc(cx - 14, cy - 51, 7, 0, Math.PI*2); cctx.fill(); cctx.stroke();

        drawCallout(cctx, cx - 32, cy - 44, cx - 56, cy + 28, '24');
        drawCallout(cctx, cx - 14, cy - 44, cx - 32, cy + 28, '23');
        drawCallout(cctx, cx + 45, cy - 12, cx + 22, cy + 28, '22');

        cctx.fillStyle = goldDark;
        cctx.beginPath(); cctx.roundRect(cx + 8, cy - 108, 52, 48, [6, 10, 0, 0]); cctx.fill(); cctx.stroke();
        cctx.fillStyle = '#fde68a'; cctx.fillRect(cx + 30, cy - 102, 25, 36); cctx.strokeRect(cx + 30, cy - 102, 25, 36);

        cctx.save();
        cctx.translate(cx + 42, cy - 60);
        const bRad = (-36 - boomDeg) * Math.PI / 180;
        cctx.rotate(bRad);

        cctx.fillStyle = goldBody; cctx.strokeStyle = edgeColor; cctx.lineWidth = 1.6;
        cctx.beginPath();
        cctx.moveTo(0, -14); cctx.lineTo(95, -21); cctx.lineTo(175, -9); cctx.lineTo(175, 9); cctx.lineTo(95, 7); cctx.lineTo(0, 15);
        cctx.closePath(); cctx.fill(); cctx.stroke();

        cctx.fillStyle = hydBlue; cctx.fillRect(14, 8, 70, 10); cctx.strokeRect(14, 8, 70, 10);
        cctx.fillStyle = hydBlueLight; cctx.fillRect(18, 12, 72, 11); cctx.strokeRect(18, 12, 72, 11);
        const rodBoom = 34 + boomDeg * 0.55;
        cctx.fillStyle = '#e2e8f0'; cctx.fillRect(90, 14, rodBoom, 6); cctx.strokeRect(90, 14, rodBoom, 6);

        cctx.save();
        cctx.translate(55, 16); cctx.rotate(-bRad);
        drawCallout(cctx, -10, -4, -32, -45, '3');
        drawCallout(cctx, 12, -2, 8, -45, '48');
        cctx.restore();

        cctx.translate(175, 0);
        const sRad = (76 + stickDeg) * Math.PI / 180;
        cctx.rotate(sRad);

        cctx.fillStyle = hydBlueLight; cctx.fillRect(-76, -24, 60, 9); cctx.strokeRect(-76, -24, 60, 9);
        const rodStick = 24 + stickDeg * 0.25;
        cctx.fillStyle = '#e2e8f0'; cctx.fillRect(-16, -22, rodStick, 5); cctx.strokeRect(-16, -22, rodStick, 5);

        cctx.save();
        cctx.translate(-45, -24); cctx.rotate(-bRad - sRad);
        drawCallout(cctx, 0, 0, 18, -32, '5');
        cctx.restore();

        cctx.fillStyle = goldBody;
        cctx.beginPath(); cctx.moveTo(-15, -10); cctx.lineTo(116, -5); cctx.lineTo(116, 5); cctx.lineTo(-15, 10); cctx.closePath(); cctx.fill(); cctx.stroke();

        cctx.fillStyle = hydBlueLight; cctx.fillRect(16, -18, 54, 8); cctx.strokeRect(16, -18, 54, 8);
        const rodBkt = 22 + bucketDeg * 0.2;
        cctx.fillStyle = '#e2e8f0'; cctx.fillRect(70, -16, rodBkt, 4); cctx.strokeRect(70, -16, rodBkt, 4);

        cctx.save();
        cctx.translate(42, -18); cctx.rotate(-bRad - sRad);
        drawCallout(cctx, 0, 0, 26, -28, '4');
        cctx.restore();

        cctx.translate(116, 0);
        cctx.rotate((36 + bucketDeg) * Math.PI / 180);
        cctx.fillStyle = goldDark;
        cctx.beginPath(); cctx.moveTo(0, 0); cctx.lineTo(28, 4); cctx.quadraticCurveTo(40, 28, 15, 36); cctx.lineTo(-6, 22); cctx.closePath(); cctx.fill(); cctx.stroke();
        cctx.fillStyle = goldLight;
        cctx.beginPath(); cctx.moveTo(-6, 22); cctx.lineTo(-16, 28); cctx.lineTo(-4, 30); cctx.closePath(); cctx.fill(); cctx.stroke();

        cctx.restore(); cctx.restore();
    }

    function loop() {
        tick++;
        if (isAccel) rpm = Math.min(2100, rpm + 12);
        else if (isBrake) rpm = Math.max(900, rpm - 18);
        else rpm = rpm > 1800 ? rpm - 5 : (rpm < 1800 ? rpm + 5 : 1800);

        document.getElementById('hudRpm').innerText = Math.round(rpm) + ' RPM';
        document.getElementById('lcdRpm').innerText = (rpm / 1000).toFixed(1) + 'k';

        if (document.getElementById('levAuto').value == '1' && !locked) {
            document.getElementById('levBoom').value = (Math.sin(tick * 0.04) * 28).toFixed(1);
        }

        const boomDeg = locked ? prevBoom : parseFloat(document.getElementById('levBoom').value);
        const stickDeg = locked ? 0 : parseFloat(document.getElementById('levStick').value);
        const bucketDeg = locked ? 0 : parseFloat(document.getElementById('levBucket').value);
        const drivePos = locked ? 0 : parseFloat(document.getElementById('levTravel').value);

        let action = 'NEUTRO';
        if (!locked && !isBrake) {
            if (boomDeg - prevBoom > 0.08) { boomState = 'UP'; holdTimer = 14; }
            else if (prevBoom - boomDeg > 0.08) { boomState = 'DOWN'; holdTimer = 14; }
            else if (holdTimer > 0) holdTimer--;
            else boomState = 'HOLD';

            if (boomState === 'UP') action = 'BOOM_UP';
            else if (boomState === 'DOWN') action = 'BOOM_DOWN';
            else if (Math.abs(stickDeg) > 3) action = 'STICK';
            else if (Math.abs(bucketDeg) > 3) action = 'BUCKET';
            else if (Math.abs(drivePos) > 5) action = 'TRAVEL';
        }
        prevBoom = boomDeg;

        const logic = document.getElementById('logicBar');
        if (locked || isBrake) {
            document.getElementById('hudA2').innerText = '85 bar'; document.getElementById('hudB2').innerText = '32 bar';
            document.getElementById('lcdP1').innerText = '35';
            logic.innerHTML = '<b>Sistema Bloqueado / Frenado:</b> Sin señal piloto hacia los carretes de control.';
        } else if (action === 'BOOM_UP') {
            const p = Math.round(215 + (rpm / 2100) * 135);
            document.getElementById('hudA2').innerText = p + ' bar'; document.getElementById('hudB2').innerText = '18 bar';
            document.getElementById('lcdP1').innerText = p;
            logic.innerHTML = '<b>Palanca 10 Arriba (Subir Pluma):</b> Confluencia <b>P1 + P2</b> en <b>BOOM(1)</b> y <b>BOOM(2)</b> → Puerto <b>A2</b> extiende cilindros azules (3) y (48).';
        } else if (action === 'BOOM_DOWN') {
            document.getElementById('hudA2').innerText = '24 bar'; document.getElementById('hudB2').innerText = '135 bar';
            document.getElementById('lcdP1').innerText = '135';
            logic.innerHTML = '<b>Palanca 10 Abajo (Bajar Pluma):</b> Válvula <b>BDRV</b> abre retorno de <b>A2</b> mientras <b>BOOM(1)</b> presuriza puerto <b>B2</b>.';
        } else if (action !== 'NEUTRO') {
            document.getElementById('lcdP1').innerText = '195';
            logic.innerHTML = `<b>Palanca Activa (${action}):</b> Carrete desplazado dirigiendo flujo de alta presión desde el bloque principal (43).`;
        } else {
            document.getElementById('hudA2').innerText = '85 bar'; document.getElementById('hudB2').innerText = '32 bar';
            document.getElementById('lcdP1').innerText = '35';
            logic.innerHTML = '<b>Estado Neutro:</b> Mueve la <b>Palanca 10 (PLUMA)</b> en el banco derecho o activa la <b>Palanca 9 (AUTO)</b> para ver el flujo.';
        }

        renderHydraulicPlan(action, boomDeg);
        renderManualCAD3D(boomDeg, stickDeg, bucketDeg, drivePos);
        requestAnimationFrame(loop);
    }
    loop();
</script>
</body>
</html>
"""

components.html(html_cat_cad, height=670, scrolling=False)
