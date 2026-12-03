import time
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

# Configuración de pantalla completa
st.set_page_config(
    page_title="Simulador 3 Vistas - Martillo CAT 390", layout="wide"
)

# Estilos CSS para compactar la pantalla y dar aspecto de panel industrial
st.markdown(
    """
    <style>
    .block-container {padding-top: 1.5rem; padding-bottom: 1rem;}
    h3 {margin-top: 0rem; font-size: 1.15rem;}
    </style>
""",
    unsafe_allow_html=True,
)

st.title(
    "🚜 Simulador Integral: Martillo Hidráulico CAT 390 (Sistema UENR0471-17)"
)

# Colores oficiales del manual CAT (Página 1)
ROJO = "#FF0000"  # Alta presión (Suministro / Acumulador)
MORADO = "#C5A3FF"  # Nitrógeno presurizado
VERDE = "#39FF14"  # Retorno / Tanque
CELESTE = "#33E6FF"  # Aceite bloqueado
AMARILLO = "#FFFF00"  # Piezas móviles / Válvulas activadas
GRIS = "#7F7F7F"  # Cuerpo en corte

# --- DIVISIÓN DE LA PANTALLA EN 3 ÁREAS ---
# Columna Izquierda: Plano ISO (35%)
# Columna Central: Mandos y Funcionamiento (30%)
# Columna Derecha: Movimiento Físico del Implemento (35%)
col_plano, col_mandos, col_implemento = st.columns([1.1, 0.95, 1.1])

# ==============================================================================
# 2. SECCIÓN CENTRAL: MANDOS Y CONTROL DEL OPERADOR
# ==============================================================================
with col_mandos:
    st.subheader("🕹️ 2. Mandos y Control del Sistema")
    with st.container(border=True):
        st.markdown("**Controles de Cabina (Excavadora)**")
        pedal_activo = st.toggle(
            "Pedal de Flujo Auxiliar (Activar Martillo)", value=True
        )
        modo_animacion = st.radio(
            "Modo de Operación:",
            [
                "🔄 Animación Continua (Automático)",
                "⏯️ Paso a Paso (Manual)",
            ],
            horizontal=True,
        )

        presion_bomba = st.slider(
            "Presión Bomba Auxiliar (bar)", 150, 320, 260
        )
        presion_v4 = st.slider("Tarado Válvula Control (4) (bar)", 160, 300, 220)

    # Control de fase (0: Inicio, 1: Elevación, 2: Disparo, 3: Retorno)
    if "fase" not in st.session_state:
        st.session_state.fase = 0

    if not pedal_activo:
        fase_actual = -1  # Apagado
    elif "Manual" in modo_animacion:
        fase_manual = st.selectbox(
            "Selecciona Etapa del Ciclo:",
            [
                "0. Ciclo de Inicio (Carga N₂)",
                "1. Ciclo de Elevación (Sube Pistón)",
                "2. Ciclo de Disparo (Impacto)",
                "3. Ciclo de Retorno (Freno Hidráulico)",
            ],
        )
        fase_actual = int(fase_manual[0])
    else:
        fase_actual = st.session_state.fase

    # Lógica de estados según el manual CAT
    with st.container(border=True):
        st.markdown("**⚙️ ¿Cómo funciona en esta etapa?**")
        if fase_actual == -1:
            st.warning(
                "⏸️ **Sistema en Reposo:** El pedal auxiliar está suelto. No"
                " hay flujo hacia la válvula de retención (2)."
            )
            estado_v4, estado_v3, pos_piston, pos_cincel = (
                "Cerrada",
                "Izquierda",
                0.0,
                0.0,
            )
            c_suministro, c_z7, c_z6, c_piloto = (
                VERDE,
                CELESTE,
                VERDE,
                VERDE,
            )

        elif presion_bomba < presion_v4:
            st.error(
                f"⚠️ **Presión Insuficiente ({presion_bomba} bar <"
                f" {presion_v4} bar):** La válvula de control (4) NO abre. El"
                " aceite en la zona (7) queda atrapado (celeste) y el pistón"
                " no sube."
            )
            estado_v4, estado_v3, pos_piston, pos_cincel = (
                "Cerrada (Falla)",
                "Izquierda",
                0.0,
                0.0,
            )
            c_suministro, c_z7, c_z6, c_piloto = ROJO, CELESTE, ROJO, VERDE

        elif fase_actual == 0:
            st.info(
                "🔵 **1. Ciclo de Inicio:** El aceite entra por la"
                " retención (2), llena la zona (6) y comprime el Nitrógeno (1)."
                " La válvula (4) sigue cerrada bloqueando la zona (7)."
            )
            estado_v4, estado_v3, pos_piston, pos_cincel = (
                "Cerrada (Cargando)",
                "Izquierda",
                0.0,
                0.0,
            )
            c_suministro, c_z7, c_z6, c_piloto = ROJO, CELESTE, ROJO, VERDE

        elif fase_actual == 1:
            st.success(
                "🟢 **2. Ciclo de Elevación:** Se alcanza la presión tarada."
                " Abre la válvula (4) y drena la zona (7) al tanque (verde)."
                " La presión en (6) empuja el pistón (5) hacia arriba."
            )
            estado_v4, estado_v3, pos_piston, pos_cincel = (
                "ABIERTA (A Tanque)",
                "Izquierda",
                1.3,
                0.0,
            )
            c_suministro, c_z7, c_z6, c_piloto = ROJO, VERDE, ROJO, VERDE

        elif fase_actual == 2:
            st.error(
                "🔴 **3. Ciclo de Disparo:** Arriba, el pistón abre el paso"
                " piloto (10) y mueve el carrete principal (3) a la derecha."
                " El acumulador (1) descarga sobre la brida (8) impulsando el"
                " golpe."
            )
            estado_v4, estado_v3, pos_piston, pos_cincel = (
                "Abierta",
                "DERECHA (Disparo)",
                0.2,
                -0.15,
            )
            c_suministro, c_z7, c_z6, c_piloto = ROJO, ROJO, ROJO, ROJO

        else:  # fase_actual == 3
            st.warning(
                "🟡 **4. Ciclo de Retorno:** Al golpear, la ranura (12) drena"
                " el piloto (10) al tanque (13). El carrete (3) vuelve a la"
                " izquierda y el freno hidráulico (11) amortigua el pistón."
            )
            estado_v4, estado_v3, pos_piston, pos_cincel = (
                "Cerrando",
                "Izquierda (Retorno)",
                0.0,
                -0.05,
            )
            c_suministro, c_z7, c_z6, c_piloto = ROJO, VERDE, ROJO, VERDE

        # Indicadores rápidos de estado de válvulas
        m1, m2 = st.columns(2)
        m1.metric("Válvula Control (4)", estado_v4)
        m2.metric("Carrete Principal (3)", estado_v3)


