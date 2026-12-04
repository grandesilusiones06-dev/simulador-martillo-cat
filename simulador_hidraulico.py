import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="CAT 395 DIGITAL TWIN - Simulador Hidráulico 3D",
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

html_twin = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<style>
    @import url('https://googleapis.com');
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Inter', sans-serif; user-select: none; }
    body { background: #121418; color: #f8fafc; height: 100vh; display: flex; flex-direction: column; overflow: hidden; }

    /* TOP BAR */
    .topbar {
        height: 40px; background: #181a20; border-bottom: 3px solid #FFCD11;
        display: flex; align-items: center; justify-content: space-between; padding: 0 16px;
    }
    .brand { display: flex; align-items: center; gap: 10px; font-family: 'Chakra Petch', sans-serif; font-size: 15px; font-weight: 700; }
    .cat-pill { background: #FFCD11; color: #000; padding: 2px 8px; border-radius: 3px; font-weight: 900; }
    .top-controls { display: flex; align-items: center; gap: 12px; font-size: 11px; }
    .rpm-box { background: #0c0d10; border: 1px solid #333; padding: 3px 10px; border-radius: 4px; display: flex; align-items: center; gap: 8px; }
    .rpm-box b { color: #FFCD11; font-family: 'Chakra Petch', sans-serif; }

    /* 3-COLUMN DIGITAL TWIN LAYOUT (EXACTLY LIKE REFERENCE PHOTO) */
    .workspace {
        height: calc(100vh - 40px);
        display: grid;
        grid-template-columns: 270px 1.15fr 1fr;
        gap: 6px;
        padding: 6px;
        background: #0d0e12;
    }

    /* 1. LEFT PANEL: OPERATOR CONTROLS & JOYSTICKS */
    .left-console {
        background: linear-gradient(180deg, #1e2128 0%, #14161b 100%);
        border: 1px solid #2e323d; border-top: 3px solid #FFCD11; border-radius: 8px;
        padding: 10px; display: flex; flex-direction: column; justify-content: space-between;
    }
    .sec-title {
        font-family: 'Chakra Petch', sans-serif; font-size: 11px; font-weight: 700; color: #FFCD11;
        text-transform: uppercase; letter-spacing: 0.5px; border-bottom: 1px solid #2c303a; padding-bottom: 4px; margin-bottom: 6px;
    }
    .joys-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
    .joy-card {
        background: #121419; border: 1px solid #2b2f3a; border-radius: 8px; padding: 8px 4px;
        display: flex; flex-direction: column; align-items: center;
    }
    .joy-name { font-size: 9.5px; font-weight: 800; color: #e2e8f0; margin-bottom: 4px; text-align: center; }
    .joy-pad {
        width: 82px; height: 82px; border-radius: 50%;
        background: radial-gradient(circle, #2a2e38 20%, #090a0d 85%);
        border: 2px solid #475569; position: relative; cursor: grab;
        box-shadow: inset 0 4px 12px #000;
    }
    .joy-pad:active { cursor: grabbing; border-color: #FFCD11; }
    .joy-knob {
        width: 26px; height: 26px; border-radius: 50%;
        background: radial-gradient(circle at 35% 35%, #FFCD11, #b48600);
        border: 2px solid #fff; position: absolute; top: 26px; left: 26px;
        box-shadow: 0 3px 8px rgba(0,0,0,0.9); pointer-events: none;
    }
    .joy-sub { font-size: 8.5px; color: #94a3b8; text-align: center; margin-top: 5px; line-height: 1.2; }

    /* TRAVEL LEVERS */
    .travel-box { background: #121419; border: 1px solid #2b2f3a; border-radius: 8px; padding: 8px; }
    .levers-row { display: flex; justify-content: space-around; align-items: center; margin-top: 4px; }
    .lever-col { display: flex; flex-direction: column; align-items: center; gap: 4px; font-size: 9px; color: #cbd5e1; }
    input[type=range].v-slider {
        writing-mode: bt-lr; -webkit-appearance: slider-vertical;
        width: 14px; height: 64px; accent-color: #FFCD11; cursor: pointer;
    }

    /* PRESSURE TAPS (PUNTOS DE TOMA) */
    .taps-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 5px; }
    .tap-item { background: #0c0e12; border-left: 3px solid #FFCD11; padding: 4px 7px; border-radius: 4px; }
    .tap-lbl { font-size: 8.5px; color: #94a3b8; font-weight: 700; }
    .tap-val { font-family: 'Chakra Petch', sans-serif; font-size: 13px; font-weight: 700; color: #38bdf8; }

    .btn-demo {
        width: 100%; padding: 7px; border-radius: 6px; border: none;
        background: #FFCD11; color: #000; font-family: 'Chakra Petch', sans-serif;
        font-weight: 800; font-size: 11px; cursor: pointer; text-transform: uppercase;
        box-shadow: 0 0 12px rgba(255,205,17,0.3);
    }
    .btn-demo.running { background: #22c55e; color: #000; }

    /* 2. CENTER PANEL: 3D CAD DIGITAL TWIN VIEWPORT */
    .center-cad {
        background: #e5e7eb; border: 1px solid #374151; border-top: 3px solid #FFCD11;
        border-radius: 8px; position: relative; display: flex; flex-direction: column; overflow: hidden;
    }
    .cad-header {
        position: absolute; top: 8px; left: 8px; right: 8px; z-index: 10;
        display: flex; justify-content: space-between; align-items: center; pointer-events: none;
    }
    .cad-badge {
        background: rgba(17, 24, 39, 0.9); color: #FFCD11; padding: 4px 10px;
        border-radius: 5px; font-family: 'Chakra Petch', sans-serif; font-size: 11px; font-weight: 700;
        border-left: 3px solid #FFCD11;
    }
    .cam-bar {
        position: absolute; bottom: 8px; left: 8px; right: 8px; z-index: 10;
        background: rgba(17, 24, 39, 0.9); padding: 5px; border-radius: 6px;
        display: flex; gap: 4px; justify-content: center;
    }
    .cam-btn {
        background: #1f2937; color: #e5e7eb; border: 1px solid #4b5563;
        padding: 4px 8px; border-radius: 4px; font-size: 9.5px; font-weight: 700; cursor: pointer;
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
        font-size: 10px; border-left: 4px solid #FFCD11;
    }
    canvas { width: 100%; height: 100%; display: block; }
</style>
</head>
<body>

    <div class="topbar">
        <div class="brand"><span class="cat-pill">CAT</span><span>SIMULADOR HIDRÁULICO 3D // CAT 395 NEXT-GEN (M0177089-01)</span></div>
        <div class="top-controls">
            <div class="rpm-box">
                <span>MOTOR C18:</span>
                <input type="range" id="rpmSlider" min="900" max="2100" step="100" value="1800" style="width:90px; accent-color:#FFCD11;">
                <b id="rpmVal">1800 RPM</b>
            </div>
            <div class="rpm-box"><span>ESTADO: <b id="sysState" style="color:#22c55e;">OPERATIVO</b></span></div>
        </div>
    </div>

    <div class="workspace">
        <!-- COLUMNA 1: MANDOS DEL OPERADOR -->
        <div class="left-console">
            <div>
                <div class="sec-title">🕹️ Joysticks Piloto ISO (Arrastra)</div>
                <div class="joys-grid">
                    <div class="joy-card">
                        <div class="joy-name">JOYSTICK IZQ (2)</div>
                        <div class="joy-pad" id="padLeft"><div class="joy-knob" id="knobLeft"></div></div>
                        <div class="joy-sub">Arr: Estirar Brazo<br>Abj: Recoger Brazo</div>
                    </div>
                    <div class="joy-card">
                        <div class="joy-name">JOYSTICK DER (1)</div>
                        <div class="joy-pad" id="padRight"><div class="joy-knob" id="knobRight"></div></div>
                        <div class="joy-sub">Arr: Bajar Pluma<br>Abj: Subir Pluma</div>
                    </div>
                </div>
            </div>

            <div class="travel-box">
                <div class="sec-title">🚜 Traslación Orugas (22 / 23)</div>
                <div class="levers-row">
                    <div class="lever-col">
                        <span>FWD</span>
                        <input type="range" class="v-slider" id="trackL" min="-100" max="100" value="0">
                        <span>Oruga Izq</span>
                    </div>
                    <div class="lever-col">
                        <span>FWD</span>
                        <input type="range" class="v-slider" id="trackR" min="-100" max="100" value="0">
                        <span>Oruga Der</span>
                    </div>
                </div>
            </div>

            <div>
                <div class="sec-title">📟 Puntos de Toma (Taps)</div>
                <div class="taps-grid">
                    <div class="tap-item"><div class="tap-lbl">PUERTO A2 (3 & 48)</div><div class="tap-val" id="tapA2">85 bar</div></div>
                    <div class="tap-item"><div class="tap-lbl">PUERTO B2 (3 & 48)</div><div class="tap-val" id="tapB2">32 bar</div></div>
                    <div class="tap-item"><div class="tap-lbl">BOMBA P1 → BOOM1</div><div class="tap-val" id="tapP1">35 bar</div></div>
                    <div class="tap-item"><div class="tap-lbl">BOMBA P2 → BOOM2</div><div class="tap-val" id="tapP2">35 bar</div></div>
                </div>
            </div>

            <button class="btn-demo" id="autoBtn" onclick="toggleAuto()">⚡ DEMO AUTOMÁTICA EN VIVO</button>
                    </div>

        <div class="center-cad">
            <div class="cad-header">
                <div class="cad-badge">GEMELO DIGITAL 3D — CAT 395 (CILINDROS 3 & 48)</div>
                <div class="cad-badge" id="camLabel">VISTA: ISOMÉTRICA 3D</div>
            </div>
            <canvas id="cadCanvas"></canvas>
            <div class="cam-bar">
                <button class="cam-btn active" onclick="setCam('ISO', this)">Cámara Isométrica</button>
                <button class="cam-btn" onclick="setCam('SIDE', this)">Lateral</button>
                <button class="cam-btn" onclick="setCam('ZOOM', this)">Detalle Cilindros 3 & 48</button>
                <button class="cam-btn" onclick="resetMachine()">↺ Centrar Máquina</button>
            </div>
        </div>

        <div class="right-iso">
            <div class="cad-header">
                <div class="cad-badge">PLANO OFICIAL (43) VALVE GP - MAIN CONTROL</div>
            </div>
            <canvas id="isoCanvas"></canvas>
            <div class="iso-status-bar" id="logicBar">
                <b>Estado Neutro:</b> Válvula <b>BDRV</b> bloquea el puerto <b>A2</b>. Arrastra el <b>Joystick Derecho</b> o pulsa <b>Demo Automática</b> para ver el flujo.
            </div>
        </div>
    </div>

<script>
    const cadC = document.getElementById('cadCanvas');
    const cctx = cadC.getContext('2d');
    const isoC = document.getElementById('isoCanvas');
    const ictx = isoC.getContext('2d');

    let tick = 0, autoMode = false, camView = 'ISO';
    let boomAngle = 0, stickAngle = 0, bucketAngle = 0, drivePos = 0;
    let joyL = { x: 0, y: 0 }, joyR = { x: 0, y: 0 };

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

    function toggleAuto() {
        autoMode = !autoMode;
        const b = document.getElementById('autoBtn');
        b.classList.toggle('running', autoMode);
        b.innerText = autoMode ? '⏸ DETENER DEMO AUTOMÁTICA' : '⚡ DEMO AUTOMÁTICA EN VIVO';
    }

    function resetMachine() {
        autoMode = false;
        document.getElementById('autoBtn').classList.remove('running');
        document.getElementById('autoBtn').innerText = '⚡ DEMO AUTOMÁTICA EN VIVO';
        boomAngle = 0; stickAngle = 0; bucketAngle = 0; drivePos = 0;
        document.getElementById('trackL').value = 0;
        document.getElementById('trackR').value = 0;
    }

    function setupJoystick(padId, knobId, targetObj) {
        const pad = document.getElementById(padId);
        const knob = document.getElementById(knobId);
        let dragging = false;

        function updatePos(e) {
            if (!dragging) return;
            const rect = pad.getBoundingClientRect();
            const cx = rect.left + rect.width / 2;
            const cy = rect.top + rect.height / 2;
            let dx = (e.clientX - cx) / (rect.width / 2 - 13);
            let dy = (e.clientY - cy) / (rect.height / 2 - 13);
            const dist = Math.hypot(dx, dy);
            if (dist > 1) { dx /= dist; dy /= dist; }
            targetObj.x = dx; targetObj.y = dy;
            knob.style.transform = `translate(${dx * 26}px, ${dy * 26}px)`;
        }

        pad.addEventListener('mousedown', (e) => { dragging = true; autoMode = false; updatePos(e); });
        window.addEventListener('mousemove', updatePos);
        window.addEventListener('mouseup', () => {
            if (!dragging) return;
            dragging = false;
            targetObj.x = 0; targetObj.y = 0;
            knob.style.transform = 'translate(0px, 0px)';
        });
    }
    setupJoystick('padLeft', 'knobLeft', joyL);
    setupJoystick('padRight', 'knobRight', joyR);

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

    function renderHydraulicPlan(action) {
        const w = isoC.width, h = isoC.height;
        ictx.clearRect(0, 0, w, h);

        const cRed = '#ef4444', cBlue = '#0ea5e9', cGreen = '#84cc16';
        const isUp = action === 'BOOM_UP', isDown = action === 'BOOM_DOWN';
        const isStick = action.includes('STICK'), isBucket = action.includes('BUCKET');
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

        drawPipe(ictx, [[bx + bw + 22, p2Y], [bx + 10, p2Y]], (isUp || isStick) ? cRed : cBlue, isUp || isStick, false, 2.5);
        ictx.fillStyle = cRed; ictx.fillRect(bx + bw + 10, p2Y - 7, 20, 14);
        ictx.fillStyle = '#fff'; ictx.fillText('P2', bx + bw + 20, p2Y + 3);

        const spW = 15, spH = bh * 0.33;
        [
            { n: 'AUX(1)', x: bx + bw*0.08, a: false, d: 0 },
            { n: 'STICK(2)', x: bx + bw*0.28, a: isStick, d: action === 'STICK_OUT' ? -1 : 1 },
            { n: 'BUCKET(1)', x: bx + bw*0.50, a: isBucket, d: action === 'BUCKET_CURL' ? -1 : 1 },
            { n: 'BOOM(1)', x: bx + bw*0.68, a: isUp || isDown, d: isUp ? -1 : 1 },
            { n: 'TRAVEL(R)', x: bx + bw*0.80, a: action === 'TRAVEL', d: 1 },
            { n: 'STRAIGHT', x: bx + bw*0.91, a: false, d: 0 }
        ].forEach(s => drawSpool(ictx, s.x, by + bh*0.08, spW, spH, s.n, s.a, s.a ? s.d : 0));

        [
            { n: 'STICK(1)', x: bx + bw*0.26, a: isStick, d: action === 'STICK_OUT' ? -1 : 1 },
            { n: 'AUX(2)', x: bx + bw*0.50, a: false, d: 0 },
            { n: 'BOOM(2)', x: bx + bw*0.68, a: isUp, d: -1 },
            { n: 'BUCKET(2)', x: bx + bw*0.80, a: isBucket, d: action === 'BUCKET_CURL' ? -1 : 1 },
            { n: 'TRAVEL(L)', x: bx + bw*0.91, a: action === 'TRAVEL', d: 1 }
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
        const boomNorm = (boomAngle + 28) / 63;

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

    function renderDigitalTwin3D() {
        const w = cadC.width, h = cadC.height;
        cctx.clearRect(0, 0, w, h);

        const bg = cctx.createRadialGradient(w/2, h/2, 20, w/2, h/2, w*0.7);
        bg.addColorStop(0, '#f3f4f6'); bg.addColorStop(1, '#cbd5e1');
        cctx.fillStyle = bg; cctx.fillRect(0, 0, w, h);

        cctx.strokeStyle = 'rgba(100, 116, 139, 0.25)'; cctx.lineWidth = 1;
        const floorY = h * 0.72;
        for (let i = -8; i <= 8; i++) {
            cctx.beginPath(); cctx.moveTo(w/2 + i * 45, floorY - 70); cctx.lineTo(w/2 + i * 95, h); cctx.stroke();
        }
        for (let y = floorY - 60; y < h; y += 24) {
            cctx.beginPath(); cctx.moveTo(0, y); cctx.lineTo(w, y); cctx.stroke();
        }

        cctx.save();
        if (camView === 'ZOOM') {
            cctx.translate(-w * 0.18, -h * 0.12);
            cctx.scale(1.55, 1.55);
        }

        const cx = w * 0.42 + drivePos * 0.5, cy = floorY;

        cctx.fillStyle = 'rgba(15, 23, 42, 0.18)';
        cctx.beginPath(); cctx.ellipse(cx, cy + 6, 95, 16, 0, 0, Math.PI*2); cctx.fill();

        const drawTrack = (ox, oy) => {
            cctx.fillStyle = '#334155'; cctx.strokeStyle = '#0f172a'; cctx.lineWidth = 1.8;
            cctx.beginPath(); cctx.roundRect(ox - 78, oy - 22, 156, 24, 11); cctx.fill(); cctx.stroke();
            cctx.fillStyle = '#94a3b8';
            cctx.beginPath(); cctx.arc(ox - 62, oy - 10, 8, 0, Math.PI*2); cctx.fill();
            cctx.beginPath(); cctx.arc(ox + 62, oy - 10, 8, 0, Math.PI*2); cctx.fill();
        };
        if (camView === 'ISO') drawTrack(cx - 14, cy - 12);
        drawTrack(cx, cy);

        cctx.fillStyle = '#e2e8f0'; cctx.strokeStyle = '#1e293b'; cctx.lineWidth = 1.8;
        cctx.beginPath(); cctx.roundRect(cx - 76, cy - 72, 138, 46, [12, 4, 4, 4]); cctx.fill(); cctx.stroke();

        cctx.fillStyle = '#FFCD11'; cctx.fillRect(cx - 75, cy - 52, 90, 14);
        cctx.fillStyle = '#0f172a'; cctx.font = '900 10px Inter'; cctx.fillText('CAT 395', cx - 68, cy - 41);

        cctx.fillStyle = '#ef4444'; cctx.fillRect(cx - 28, cy - 66, 16, 12);
        cctx.fillStyle = '#2563eb'; cctx.fillRect(cx - 10, cy - 66, 16, 12);

        cctx.fillStyle = '#334155';
        cctx.beginPath(); cctx.roundRect(cx + 8, cy - 104, 48, 46, [6, 10, 0, 0]); cctx.fill(); cctx.stroke();
        cctx.fillStyle = '#7dd3fc'; cctx.fillRect(cx + 28, cy - 98, 24, 34);

        cctx.save();
        cctx.translate(cx + 36, cy - 56);
        const bRad = (-38 - boomAngle) * Math.PI / 180;
        cctx.rotate(bRad);

        cctx.fillStyle = '#cbd5e1'; cctx.strokeStyle = '#0f172a'; cctx.lineWidth = 1.8;
        cctx.beginPath(); cctx.moveTo(0, -13); cctx.lineTo(88, -18); cctx.lineTo(162, -8); cctx.lineTo(162, 8); cctx.lineTo(88, 6); cctx.lineTo(0, 14); cctx.closePath(); cctx.fill(); cctx.stroke();

        cctx.fillStyle = '#1d4ed8'; cctx.fillRect(14, 8, 66, 9);
        cctx.fillStyle = '#2563eb'; cctx.fillRect(18, 12, 68, 11); cctx.strokeRect(18, 12, 68, 11);
        const rodLen = 32 + boomAngle * 0.5;
        cctx.fillStyle = '#f8fafc'; cctx.fillRect(86, 14, rodLen, 6); cctx.strokeRect(86, 14, rodLen, 6);

        cctx.save();
        cctx.translate(52, 18); cctx.rotate(-bRad);
        cctx.fillStyle = '#FFCD11'; cctx.strokeStyle = '#000'; cctx.lineWidth = 1.3;
        cctx.beginPath(); cctx.arc(-15, -28, 9, 0, Math.PI*2); cctx.fill(); cctx.stroke();
        cctx.beginPath(); cctx.arc(15, -28, 9, 0, Math.PI*2); cctx.fill(); cctx.stroke();
        cctx.fillStyle = '#000'; cctx.font = 'bold 9px Inter'; cctx.textAlign = 'center';
        cctx.fillText('3', -15, -25); cctx.fillText('48', 15, -25);
        cctx.restore();

        cctx.translate(162, 0);
        cctx.rotate((78 + stickAngle) * Math.PI / 180);
        cctx.fillStyle = '#2563eb'; cctx.fillRect(-72, -22, 56, 8);
        cctx.fillStyle = '#f8fafc'; cctx.fillRect(-16, -20, 22 + stickAngle * 0.2, 4);
        cctx.fillStyle = '#cbd5e1'; cctx.strokeStyle = '#0f172a'; cctx.lineWidth = 1.8;
        cctx.beginPath(); cctx.moveTo(-14, -9); cctx.lineTo(108, -5); cctx.lineTo(108, 5); cctx.lineTo(-14, 9); cctx.closePath(); cctx.fill(); cctx.stroke();

        cctx.translate(108, 0);
        cctx.rotate((36 + bucketAngle) * Math.PI / 180);
        cctx.fillStyle = '#334155'; cctx.strokeStyle = '#0f172a'; cctx.lineWidth = 1.8;
        cctx.beginPath(); cctx.moveTo(0, 0); cctx.lineTo(25, 4); cctx.quadraticCurveTo(36, 25, 14, 32); cctx.lineTo(-5, 20); cctx.closePath(); cctx.fill(); cctx.stroke();

        cctx.restore(); cctx.restore();
    }

    function loop() {
        tick++;
        const rpm = parseFloat(document.getElementById('rpmSlider').value);
        document.getElementById('rpmVal').innerText = rpm + ' RPM';
        const speed = (rpm / 1800) * 0.65;

        let action = 'NEUTRO';
        if (autoMode) {
            const s = Math.sin(tick * 0.04);
            boomAngle = s * 28;
            stickAngle = Math.cos(tick * 0.04) * 18;
            action = Math.cos(tick * 0.04) > 0 ? 'BOOM_UP' : 'BOOM_DOWN';
        } else {
            if (Math.abs(joyR.y) > 0.1) {
                boomAngle = Math.max(-28, Math.min(35, boomAngle - joyR.y * speed));
                action = joyR.y < 0 ? 'BOOM_UP' : 'BOOM_DOWN';
            } else if (Math.abs(joyR.x) > 0.1) {
                bucketAngle = Math.max(-35, Math.min(35, bucketAngle + joyR.x * speed));
                action = joyR.x < 0 ? 'BUCKET_CURL' : 'BUCKET_DUMP';
            } else if (Math.abs(joyL.y) > 0.1) {
                stickAngle = Math.max(-30, Math.min(30, stickAngle - joyL.y * speed));
                action = joyL.y < 0 ? 'STICK_OUT' : 'STICK_IN';
            }
            const tL = parseFloat(document.getElementById('trackL').value);
            const tR = parseFloat(document.getElementById('trackR').value);
            if (Math.abs(tL) > 5 || Math.abs(tR) > 5) {
                drivePos = Math.max(-80, Math.min(120, drivePos + ((tL + tR) / 200) * speed * 1.5));
                if (action === 'NEUTRO') action = 'TRAVEL';
            }
        }

        const logic = document.getElementById('logicBar');
        if (action === 'BOOM_UP') {
            const p = Math.round(215 + (rpm / 2100) * 135);
            document.getElementById('tapA2').innerText = p + ' bar'; document.getElementById('tapB2').innerText = '18 bar';
            document.getElementById('tapP1').innerText = p + ' bar'; document.getElementById('tapP2').innerText = p + ' bar';
            logic.innerHTML = '<b>ELEVANDO PLUMA:</b> Confluencia <b>P1 + P2</b> en <b>BOOM(1)</b> y <b>BOOM(2)</b> → Puerto <b>A2</b> presuriza cilindros (3) y (48).';
        } else if (action === 'BOOM_DOWN') {
            document.getElementById('tapA2').innerText = '24 bar'; document.getElementById('tapB2').innerText = '135 bar';
            document.getElementById('tapP1').innerText = '135 bar'; document.getElementById('tapP2').innerText = '35 bar';
            logic.innerHTML = '<b>BAJANDO PLUMA:</b> Señal piloto abre <b>BDRV</b> drenando <b>A2</b> al tanque mientras <b>BOOM(1)</b> envía presión a <b>B2</b>.';
        } else if (action !== 'NEUTRO') {
            document.getElementById('tapP1').innerText = '195 bar';
            logic.innerHTML = `<b>CIRCUITO ACTIVO (${action}):</b> Carrete desplazado dirigiendo flujo de alta presión desde la válvula principal (43).`;
        } else {
            document.getElementById('tapA2').innerText = '85 bar'; document.getElementById('tapB2').innerText = '32 bar';
            document.getElementById('tapP1').innerText = '35 bar'; document.getElementById('tapP2').innerText = '35 bar';
            logic.innerHTML = '<b>Estado Neutro:</b> Válvula <b>BDRV</b> bloquea el puerto <b>A2</b>. Arrastra el <b>Joystick Derecho</b> o pulsa <b>Demo Automática</b> para operar.';
        }

        renderHydraulicPlan(action);
        renderDigitalTwin3D();
        requestAnimationFrame(loop);
    }
    loop();
</script>
</body>
</html>
"""

components.html(html_twin, height=670, scrolling=False)
