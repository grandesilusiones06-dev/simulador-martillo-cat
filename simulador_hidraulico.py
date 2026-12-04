import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="CAT 395 - Simulador Hidráulico y Cabina M0177089-01",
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

html_cat395 = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Roboto, Arial, sans-serif; user-select: none; }
    body { background-color: #0e0e0e; color: #ffffff; height: 100vh; display: flex; flex-direction: column; overflow: hidden; }
    
    /* BARRA SUPERIOR CATERPILLAR */
    .cat-header {
        background: linear-gradient(90deg, #161616 0%, #262626 50%, #161616 100%);
        border-bottom: 4px solid #FFCD11;
        height: 44px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 18px;
    }
    .cat-logo { display: flex; align-items: center; gap: 10px; font-weight: 900; font-size: 16px; letter-spacing: 0.8px; }
    .cat-badge { background: #FFCD11; color: #000; padding: 2px 8px; border-radius: 2px; font-weight: 900; font-size: 15px; }
    .cat-status { display: flex; gap: 14px; font-size: 12px; color: #ccc; }
    .status-pill { background: #090909; border: 1px solid #3a3a3a; padding: 3px 10px; border-radius: 3px; }
    .status-pill span { color: #FFCD11; font-weight: bold; }

    /* ÁREA SUPERIOR: PLANO ISO CAT 395 (IZQ) + EXCAVADORA EN OBRA (DER) */
    .top-workspace {
        display: grid;
        grid-template-columns: 1fr 1fr;
        height: 55vh;
        border-bottom: 4px solid #2a2a2a;
    }
    .panel { position: relative; display: flex; flex-direction: column; overflow: hidden; }
    .panel-left { background-color: #f8fafc; border-right: 3px solid #1a1a1a; }
    .panel-right { background-color: #1f1a14; }
    
    .panel-tag {
        position: absolute; top: 8px; left: 8px; z-index: 10;
        background: rgba(15, 15, 15, 0.92); color: #FFCD11;
        border-left: 4px solid #FFCD11; padding: 4px 10px;
        font-size: 11px; font-weight: bold; text-transform: uppercase; letter-spacing: 0.5px;
    }
    .legend-bar {
        position: absolute; bottom: 6px; left: 8px; z-index: 10;
        background: rgba(255, 255, 255, 0.92); color: #111;
        border: 1px solid #cbd5e1; padding: 3px 8px; border-radius: 3px;
        font-size: 10px; font-weight: bold; display: flex; gap: 10px;
    }
    .dot { display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 3px; vertical-align: middle; }
    canvas { width: 100%; height: 100%; display: block; }

    /* ÁREA INFERIOR: CABINA COMPLETA DEL OPERADOR CAT 395 */
    .cab-interior {
        height: calc(45vh - 44px);
        background: radial-gradient(circle at 50% 20%, #2c2c2c 0%, #141414 85%);
        display: grid;
        grid-template-columns: 1.15fr 0.85fr 1.15fr;
        gap: 10px;
        padding: 10px 14px;
        border-top: 2px solid #444;
    }

    /* CONSOLAS LATERALES CON JOYSTICKS ERGONÓMICOS */
    .armrest-console {
        background: linear-gradient(180deg, #222 0%, #171717 100%);
        border: 1px solid #3c3c3c;
        border-top: 3px solid #FFCD11;
        border-radius: 8px;
        padding: 8px 12px;
        display: grid;
        grid-template-columns: 95px 1fr;
        gap: 10px;
        align-items: center;
    }
    .joystick-pod {
        background: #111;
        border: 2px solid #333;
        border-radius: 10px;
        height: 100%;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        position: relative;
        padding: 4px;
    }
    .joy-base {
        width: 64px; height: 64px; border-radius: 50%;
        background: radial-gradient(circle, #2a2a2a 30%, #0a0a0a 90%);
        border: 2px solid #555; position: relative;
        display: flex; align-items: center; justify-content: center;
    }
    .joy-stick {
        width: 24px; height: 34px; border-radius: 8px;
        background: linear-gradient(90deg, #111, #333, #111);
        border: 2px solid #FFCD11;
        position: absolute;
        transition: transform 0.08s ease-out;
        box-shadow: 0 4px 8px rgba(0,0,0,0.8);
    }
    .joy-cap {
        width: 14px; height: 6px; background: #FFCD11;
        border-radius: 2px; margin: 3px auto;
    }
    .joy-label { font-size: 9px; color: #FFCD11; font-weight: bold; margin-top: 6px; text-align: center; }

    .sliders-area { display: flex; flex-direction: column; justify-content: space-between; height: 100%; }
    .console-header { font-size: 11px; color: #FFCD11; font-weight: bold; text-transform: uppercase; border-bottom: 1px solid #333; padding-bottom: 3px; display: flex; justify-content: space-between; }
    .ctrl-group { margin: 3px 0; }
    .ctrl-top { display: flex; justify-content: space-between; font-size: 11px; color: #e2e8f0; margin-bottom: 2px; }
    .ctrl-val { color: #FFCD11; font-family: monospace; font-weight: bold; }
    input[type=range] { width: 100%; accent-color: #FFCD11; cursor: pointer; height: 6px; background: #333; border-radius: 3px; }

    .btn-row { display: flex; gap: 6px; margin-top: 4px; }
    .cat-btn {
        flex: 1; background: #262626; border: 1px solid #555; color: #fff;
        padding: 5px; border-radius: 4px; font-size: 11px; font-weight: bold;
        cursor: pointer; transition: 0.15s;
    }
    .cat-btn:hover { border-color: #FFCD11; }
    .cat-btn.active { background: #FFCD11; color: #000; border-color: #fff; }
    .cat-btn.danger { background: #991b1b; border-color: #ef4444; color: #fff; }

    /* PANEL CENTRAL: PEDALES DE TRASLACIÓN Y MONITOR CAT ADVISOR */
    .center-pedestal {
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        gap: 8px;
    }
    .advisor-monitor {
        background: #07111a;
        border: 3px solid #3a3a3a;
        border-radius: 8px;
        padding: 8px 10px;
        flex: 1;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: inset 0 0 15px rgba(0, 180, 255, 0.15);
    }
    .mon-top { display: flex; justify-content: space-between; font-size: 11px; font-weight: bold; color: #FFCD11; border-bottom: 1px solid #1e3a5f; padding-bottom: 3px; }
    .mon-grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 5px; margin: 5px 0; }
    .mon-card { background: #0d2133; padding: 4px 6px; border-left: 2px solid #FFCD11; }
    .mon-lbl { font-size: 9px; color: #93c5fd; }
    .mon-num { font-size: 13px; font-weight: bold; font-family: monospace; color: #fff; }
    .mon-msg { font-size: 10px; color: #38bdf8; background: rgba(14, 165, 233, 0.1); padding: 4px 6px; border-radius: 3px; line-height: 1.25; }

    .pedals-box {
        background: #1a1a1a; border: 1px solid #3a3a3a; border-radius: 6px;
        padding: 6px 10px;
    }
</style>
</head>
<body>

    <!-- ENCABEZADO OFICIAL -->
    <div class="cat-header">
        <div class="cat-logo">
            <span class="cat-badge">CAT</span>
            <span>395 EXCAVATOR // HYDRAULIC SYSTEM M0177089-01</span>
        </div>
        <div class="cat-status">
            <div class="status-pill">BOMBAS: <span>P1 & P2 TANDEM PISTON</span></div>
            <div class="status-pill">MOTOR C18: <span id="rpmVal">1,800 RPM</span></div>
            <div class="status-pill">ESTADO: <span id="lockBadge" style="color:#22c55e;">DESBLOQUEADO</span></div>
        </div>
    </div>

    <!-- ÁREA SUPERIOR: PLANO ISO M0177089-01 + EXCAVADORA 395 EN CANTERA -->
    <div class="top-workspace">
        <div class="panel panel-left">
            <div class="panel-tag">1. Plano Esquemático CAT 395 (M0177089-01 Vol. 1)</div>
            <canvas id="isoCanvas"></canvas>
            <div class="legend-bar">
                <span><i class="dot" style="background:#e60000;"></i>Alta Presión (P1/P2)</span>
                <span><i class="dot" style="background:#ff8c00;"></i>Presión Piloto</span>
                <span><i class="dot" style="background:#0066cc;"></i>Retorno a Tanque</span>
                <span><i class="dot" style="background:#16a34a;"></i>Succión</span>
            </div>
        </div>
        <div class="panel panel-right">
            <div class="panel-tag">2. Excavadora CAT 395 en Operación (Cinemática y Carga)</div>
            <canvas id="workCanvas"></canvas>
        </div>
    </div>

    <!-- ÁREA INFERIOR: CABINA COMPLETA DEL OPERADOR -->
    <div class="cab-interior">
        
        <!-- CONSOLA IZQUIERDA: BRAZO (STICK) Y DESCARGA -->
        <div class="armrest-console">
            <div class="joystick-pod">
                <div class="joy-base">
                    <div class="joy-stick" id="joyLeft"><div class="joy-cap"></div></div>
                </div>
                <div class="joy-label">JOYSTICK IZQ<br>(BRAZO / STICK)</div>
            </div>
            <div class="sliders-area">
                <div class="console-header"><span>Consola Izquierda</span><span>Cilindro (5)</span></div>
                <div class="ctrl-group">
                    <div class="ctrl-top"><span>Extender / Retraer Brazo (5)</span><span class="ctrl-val" id="stickTxt">0°</span></div>
                    <input type="range" id="stickSlider" min="-35" max="35" value="0">
                </div>
                <div class="ctrl-group">
                    <div class="ctrl-top"><span>Acelerador Motor C18 (Dial)</span><span class="ctrl-val" id="rpmTxt">1800 RPM</span></div>
                    <input type="range" id="rpmSlider" min="900" max="2100" step="100" value="1800">
                </div>
                <div class="btn-row">
                    <button class="cat-btn danger" id="lockBtn" onclick="toggleLock()">🔒 TRABA HIDRÁULICA</button>
                    <button class="cat-btn" onclick="resetMachine()">↺ CENTRAR</button>
                </div>
            </div>
        </div>

        <div class="center-pedestal">
            <div class="advisor-monitor">
                <div class="mon-top">
                    <span>CAT ADVISOR // TELEMETRÍA</span>
                    <span id="activeCircuitTag" style="color:#38bdf8;">NEUTRO</span>
                </div>
                <div class="mon-grid">
                    <div class="mon-card">
                        <div class="mon-lbl">BOMBA 1 (P1)</div>
                        <div class="mon-num" id="p1Press">35 bar</div>
                    </div>
                    <div class="mon-card">
                        <div class="mon-lbl">BOMBA 2 (P2)</div>
                        <div class="mon-num" id="p2Press">35 bar</div>
                    </div>
                    <div class="mon-card">
                        <div class="mon-lbl">PILOTO (25)</div>
                        <div class="mon-num" id="pilotPress">42 bar</div>
                    </div>
                </div>
                <div class="mon-msg" id="advisorMsg">
                    Válvulas de control principal en centro abierto. Mueve los joysticks para dirigir aceite desde P1/P2 hacia los cilindros.
                </div>
            </div>

            <div class="pedals-box">
                <div class="ctrl-top"><span>🦶 Pedales de Traslación (Motores Orugas 22/23)</span><span class="ctrl-val" id="driveTxt">0.0 m</span></div>
                <input type="range" id="driveSlider" min="-120" max="120" value="0">
            </div>
        </div>

        <div class="armrest-console">
            <div class="sliders-area">
                <div class="console-header"><span>Consola Derecha</span><span>Cilindros (3, 48, 4)</span></div>
                <div class="ctrl-group">
                    <div class="ctrl-top"><span>Subir / Bajar Pluma (3 y 48)</span><span class="ctrl-val" id="boomTxt">0°</span></div>
                    <input type="range" id="boomSlider" min="-30" max="32" value="0">
                </div>
                <div class="ctrl-group">
                    <div class="ctrl-top"><span>Cargar / Voltear Cucharón (4)</span><span class="ctrl-val" id="bucketTxt">0°</span></div>
                    <input type="range" id="bucketSlider" min="-45" max="45" value="0">
                </div>
                <div class="btn-row">
                    <button class="cat-btn active" id="digAutoBtn" onclick="excavateCycle()">⛏️ CICLO EXCAVACIÓN AUTO</button>
                </div>
            </div>
            <div class="joystick-pod">
                <div class="joy-base">
                    <div class="joy-stick" id="joyRight"><div class="joy-cap"></div></div>
                </div>
                <div class="joy-label">JOYSTICK DER<br>(PLUMA / CUCHARÓN)</div>
            </div>
        </div>
    </div>

<script>
    const isoCanvas = document.getElementById('isoCanvas');
    const isoCtx = isoCanvas.getContext('2d');
    const workCanvas = document.getElementById('workCanvas');
    const workCtx = workCanvas.getContext('2d');

    let tick = 0;
    let hydraulicLocked = false;
    let prevBoom = 0, prevStick = 0, prevBucket = 0, prevDrive = 0;
    let activeAction = 'NEUTRO';
    let actionTimer = 0;
    let bucketDirt = 0;
    let autoDigging = false;
    let autoStep = 0;

    function resizeCanvases() {
        isoCanvas.width = isoCanvas.parentElement.clientWidth;
        isoCanvas.height = isoCanvas.parentElement.clientHeight;
        workCanvas.width = workCanvas.parentElement.clientWidth;
        workCanvas.height = workCanvas.parentElement.clientHeight;
    }
    window.addEventListener('resize', resizeCanvases);
    resizeCanvases();

    function toggleLock() {
        hydraulicLocked = !hydraulicLocked;
        const btn = document.getElementById('lockBtn');
        const badge = document.getElementById('lockBadge');
        if (hydraulicLocked) {
            btn.classList.add('active');
            btn.innerText = "🔓 DESBLOQUEAR HIDRÁULICA";
            badge.innerText = "BLOQUEADO (PILOTO OFF)";
            badge.style.color = "#ef4444";
            autoDigging = false;
        } else {
            btn.classList.remove('active');
            btn.innerText = "🔒 TRABA HIDRÁULICA";
            badge.innerText = "DESBLOQUEADO";
            badge.style.color = "#22c55e";
        }
    }

    function resetMachine() {
        autoDigging = false;
        document.getElementById('boomSlider').value = 0;
        document.getElementById('stickSlider').value = 0;
        document.getElementById('bucketSlider').value = 0;
        document.getElementById('driveSlider').value = 0;
        bucketDirt = 0;
    }

    function excavateCycle() {
        if (hydraulicLocked) return;
        autoDigging = !autoDigging;
        autoStep = 0;
    }

    function drawPipe(ctx, pts, color, flowing, reverse = false, width = 3.5) {
        ctx.save();
        ctx.strokeStyle = color;
        ctx.lineWidth = width;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        ctx.beginPath();
        ctx.moveTo(pts[0][0], pts[0][1]);
        for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
        ctx.stroke();

        if (flowing) {
            ctx.strokeStyle = '#ffffff';
            ctx.lineWidth = 1.8;
            ctx.setLineDash([4, 8]);
            ctx.lineDashOffset = reverse ? tick * 1.4 : -tick * 1.4;
            ctx.stroke();
        }
        ctx.restore();
    }

    function drawISOCylinder(ctx, x, y, w, h, extRatio, colorHead, colorRod, label) {
        ctx.save();
        ctx.fillStyle = '#ffffff';
        ctx.strokeStyle = '#0f172a';
        ctx.lineWidth = 1.8;
        ctx.fillRect(x, y, w, h);
        ctx.strokeRect(x, y, w, h);

        const pistonY = y + h * (0.25 + extRatio * 0.5);
        ctx.fillStyle = colorHead;
        ctx.fillRect(x + 1, y + 1, w - 2, pistonY - y - 1);
        ctx.fillStyle = colorRod;
        ctx.fillRect(x + 1, pistonY + 6, w - 2, (y + h) - (pistonY + 6) - 1);

        ctx.fillStyle = '#334155';
        ctx.fillRect(x + 1, pistonY, w - 2, 6);

        const rodLen = 18 + extRatio * 22;
        ctx.fillStyle = '#94a3b8';
        ctx.fillRect(x + w * 0.38, y + h, w * 0.24, rodLen);
        ctx.strokeRect(x + w * 0.38, y + h, w * 0.24, rodLen);

        ctx.fillStyle = '#0f172a';
        ctx.font = 'bold 10px Arial';
        ctx.textAlign = 'center';
        ctx.fillText(label, x + w / 2, y - 6);
        ctx.restore();
    }

    function drawCAT395Schematic(boomRatio, stickRatio, bucketRatio) {
        const w = isoCanvas.width, h = isoCanvas.height;
        isoCtx.clearRect(0, 0, w, h);

        isoCtx.strokeStyle = '#e2e8f0';
        isoCtx.lineWidth = 1;
        for (let x = 0; x < w; x += 24) { isoCtx.beginPath(); isoCtx.moveTo(x, 0); isoCtx.lineTo(x, h); isoCtx.stroke(); }
        for (let y = 0; y < h; y += 24) { isoCtx.beginPath(); isoCtx.moveTo(0, y); isoCtx.lineTo(w, y); isoCtx.stroke(); }

        const cx = w * 0.5, cy = h * 0.5;
        const cHigh = '#e60000';
        const cPilot = '#ff8c00';
        const cTank = '#0066cc';
        const cSuct = '#16a34a';
        const pilotActive = !hydraulicLocked;

        isoCtx.fillStyle = '#dbeafe'; isoCtx.strokeStyle = '#1e3a8a'; isoCtx.lineWidth = 1.8;
        isoCtx.fillRect(cx - 210, cy + 95, 55, 32); isoCtx.strokeRect(cx - 210, cy + 95, 55, 32);
        isoCtx.fillStyle = '#1e3a8a'; isoCtx.font = 'bold 9px Arial';
        isoCtx.fillText('TANQUE', cx - 202, cy + 114);

        drawPipe(isoCtx, [[cx - 182, cy + 95], [cx - 182, cy + 55], [cx - 120, cy + 55]], cSuct, true);
        
        isoCtx.fillStyle = '#fff'; isoCtx.strokeStyle = '#0f172a';
        isoCtx.beginPath(); isoCtx.arc(cx - 120, cy + 40, 16, 0, Math.PI * 2); isoCtx.fill(); isoCtx.stroke();
        isoCtx.fillStyle = '#0f172a'; isoCtx.fillText('P1 (24)', cx - 155, cy + 32);

        isoCtx.beginPath(); isoCtx.arc(cx - 120, cy + 75, 16, 0, Math.PI * 2); isoCtx.fill(); isoCtx.stroke();
        isoCtx.fillText('P2 (23)', cx - 155, cy + 85);

        isoCtx.beginPath(); isoCtx.arc(cx - 120, cy + 112, 12, 0, Math.PI * 2); isoCtx.fill(); isoCtx.stroke();
        isoCtx.fillText('Piloto (25)', cx - 165, cy + 116);

        drawPipe(isoCtx, [[cx - 108, cy + 112], [cx + 150, cy + 112], [cx + 150, cy + 68]], pilotActive ? cPilot : cTank, pilotActive, false, 2.5);

        isoCtx.fillStyle = '#f1f5f9'; isoCtx.strokeStyle = '#334155'; isoCtx.lineWidth = 2;
        isoCtx.fillRect(cx - 65, cy + 12, 240, 56);
        isoCtx.strokeRect(cx - 65, cy + 12, 240, 56);
        isoCtx.fillStyle = '#0f172a'; isoCtx.font = 'bold 10px Arial';
        isoCtx.fillText('MAIN CONTROL VALVE (CARRETES DE CONTROL M0177089)', cx - 55, cy + 25);

        const p1Color = ['BOOM_UP', 'BUCKET_CURL', 'TRAVEL'].includes(activeAction) ? cHigh : cTank;
        const p2Color = ['STICK_OUT', 'STICK_IN', 'BOOM_UP', 'BUCKET_DUMP'].includes(activeAction) ? cHigh : cTank;
        drawPipe(isoCtx, [[cx - 104, cy + 40], [cx - 65, cy + 40]], p1Color, p1Color === cHigh);
        drawPipe(isoCtx, [[cx - 104, cy + 75], [cx - 80, cy + 75], [cx - 80, cy + 54], [cx - 65, cy + 54]], p2Color, p2Color === cHigh);

        const spools = [
            { name: 'PLUMA', x: cx - 35, active: activeAction.includes('BOOM') },
            { name: 'BRAZO', x: cx + 45, active: activeAction.includes('STICK') },
            { name: 'CUCHARÓN', x: cx + 125, active: activeAction.includes('BUCKET') }
        ];
        spools.forEach(sp => {
            isoCtx.fillStyle = sp.active ? '#FFCD11' : '#cbd5e1';
            isoCtx.fillRect(sp.x - 22, cy + 32, 44, 28);
            isoCtx.strokeRect(sp.x - 22, cy + 32, 44, 28);
            isoCtx.fillStyle = '#000'; isoCtx.font = 'bold 8px Arial';
            isoCtx.fillText(sp.name, sp.x - 18, cy + 49);
        });

        const boomHeadC = activeAction === 'BOOM_UP' ? cHigh : cTank;
        const boomRodC = activeAction === 'BOOM_DOWN' ? cHigh : cTank;
        drawPipe(isoCtx, [[cx - 42, cy + 12], [cx - 42, cy - 115], [cx - 75, cy - 115]], boomHeadC, activeAction.includes('BOOM'));
        drawPipe(isoCtx, [[cx - 28, cy + 12], [cx - 28, cy - 55], [cx - 75, cy - 55]], boomRodC, activeAction.includes('BOOM'), true);
        drawISOCylinder(isoCtx, cx - 115, cy - 115, 22, 60, boomRatio, boomHeadC, boomRodC, 'Pluma (3)');
        drawISOCylinder(isoCtx, cx - 88, cy - 115, 22, 60, boomRatio, boomHeadC, boomRodC, 'Pluma (48)');

        const stickHeadC = activeAction === 'STICK_IN' ? cHigh : cTank;
        const stickRodC = activeAction === 'STICK_OUT' ? cHigh : cTank;
        drawPipe(isoCtx, [[cx + 38, cy + 12], [cx + 38, cy - 115], [cx + 22, cy - 115]], stickHeadC, activeAction.includes('STICK'));
        drawPipe(isoCtx, [[cx + 52, cy + 12], [cx + 52, cy - 55], [cx + 22, cy - 55]], stickRodC, activeAction.includes('STICK'), true);
        drawISOCylinder(isoCtx, cx + 10, cy - 115, 26, 60, stickRatio, stickHeadC, stickRodC, 'Brazo (5)');

        const bktHeadC = activeAction === 'BUCKET_CURL' ? cHigh : cTank;
        const bktRodC = activeAction === 'BUCKET_DUMP' ? cHigh : cTank;
        drawPipe(isoCtx, [[cx + 118, cy + 12], [cx + 118, cy - 115], [cx + 102, cy - 115]], bktHeadC, activeAction.includes('BUCKET'));
        drawPipe(isoCtx, [[cx + 132, cy + 12], [cx + 132, cy - 55], [cx + 102, cy - 55]], bktRodC, activeAction.includes('BUCKET'), true);
        drawISOCylinder(isoCtx, cx + 90, cy - 115, 26, 60, bucketRatio, bktHeadC, bktRodC, 'Cucharón (4)');

        const travelC = activeAction === 'TRAVEL' ? cHigh : cTank;
        drawPipe(isoCtx, [[cx + 175, cy + 40], [cx + 215, cy + 40]], travelC, activeAction === 'TRAVEL');
        isoCtx.fillStyle = activeAction === 'TRAVEL' ? '#FFCD11' : '#fff';
        isoCtx.beginPath(); isoCtx.arc(cx + 230, cy + 40, 15, 0, Math.PI * 2); isoCtx.fill(); isoCtx.stroke();
        isoCtx.fillStyle = '#0f172a'; isoCtx.fillText('Orugas', cx + 213, cy + 66);
    }

    function drawCAT395Scene(boomDeg, stickDeg, bucketDeg, driveX) {
        const w = workCanvas.width, h = workCanvas.height;
        workCtx.clearRect(0, 0, w, h);

        const sky = workCtx.createLinearGradient(0, 0, 0, h * 0.72);
        sky.addColorStop(0, '#1e293b');
        sky.addColorStop(0.5, '#475569');
        sky.addColorStop(1, '#94a3b8');
        workCtx.fillStyle = sky;
        workCtx.fillRect(0, 0, w, h);

        workCtx.fillStyle = '#334155';
        workCtx.beginPath();
        workCtx.moveTo(0, h * 0.65);
        workCtx.lineTo(w * 0.25, h * 0.38);
        workCtx.lineTo(w * 0.52, h * 0.58);
        workCtx.lineTo(w * 0.82, h * 0.34);
        workCtx.lineTo(w, h * 0.55);
        workCtx.lineTo(w, h * 0.75);
        workCtx.lineTo(0, h * 0.75);
        workCtx.fill();

        const groundY = h * 0.74;
        workCtx.fillStyle = '#5c4734';
        workCtx.fillRect(0, groundY, w, h - groundY);

        workCtx.fillStyle = '#785a3c';
        workCtx.beginPath();
        workCtx.moveTo(w * 0.58, groundY);
        workCtx.quadraticCurveTo(w * 0.75, groundY - 55, w, groundY - 45);
        workCtx.lineTo(w, groundY);
        workCtx.fill();

        if (bucketDirt > 0.1) {
            workCtx.fillStyle = '#6b4e31';
            workCtx.beginPath();
            workCtx.arc(w * 0.52, groundY, 20 * bucketDirt, Math.PI, 0);
            workCtx.fill();
        }

        const exX = w * 0.28 + driveX * 0.6;
        const exY = groundY;

        workCtx.fillStyle = '#18181b';
        workCtx.beginPath();
        workCtx.roundRect(exX - 85, exY - 24, 170, 26, 12);
        workCtx.fill();
        workCtx.strokeStyle = '#3f3f46'; workCtx.lineWidth = 2; workCtx.stroke();

        workCtx.fillStyle = '#FFCD11';
        workCtx.beginPath(); workCtx.arc(exX - 70, exY - 11, 9, 0, Math.PI * 2); workCtx.fill();
        workCtx.beginPath(); workCtx.arc(exX + 70, exY - 11, 9, 0, Math.PI * 2); workCtx.fill();
        for (let r = -45; r <= 45; r += 18) {
            workCtx.beginPath(); workCtx.arc(exX + r, exY - 6, 4.5, 0, Math.PI * 2); workCtx.fill();
        }

        workCtx.fillStyle = '#52525b';
        const trackShift = (driveX * 2) % 14;
        for (let tx = -75 + trackShift; tx <= 75; tx += 14) {
            workCtx.fillRect(exX + tx, exY - 26, 6, 3);
            workCtx.fillRect(exX + tx, exY, 6, 3);
        }

        workCtx.fillStyle = '#FFCD11';
        workCtx.beginPath();
        workCtx.roundRect(exX - 82, exY - 72, 145, 44, [14, 4, 4, 4]);
        workCtx.fill();
        workCtx.strokeStyle = '#18181b'; workCtx.lineWidth = 2; workCtx.stroke();

        workCtx.fillStyle = '#18181b';
        workCtx.beginPath();
        workCtx.moveTo(exX - 80, exY - 56);
        workCtx.lineTo(exX - 10, exY - 56);
        workCtx.lineTo(exX - 25, exY - 34);
        workCtx.lineTo(exX - 80, exY - 34);
        workCtx.closePath(); workCtx.fill();

        workCtx.fillStyle = '#FFCD11'; workCtx.font = 'bold 12px Arial';
        workCtx.fillText('CAT', exX - 74, exY - 41);
        workCtx.fillStyle = '#ffffff'; workCtx.font = 'bold 11px Arial';
        workCtx.fillText('395', exX - 46, exY - 41);

        workCtx.strokeStyle = '#18181b'; workCtx.lineWidth = 2;
        workCtx.beginPath();
        workCtx.moveTo(exX - 72, exY - 72); workCtx.lineTo(exX - 72, exY - 86);
        workCtx.lineTo(exX - 15, exY - 86); workCtx.lineTo(exX - 15, exY - 72);
        workCtx.stroke();

        workCtx.fillStyle = '#1f2937';
        workCtx.beginPath();
        workCtx.roundRect(exX + 8, exY - 104, 52, 46, [6, 10, 0, 0]);
        workCtx.fill(); workCtx.stroke();

        workCtx.fillStyle = '#38bdf8';
        workCtx.fillRect(exX + 32, exY - 99, 24, 34);

        workCtx.fillStyle = '#0f172a';
        workCtx.beginPath(); workCtx.arc(exX + 40, exY - 85, 5, 0, Math.PI * 2); workCtx.fill();
        workCtx.fillRect(exX + 35, exY - 79, 10, 14);

        workCtx.save();
        workCtx.translate(exX + 36, exY - 58);

        const boomRad = (-42 - boomDeg) * Math.PI / 180;
        workCtx.rotate(boomRad);
        workCtx.fillStyle = '#FFCD11';
        workCtx.strokeStyle = '#18181b'; workCtx.lineWidth = 2;
        workCtx.beginPath();
        workCtx.moveTo(0, -13);
        workCtx.lineTo(95, -18);
        workCtx.lineTo(175, -8);
        workCtx.lineTo(175, 8);
        workCtx.lineTo(95, 6);
        workCtx.lineTo(0, 14);
        workCtx.closePath(); workCtx.fill(); workCtx.stroke();

        workCtx.fillStyle = '#18181b'; workCtx.fillRect(28, 12, 68, 10);
        workCtx.fillStyle = '#e2e8f0'; workCtx.fillRect(96, 14, 38 + boomDeg * 0.4, 6);

        workCtx.translate(175, 0);
        const stickRad = (82 + stickDeg) * Math.PI / 180;
        workCtx.rotate(stickRad);

        workCtx.fillStyle = '#18181b'; workCtx.fillRect(-85, -24, 62, 9);
        workCtx.fillStyle = '#e2e8f0'; workCtx.fillRect(-23, -22, 26 + stickDeg * 0.3, 5);

        workCtx.fillStyle = '#FFCD11';
        workCtx.beginPath();
        workCtx.moveTo(-18, -10);
        workCtx.lineTo(125, -6);
        workCtx.lineTo(125, 6);
        workCtx.lineTo(-18, 10);
        workCtx.closePath(); workCtx.fill(); workCtx.stroke();

        workCtx.fillStyle = '#18181b'; workCtx.fillRect(15, -18, 58, 8);
        workCtx.fillStyle = '#e2e8f0'; workCtx.fillRect(73, -16, 28 + bucketDeg * 0.25, 4);

        workCtx.translate(125, 0);
        const bucketRad = (35 + bucketDeg) * Math.PI / 180;
        workCtx.rotate(bucketRad);

        if (bucketDirt > 0) {
            workCtx.fillStyle = '#785a3c';
            workCtx.beginPath();
            workCtx.arc(16, 18, 18 * bucketDirt, 0, Math.PI * 2);
            workCtx.fill();
        }

        workCtx.fillStyle = '#27272a';
        workCtx.strokeStyle = '#FFCD11'; workCtx.lineWidth = 2;
        workCtx.beginPath();
        workCtx.moveTo(0, 0);
        workCtx.lineTo(28, 4);
        workCtx.quadraticCurveTo(42, 28, 16, 36);
        workCtx.lineTo(-6, 24);
        workCtx.closePath(); workCtx.fill(); workCtx.stroke();

        workCtx.fillStyle = '#FFCD11';
        workCtx.beginPath();
        workCtx.moveTo(-6, 24); workCtx.lineTo(-16, 30); workCtx.lineTo(-4, 31);
        workCtx.closePath(); workCtx.fill();

        workCtx.restore();
    }

    function animate() {
        tick++;

        if (autoDigging && !hydraulicLocked) {
            autoStep++;
            if (autoStep < 50) {
                document.getElementById('boomSlider').value = -18;
                document.getElementById('stickSlider').value = -20;
                document.getElementById('bucketSlider').value = -25;
            } else if (autoStep < 100) {
                document.getElementById('stickSlider').value = 18;
                document.getElementById('bucketSlider').value = 32;
                bucketDirt = Math.min(1, bucketDirt + 0.025);
            } else if (autoStep < 150) {
                document.getElementById('boomSlider').value = 22;
            } else if (autoStep < 200) {
                document.getElementById('bucketSlider').value = -38;
                bucketDirt = Math.max(0, bucketDirt - 0.03);
            } else {
                autoStep = 0;
            }
        }

        const boomDeg = parseFloat(document.getElementById('boomSlider').value);
        const stickDeg = parseFloat(document.getElementById('stickSlider').value);
        const bucketDeg = parseFloat(document.getElementById('bucketSlider').value);
        const driveX = parseFloat(document.getElementById('driveSlider').value);
        const rpm = parseFloat(document.getElementById('rpmSlider').value);

        document.getElementById('boomTxt').innerText = boomDeg + '°';
        document.getElementById('stickTxt').innerText = stickDeg + '°';
        document.getElementById('bucketTxt').innerText = bucketDeg + '°';
        document.getElementById('driveTxt').innerText = (driveX / 20).toFixed(1) + ' m';
        document.getElementById('rpmTxt').innerText = rpm + ' RPM';
        document.getElementById('rpmVal').innerText = rpm + ' RPM';

        document.getElementById('joyLeft').style.transform = `translate(${stickDeg * 0.4}px, ${-stickDeg * 0.4}px)`;
        document.getElementById('joyRight').style.transform = `translate(${bucketDeg * 0.35}px, ${-boomDeg * 0.45}px)`;

        if (hydraulicLocked) {
            activeAction = 'BLOQUEADO';
            actionTimer = 10;
        } else if (Math.abs(boomDeg - prevBoom) > 0.1) {
            activeAction = boomDeg > prevBoom ? 'BOOM_UP' : 'BOOM_DOWN';
            actionTimer = 18;
        } else if (Math.abs(stickDeg - prevStick) > 0.1) {
            activeAction = stickDeg > prevStick ? 'STICK_IN' : 'STICK_OUT';
            actionTimer = 18;
        } else if (Math.abs(bucketDeg - prevBucket) > 0.1) {
            activeAction = bucketDeg > prevBucket ? 'BUCKET_CURL' : 'BUCKET_DUMP';
            actionTimer = 18;
        } else if (Math.abs(driveX - prevDrive) > 0.1) {
            activeAction = 'TRAVEL';
            actionTimer = 18;
        } else if (actionTimer > 0) {
            actionTimer--;
        } else {
            activeAction = 'NEUTRO';
        }

        prevBoom = boomDeg; prevStick = stickDeg; prevBucket = bucketDeg; prevDrive = driveX;

        const baseStandby = Math.round(30 + (rpm - 900) * 0.01);
        if (hydraulicLocked) {
            document.getElementById('activeCircuitTag').innerText = 'TRABA ACTIVA';
            document.getElementById('activeCircuitTag').style.color = '#ef4444';
            document.getElementById('p1Press').innerText = baseStandby + ' bar';
            document.getElementById('p2Press').innerText = baseStandby + ' bar';
            document.getElementById('pilotPress').innerText = '0 bar';
            document.getElementById('advisorMsg').innerText = '⚠️ Válvula de traba hidráulica cerrada. Sin presión piloto en carretes.';
        } else if (activeAction === 'NEUTRO') {
            document.getElementById('activeCircuitTag').innerText = 'CENTRO ABIERTO';
            document.getElementById('activeCircuitTag').style.color = '#38bdf8';
            document.getElementById('p1Press').innerText = baseStandby + ' bar';
            document.getElementById('p2Press').innerText = baseStandby + ' bar';
            document.getElementById('pilotPress').innerText = '42 bar';
            document.getElementById('advisorMsg').innerText = 'Bombas P1 y P2 en caudal mínimo. Aceite retorna al tanque por galería central.';
        } else {
            const workP = Math.round(180 + (rpm / 2100) * 165);
            document.getElementById('activeCircuitTag').innerText = activeAction;
            document.getElementById('activeCircuitTag').style.color = '#FFCD11';
            document.getElementById('p1Press').innerText = workP + ' bar';
            document.getElementById('p2Press').innerText = (workP - 12) + ' bar';
            document.getElementById('pilotPress').innerText = '42 bar';
            document.getElementById('advisorMsg').innerText = `⚡ Flujo de alta presión activo hacia ${activeAction}. Carrete desplazado por señal piloto.`;
        }

        const boomRatio = (boomDeg + 30) / 62;
        const stickRatio = (stickDeg + 35) / 70;
        const bucketRatio = (bucketDeg + 45) / 90;

        drawCAT395Schematic(boomRatio, stickRatio, bucketRatio);
        drawCAT395Scene(boomDeg, stickDeg, bucketDeg, driveX);

        requestAnimationFrame(animate);
    }

    animate();
</script>
</body>
</html>
"""

components.html(html_cat395, height=840, scrolling=False)
