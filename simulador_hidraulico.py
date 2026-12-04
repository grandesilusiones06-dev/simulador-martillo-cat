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
