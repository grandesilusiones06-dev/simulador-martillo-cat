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