# ==============================================================================
# 1. SECCIÓN IZQUIERDA: PLANO HIDRÁULICO ESQUEMÁTICO (ISO)
# ==============================================================================
with col_plano:
    st.subheader("📐 1. Plano Hidráulico (Esquema ISO)")
    with st.container(border=True):
        fig_iso, ax = plt.subplots(figsize=(5, 6.2))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 12)
        ax.axis("off")
        ax.set_title("Circuito Esquemático (Pág. 2-6 Manual)", fontsize=10)

        # Línea de entrada (Bomba -> Retención 2)
        ax.plot([0.5, 2.5], [9.5, 9.5], color=c_suministro, lw=4)
        ax.text(
            0.5,
            9.8,
            "Bomba Aux.",
            fontsize=8,
            fontweight="bold",
            color=c_suministro,
        )

        # Símbolo Válvula de Retención (2)
        ax.add_patch(
            patches.Circle(
                (2.8, 9.5), 0.35, facecolor=AMARILLO, edgecolor="black", lw=1.5
            )
        )
        ax.text(2.8, 10.1, "(2) Check", ha="center", fontsize=8)

        # Línea principal roja hacia Acumulador (1) y Válvula Control (4)
        ax.plot([3.15, 8.0], [9.5, 9.5], color=c_suministro, lw=4)
        ax.plot([5.0, 5.0], [9.5, 10.5], color=c_suministro, lw=4)

        # Símbolo Acumulador (1)
        ax.add_patch(
            patches.FancyBboxPatch(
                (4.4, 10.5),
                1.2,
                1.2,
                boxstyle="round,pad=0.1",
                facecolor="white",
                edgecolor="black",
                lw=1.5,
            )
        )
        ax.add_patch(patches.Rectangle((4.45, 11.1), 1.1, 0.55, facecolor=MORADO))
        ax.add_patch(
            patches.Rectangle((4.45, 10.55), 1.1, 0.55, facecolor=c_suministro)
        )
        ax.text(
            5.8, 11.1, "(1) Acumulador N₂", fontsize=8, fontweight="bold"
        )

        # Símbolo Válvula de Control de Presión (4)
        color_v4 = AMARILLO if "ABIERTA" in estado_v4 else "white"
        ax.add_patch(
            patches.Rectangle(
                (7.5, 8.3), 1.2, 1.2, facecolor=color_v4, edgecolor="black", lw=1.5
            )
        )
        ax.text(8.9, 8.9, "(4) Válvula\nControl", fontsize=8)
        # Línea de retorno a Tanque desde (4)
        ax.plot([8.1, 8.1, 9.2], [8.3, 2.0, 2.0], color=VERDE, lw=3)
        ax.add_patch(
            patches.Rectangle(
                (8.8, 1.5), 0.8, 0.5, facecolor="none", edgecolor="black", lw=1.5
            )
        )
        ax.text(9.2, 1.1, "Tanque", ha="center", fontsize=8)

        # Símbolo Carrete Principal (3) - Válvula direccional 2 posiciones
        color_v3 = AMARILLO if "DERECHA" in estado_v3 else "lightgray"
        ax.add_patch(
            patches.Rectangle(
                (3.8, 6.2), 2.4, 1.1, facecolor=color_v3, edgecolor="black", lw=1.5
            )
        )
        ax.plot([5.0, 5.0], [6.2, 7.3], color="black", lw=1)
        ax.text(
            3.6, 6.7, "(3) Carrete\nPrincipal", ha="right", fontsize=8
        )

        # Conexión Acumulador -> Carrete (3) -> Cámara Superior (7)
        ax.plot([5.0, 5.0], [7.3, 9.5], color=c_suministro, lw=4)
        ax.plot([5.0, 5.0], [4.8, 6.2], color=c_z7, lw=4)

        # Línea Piloto (10) hacia extremo izquierdo del Carrete (3)
        ax.plot(
            [2.2, 2.2, 3.8],
            [3.2, 6.75, 6.75],
            color=c_piloto,
            lw=2.5,
            linestyle="--",
        )
