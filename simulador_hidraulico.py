import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="CAT 390F - Simulador Hidráulico y Cabina",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Ocultar márgenes superiores de Streamlit para que parezca un software nativo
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

# Código completo de la interfaz interactiva (Canvas ISO + Escena 3D Isométrica + Cabina CAT)
html_simulador = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Roboto, Arial, sans-serif; user-select: none; }
    body { background-color: #121212; color: #ffffff; height: 100vh; display: flex; flex-direction: column; overflow: hidden; }
    
    /* BARRA SUPERIOR ESTILO CATERPILLAR */
    .cat-header {
        background: linear-gradient(90deg, #1a1a1a 0%, #262626 100%);
        border-bottom: 4px solid #FFCD11;
        height: 48px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 20px;
    }
    .cat-logo { display: flex; align-items: center; gap: 12px; font-weight: 900; font-size: 18px; letter-spacing: 1px; }
    .cat-badge { background: #FFCD11; color: #000; padding: 2px 8px; border-radius: 3px; font-weight: 900; }
    .cat-status { display: flex; gap: 20px; font-size: 13px; color: #ccc; }
    .status-pill { background: #000; border: 1px solid #444; padding: 4px 10px; border-radius: 4px; }
    .status-pill span { color: #FFCD11; font-weight: bold; }

    /* ÁREA SUPERIOR DIVIDIDA EN DOS (PLANO ISO vs EXCAVADORA EN OBRA) */
    .top-workspace {
        display: grid;
        grid-template-columns: 1fr 1fr;
        height: 58vh;
        border-bottom: 4px solid #333;
    }
    .panel { position: relative; display: flex; flex-direction: column; overflow: hidden; }
    .panel-left { background-color: #f4f6f8; border-right: 3px solid #222; color: #111; }
    .panel-right { background-color: #2c251d; }
    
    .panel-tag {
        position: absolute; top: 10px; left: 10px; z-index: 10;
        background: rgba(18, 18, 18, 0.9); color: #FFCD11;
        border-left: 4px solid #FFCD11; padding: 5px 12px;
        font-size: 12px; font-weight: bold; text-transform: uppercase; letter-spacing: 0.5px;
    }
    canvas { width: 100%; height: 100%; display: block; }

    /* ÁREA INFERIOR: CABINA DEL OPERADOR CAT */
    .cab-deck {
        height: calc(42vh - 48px);
        background: linear-gradient(180deg, #232323 0%, #141414 100%);
        display: grid;
        grid-template-columns: 1.1fr 1.2fr 1.1fr;
        gap: 12px;
        padding: 12px 18px;
    }
    .console-box {
        background: #1c1c1c;
        border: 1px solid #3a3a3a;
        border-top: 3px solid #FFCD11;
        border-radius: 6px;
        padding: 10px 14px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    .console-title { font-size: 11px; color: #FFCD11; font-weight: bold; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 6px; display: flex; justify-content: space-between; }

    /* CONTROLES INTERACTIVOS */
    .control-row { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin: 4px 0; }
    .control-label { font-size: 12px; color: #ddd; width: 135px; }
    input[type=range] { flex: 1; accent-color: #FFCD11; cursor: pointer; height: 6px; }
    .val-readout { font-family: monospace; font-size: 12px; color: #FFCD11; width: 55px; text-align: right; }

    /* BOTÓN PEDAL MARTILLO */
    .pedal-btn {
        background: #2b2b2b; border: 2px solid #555; color: #fff;
        padding: 12px; border-radius: 6px; font-weight: bold; font-size: 14px;
        cursor: pointer; text-align: center; transition: 0.15s;
        display: flex; align-items: center; justify-content: center; gap: 10px;
    }
    .pedal-btn:hover { border-color: #FFCD11; }
    .pedal-btn.active {
        background: #FFCD11; color: #000; border-color: #fff;
        box-shadow: 0 0 18px rgba(255, 205, 17, 0.6);
    }

    /* MONITOR DIGITAL CAT ADVISOR */
    .advisor-screen {
        background: #0a141d; border: 2px solid #444; border-radius: 6px;
        padding: 10px; font-family: 'Courier New', monospace; color: #00ffcc;
        display: flex; flex-direction: column; justify-content: space-between; height: 100%;
    }
    .advisor-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 5px; }
    .gauge { background: #102230; padding: 6px 8px; border-left: 3px solid #FFCD11; }
    .gauge-title { font-size: 10px; color: #8ab4f8; }
    .gauge-val { font-size: 16px; font-weight: bold; color: #fff; }
    .logic-msg { font-size: 11px; color: #FFCD11; background: rgba(255,205,17,0.1); padding: 5px; border-radius: 3px; margin-top: 6px; }
</style>
</head>
<body>

    <!-- HEADER CATERPILLAR -->
    <div class="cat-header">
        <div class="cat-logo">
            <span class="cat-badge">CAT</span>
            <span>390F HYDRAULIC SIMULATOR // UENR0471-17</span>
        </div>
        <div class="cat-status">
            <div class="status-pill">SISTEMA: <span>MARTILLO DE GOLPE FIJO</span></div>
            <div class="status-pill">MOTOR C18: <span id="rpm-display">1,850 RPM</span></div>
        </div>
    </div>

    <!-- ZONA SUPERIOR: PLANO ISO (IZQ) + IMPLEMENTO EN OBRA (DER) -->
    <div class="top-workspace">
        <div class="panel panel-left">
            <div class="panel-tag">1. Circuito Hidráulico ISO (Flujo en Tiempo Real)</div>
            <canvas id="isoCanvas"></canvas>
        </div>
        <div class="panel panel-right">
            <div class="panel-tag">2. Vista de Operación y Cinemática del Implemento</div>
            <canvas id="workCanvas"></canvas>
        </div>
    </div>

    <!-- ZONA INFERIOR: CABINA DEL OPERADOR CAT -->
    <div class="cab-deck">
        <!-- JOYSTICK IZQUIERDO: BRAZO Y GIRO -->
        <div class="console-box">
            <div class="console-title"><span>🕹️ Joystick Izquierdo (Implemento)</span><span>ISO PATTERN</span></div>
            <div class="control-row">
                <span class="control-label">Pluma (Boom Subir/Bajar)</span>
                <input type="range" id="boomSlider" min="-35" max="35" value="5">
                <span class="val-readout" id="boomVal">5°</span>
            </div>
            <div class="control-row">
                <span class="control-label">Brazo (Stick Extender)</span>
                <input type="range" id="stickSlider" min="-40" max="40" value="10">
                <span class="val-readout" id="stickVal">10°</span>
            </div>
            <div class="control-row">
                <span class="control-label">Ángulo Martillo (Bucket)</span>
                <input type="range" id="tiltSlider" min="-35" max="35" value="0">
                <span class="val-readout" id="tiltVal">0°</span>
            </div>
            <div style="font-size: 11px; color: #888; text-align: center;">Mueve los controles para posicionar el martillo sobre la roca</div>
        </div>

        <!-- MONITOR CAT ADVISOR CENTRAL -->
        <div class="console-box" style="background: #111;">
            <div class="advisor-screen">
                <div style="display:flex; justify-content:space-between; border-bottom:1px solid #234; padding-bottom:3px;">
                    <span style="color:#FFCD11; font-weight:bold;">CAT ADVISOR MONITOR</span>
                    <span id="cycle-badge" style="color:#0f0;">LISTO</span>
                </div>
                <div class="advisor-grid">
                    <div class="gauge">
                        <div class="gauge-title">PRESIÓN LÍNEA AUXILIAR</div>
                        <div class="gauge-val" id="pressVal">0 bar</div>
                    </div>
                    <div class="gauge">
                        <div class="gauge-title">ACUMULADOR N₂ (1)</div>
                        <div class="gauge-val" id="n2Val">60 bar</div>
                    </div>
                    <div class="gauge">
                        <div class="gauge-title">VÁLVULA CONTROL (4)</div>
                        <div class="gauge-val" id="v4Val" style="font-size:13px;">CERRADA</div>
                    </div>
                    <div class="gauge">
                        <div class="gauge-title">CARRETE PRINCIPAL (3)</div>
                        <div class="gauge-val" id="v3Val" style="font-size:13px;">REPOSO</div>
                    </div>
                </div>
                <div class="logic-msg" id="logicText">
                    Sistema en espera. Posiciona el martillo sobre las rocas y pisa el Pedal Auxiliar.
                </div>
            </div>
        </div>

        <!-- JOYSTICK DERECHO Y PEDAL DE FLUJO AUXILIAR -->
        <div class="console-box">
            <div class="console-title"><span>🦶 Pedal Auxiliar y Regulación</span><span>CIRCUITO MARTILLO</span></div>
            <button class="pedal-btn" id="hammerBtn" onclick="toggleHammer()">
                <span>🔨</span> <span id="btnText">ACTIVAR PEDAL DE MARTILLO (OFF)</span>
            </button>
            <div class="control-row">
                <span class="control-label">Presión Bomba Auxiliar</span>
                <input type="range" id="pumpSlider" min="150" max="320" value="260">
                <span class="val-readout" id="pumpVal">260 bar</span>
            </div>
            <div class="control-row">
                <span class="control-label">Tarado Válvula (4)</span>
                <input type="range" id="v4Slider" min="160" max="300" value="220">
                <span class="val-readout" id="v4SetVal">220 bar</span>
            </div>
        </div>
    </div>
<script>
    const isoCanvas = document.getElementById('isoCanvas');
    const isoCtx = isoCanvas.getContext('2d');
    const workCanvas = document.getElementById('workCanvas');
    const workCtx = workCanvas.getContext('2d');

    let hammerActive = false;
    let tick = 0;
    let pistonOffset = 0; // 0 = abajo, 1 = arriba
    let cycleStage = 0;   // 0: Inicio, 1: Elevación, 2: Disparo, 3: Retorno

    function resizeCanvases() {
        isoCanvas.width = isoCanvas.parentElement.clientWidth;
        isoCanvas.height = isoCanvas.parentElement.clientHeight;
        workCanvas.width = workCanvas.parentElement.clientWidth;
        workCanvas.height = workCanvas.parentElement.clientHeight;
    }
    window.addEventListener('resize', resizeCanvases);
    resizeCanvases();

    function toggleHammer() {
        hammerActive = !hammerActive;
        const btn = document.getElementById('hammerBtn');
        const txt = document.getElementById('btnText');
        if (hammerActive) {
            btn.classList.add('active');
            txt.innerText = "MARTILLO ACTIVADO (PRESIONANDO PEDAL)";
        } else {
            btn.classList.remove('active');
            txt.innerText = "ACTIVAR PEDAL DE MARTILLO (OFF)";
            pistonOffset = 0;
            cycleStage = 0;
        }
    }

    function drawFlowPipe(ctx, points, color, flowing, reverse = false) {
        ctx.save();
        ctx.strokeStyle = color;
        ctx.lineWidth = 4;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        ctx.beginPath();
        ctx.moveTo(points[0][0], points[0][1]);
        for (let i = 1; i < points.length; i++) ctx.lineTo(points[i][0], points[i][1]);
        ctx.stroke();

        if (flowing) {
            ctx.strokeStyle = '#ffffff';
            ctx.lineWidth = 2;
            ctx.setLineDash([5, 10]);
            ctx.lineDashOffset = reverse ? tick * 1.5 : -tick * 1.5;
            ctx.stroke();
        }
        ctx.restore();
    }

    function drawISO(pumpP, v4Set, movingBoom) {
        const w = isoCanvas.width, h = isoCanvas.height;
        isoCtx.clearRect(0, 0, w, h);

        isoCtx.strokeStyle = '#e2e8f0';
        isoCtx.lineWidth = 1;
        for (let x = 0; x < w; x += 25) { isoCtx.beginPath(); isoCtx.moveTo(x, 0); isoCtx.lineTo(x, h); isoCtx.stroke(); }
        for (let y = 0; y < h; y += 25) { isoCtx.beginPath(); isoCtx.moveTo(0, y); isoCtx.lineTo(w, y); isoCtx.stroke(); }

        const cx = w * 0.5, cy = h * 0.52;
        const sufficientP = pumpP >= v4Set;
        const isFlowing = hammerActive && sufficientP;

        const cSuministro = (hammerActive || movingBoom) ? '#e60000' : '#0077cc';
        const cZona7 = !hammerActive ? '#00bfff' : (!sufficientP ? '#00bfff' : (cycleStage === 2 ? '#e60000' : '#00cc44'));
        const cPiloto = (isFlowing && cycleStage === 2) ? '#ff8800' : '#00cc44';

        isoCtx.strokeStyle = '#111'; isoCtx.lineWidth = 2; isoCtx.fillStyle = '#fff';
        isoCtx.beginPath(); isoCtx.arc(cx - 160, cy + 110, 22, 0, Math.PI * 2); isoCtx.fill(); isoCtx.stroke();
        isoCtx.fillStyle = '#111'; isoCtx.font = 'bold 11px Arial';
        isoCtx.fillText('BOMBA', cx - 180, cy + 146);
        isoCtx.beginPath(); isoCtx.moveTo(cx - 160, cy + 88); isoCtx.lineTo(cx - 165, cy + 98); isoCtx.lineTo(cx - 155, cy + 98); isoCtx.fill();

        drawFlowPipe(isoCtx, [[cx - 160, cy + 88], [cx - 160, cy - 110], [cx - 40, cy - 110]], cSuministro, hammerActive || movingBoom);

        isoCtx.fillStyle = '#FFCD11'; isoCtx.beginPath(); isoCtx.arc(cx - 95, cy - 110, 10, 0, Math.PI * 2); isoCtx.fill(); isoCtx.stroke();
        isoCtx.fillStyle = '#111'; isoCtx.fillText('(2) Check', cx - 120, cy - 125);

        isoCtx.fillStyle = '#fff'; isoCtx.fillRect(cx - 20, cy - 165, 36, 45); isoCtx.strokeRect(cx - 20, cy - 165, 36, 45);
        isoCtx.fillStyle = '#b388ff'; isoCtx.fillRect(cx - 19, cy - 164, 34, 22);
        isoCtx.fillStyle = cSuministro; isoCtx.fillRect(cx - 19, cy - 142, 34, 21);
        drawFlowPipe(isoCtx, [[cx - 2, cy - 110], [cx - 2, cy - 120]], cSuministro, isFlowing);
        isoCtx.fillStyle = '#111'; isoCtx.fillText('(1) Acumulador N₂', cx + 22, cy - 140);

        drawFlowPipe(isoCtx, [[cx - 2, cy - 110], [cx + 135, cy - 110], [cx + 135, cy - 65]], cSuministro, hammerActive);

        const v4Open = isFlowing && (cycleStage === 1 || cycleStage === 2);
        isoCtx.fillStyle = v4Open ? '#FFCD11' : '#fff';
        isoCtx.fillRect(cx + 115, cy - 65, 40, 35); isoCtx.strokeRect(cx + 115, cy - 65, 40, 35);
        isoCtx.fillStyle = '#111'; isoCtx.fillText('(4) Control', cx + 160, cy - 45);

        drawFlowPipe(isoCtx, [[cx + 135, cy - 30], [cx + 135, cy + 125], [cx + 170, cy + 125]], '#00cc44', v4Open);
        isoCtx.strokeRect(cx + 170, cy + 115, 26, 16);
        isoCtx.fillText('Tanque', cx + 165, cy + 145);

        const v3Shifted = isFlowing && cycleStage === 2;
        isoCtx.fillStyle = v3Shifted ? '#FFCD11' : '#e2e8f0';
        isoCtx.fillRect(cx - 45, cy - 45, 86, 32); isoCtx.strokeRect(cx - 45, cy - 45, 86, 32);
        isoCtx.beginPath(); isoCtx.moveTo(cx - 2, cy - 45); isoCtx.lineTo(cx - 2, cy - 13); isoCtx.stroke();
        isoCtx.fillStyle = '#111'; isoCtx.fillText('(3) Carrete', cx - 110, cy - 25);

        drawFlowPipe(isoCtx, [[cx - 2, cy - 110], [cx - 2, cy - 45]], cSuministro, isFlowing);
        drawFlowPipe(isoCtx, [[cx - 2, cy - 13], [cx - 2, cy + 35]], cZona7, isFlowing, cycleStage === 1);

        drawFlowPipe(isoCtx, [[cx - 75, cy + 65], [cx - 75, cy - 29], [cx - 45, cy - 29]], cPiloto, isFlowing && cycleStage === 2);
        isoCtx.fillStyle = '#333'; isoCtx.fillText('(10) Piloto', cx - 135, cy + 20);

        isoCtx.fillStyle = '#fff'; isoCtx.fillRect(cx - 32, cy + 35, 60, 95); isoCtx.strokeRect(cx - 32, cy + 35, 60, 95);
        const py = cy + 85 - (pistonOffset * 32);
        isoCtx.fillStyle = cZona7; isoCtx.fillRect(cx - 31, cy + 36, 58, py - (cy + 36));
        isoCtx.fillStyle = cSuministro; isoCtx.fillRect(cx - 31, py + 16, 58, (cy + 129) - (py + 16));
        isoCtx.fillStyle = '#FFCD11'; isoCtx.fillRect(cx - 30, py, 56, 16); isoCtx.strokeRect(cx - 30, py, 56, 16);
        isoCtx.fillStyle = '#111'; isoCtx.fillText('(5) Pistón', cx + 35, cy + 85);

        drawFlowPipe(isoCtx, [[cx - 160, cy + 100], [cx - 32, cy + 100]], cSuministro, isFlowing);
    }

    function drawWorkScene(boomDeg, stickDeg, tiltDeg) {
        const w = workCanvas.width, h = workCanvas.height;
        workCtx.clearRect(0, 0, w, h);

        const skyGrad = workCtx.createLinearGradient(0, 0, 0, h);
        skyGrad.addColorStop(0, '#3a3228');
        skyGrad.addColorStop(0.6, '#5c4d3c');
        skyGrad.addColorStop(1, '#2b2118');
        workCtx.fillStyle = skyGrad;
        workCtx.fillRect(0, 0, w, h);

        const groundY = h * 0.78;
        workCtx.fillStyle = '#4a3b2c';
        workCtx.beginPath();
        workCtx.moveTo(0, groundY - 20);
        workCtx.lineTo(w * 0.45, groundY - 20);
        workCtx.lineTo(w * 0.58, groundY + 25);
        workCtx.lineTo(w, groundY + 25);
        workCtx.lineTo(w, h); workCtx.lineTo(0, h);
        workCtx.fill();

        const rockX = w * 0.68, rockY = groundY + 22;
        workCtx.fillStyle = '#6e7378';
        workCtx.beginPath(); workCtx.arc(rockX, rockY, 26, 0, Math.PI * 2); workCtx.fill();
        workCtx.fillStyle = '#555a5e';
        workCtx.beginPath(); workCtx.arc(rockX + 32, rockY + 5, 22, 0, Math.PI * 2); workCtx.fill();
        workCtx.beginPath(); workCtx.arc(rockX - 28, rockY + 6, 19, 0, Math.PI * 2); workCtx.fill();

        const baseX = w * 0.22, baseY = groundY - 22;
        workCtx.fillStyle = '#1a1a1a';
        workCtx.beginPath(); workCtx.roundRect(baseX - 65, baseY - 18, 130, 24, 10); workCtx.fill();
        workCtx.strokeStyle = '#444'; workCtx.lineWidth = 2; workCtx.stroke();
        workCtx.fillStyle = '#FFCD11';
        for (let rx = -48; rx <= 48; rx += 24) {
            workCtx.beginPath(); workCtx.arc(baseX + rx, baseY - 6, 6, 0, Math.PI * 2); workCtx.fill();
        }

        workCtx.fillStyle = '#FFCD11';
        workCtx.fillRect(baseX - 55, baseY - 56, 105, 36);
        workCtx.fillStyle = '#111';
        workCtx.fillRect(baseX - 55, baseY - 42, 45, 14);
        workCtx.fillStyle = '#FFCD11'; workCtx.font = 'bold 10px Arial';
        workCtx.fillText('CAT 390F', baseX - 51, baseY - 32);

        workCtx.fillStyle = '#222';
        workCtx.fillRect(baseX + 5, baseY - 82, 42, 34);
        workCtx.fillStyle = '#88ccff';
        workCtx.fillRect(baseX + 24, baseY - 78, 19, 24);

        workCtx.save();
        workCtx.translate(baseX + 25, baseY - 48);

        const boomAngle = (-38 - boomDeg) * Math.PI / 180;
        workCtx.rotate(boomAngle);
        workCtx.fillStyle = '#FFCD11';
        workCtx.strokeStyle = '#111'; workCtx.lineWidth = 2;
        workCtx.beginPath();
        workCtx.moveTo(0, -10); workCtx.lineTo(155, -7); workCtx.lineTo(155, 7); workCtx.lineTo(0, 12);
        workCtx.closePath(); workCtx.fill(); workCtx.stroke();

        workCtx.fillStyle = '#111'; workCtx.fillRect(35, 10, 65, 8);
        workCtx.fillStyle = '#ccc'; workCtx.fillRect(100, 12, 35, 4);

        workCtx.translate(155, 0);
        const stickAngle = (75 + stickDeg) * Math.PI / 180;
        workCtx.rotate(stickAngle);
        workCtx.fillStyle = '#FFCD11';
        workCtx.beginPath();
        workCtx.moveTo(0, -8); workCtx.lineTo(115, -5); workCtx.lineTo(115, 5); workCtx.lineTo(0, 8);
        workCtx.closePath(); workCtx.fill(); workCtx.stroke();

        workCtx.translate(115, 0);
        const tiltAngle = (45 + tiltDeg) * Math.PI / 180;
        workCtx.rotate(tiltAngle);

        workCtx.fillStyle = '#1e1e1e';
        workCtx.fillRect(-14, 0, 28, 65);
        workCtx.strokeStyle = '#FFCD11'; workCtx.lineWidth = 2;
        workCtx.strokeRect(-14, 0, 28, 65);

        workCtx.fillStyle = '#FFCD11';
        const innerPistonY = 12 - (pistonOffset * 10);
        workCtx.fillRect(-7, innerPistonY, 14, 28);

        const chiselPunch = (hammerActive && cycleStage === 2) ? 8 : 0;
        workCtx.fillStyle = '#b0b8c0';
        workCtx.beginPath();
        workCtx.moveTo(-5, 65 + chiselPunch);
        workCtx.lineTo(5, 65 + chiselPunch);
        workCtx.lineTo(0, 92 + chiselPunch);
        workCtx.closePath(); workCtx.fill();

        if (hammerActive && cycleStage === 2) {
            workCtx.fillStyle = '#FFCD11';
            for (let i = 0; i < 6; i++) {
                const sx = (Math.random() - 0.5) * 40;
                const sy = 92 + Math.random() * 15;
                workCtx.beginPath(); workCtx.arc(sx, sy, 2.5, 0, Math.PI * 2); workCtx.fill();
            }
        }
        workCtx.restore();
    }

    function animate() {
        tick++;
        const boomDeg = parseFloat(document.getElementById('boomSlider').value);
        const stickDeg = parseFloat(document.getElementById('stickSlider').value);
        const tiltDeg = parseFloat(document.getElementById('tiltSlider').value);
        const pumpP = parseFloat(document.getElementById('pumpSlider').value);
        const v4Set = parseFloat(document.getElementById('v4Slider').value);

        document.getElementById('boomVal').innerText = boomDeg + '°';
        document.getElementById('stickVal').innerText = stickDeg + '°';
        document.getElementById('tiltVal').innerText = tiltDeg + '°';
        document.getElementById('pumpVal').innerText = pumpP + ' bar';
        document.getElementById('v4SetVal').innerText = v4Set + ' bar';

        if (hammerActive) {
            if (pumpP < v4Set) {
                document.getElementById('pressVal').innerText = pumpP + ' bar';
                document.getElementById('v4Val').innerText = 'BLOQUEADA';
                document.getElementById('v3Val').innerText = 'IZQUIERDA';
                document.getElementById('cycle-badge').innerText = 'FALLA PRESIÓN';
                document.getElementById('cycle-badge').style.color = '#ff4444';
                document.getElementById('logicText').innerText = `⚠️ Presión bomba (${pumpP} bar) menor al tarado de válvula 4 (${v4Set} bar). Aceite bloqueado en zona (7).`;
                pistonOffset = 0;
            } else {
                const phase = tick % 48;
                if (phase < 12) {
                    cycleStage = 0;
                    pistonOffset = 0;
                    document.getElementById('v4Val').innerText = 'CARGANDO N₂';
                    document.getElementById('v3Val').innerText = 'IZQUIERDA';
                    document.getElementById('logicText').innerText = '1. INICIO: Aceite llena zona (6) y comprime nitrógeno en acumulador (1).';
                } else if (phase < 30) {
                    cycleStage = 1;
                    pistonOffset = (phase - 12) / 18;
                    document.getElementById('v4Val').innerText = 'ABIERTA (TANQUE)';
                    document.getElementById('v3Val').innerText = 'IZQUIERDA';
                    document.getElementById('logicText').innerText = '2. ELEVACIÓN: Válvula (4) drena zona (7) al tanque; pistón (5) asciende.';
                } else if (phase < 38) {
                    cycleStage = 2;
                    pistonOffset = 1 - ((phase - 30) / 8);
                    document.getElementById('v4Val').innerText = 'ABIERTA';
                    document.getElementById('v3Val').innerText = 'DERECHA (DISPARO)';
                    document.getElementById('logicText').innerText = '3. DISPARO: Línea piloto (10) mueve carrete (3); acumulador descarga golpe.';
                } else {
                    cycleStage = 3;
                    pistonOffset = 0;
                    document.getElementById('v4Val').innerText = 'CERRANDO';
                    document.getElementById('v3Val').innerText = 'RETORNO';
                    document.getElementById('logicText').innerText = '4. RETORNO: Ranura (12) drena piloto; freno hidráulico amortigua impacto.';
                }
                document.getElementById('pressVal').innerText = v4Set + ' bar';
                document.getElementById('n2Val').innerText = Math.round(60 + pistonOffset * 95) + ' bar';
                document.getElementById('cycle-badge').innerText = 'OPERANDO';
                document.getElementById('cycle-badge').style.color = '#00ff88';
            }
        } else {
            document.getElementById('pressVal').innerText = '0 bar';
            document.getElementById('n2Val').innerText = '60 bar';
            document.getElementById('v4Val').innerText = 'CERRADA';
            document.getElementById('v3Val').innerText = 'REPOSO';
            document.getElementById('cycle-badge').innerText = 'STANDBY';
            document.getElementById('cycle-badge').style.color = '#FFCD11';
        }

        drawISO(pumpP, v4Set, false);
        drawWorkScene(boomDeg, stickDeg, tiltDeg);
        requestAnimationFrame(animate);
    }

    animate();
</script>
</body>
</html>
"""

components.html(html_simulador, height=820, scrolling=False)

