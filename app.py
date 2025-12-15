import streamlit as st
from streamlit_option_menu import option_menu
import plotly.graph_objects as go
import urllib.parse

# --- CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(
    page_title="HealthStats",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- ESTILOS CSS PERSONALIZADOS ---
st.markdown("""
<style>
    /* Colores y fuentes */
    :root {
        --primary-color: #008080; /* Teal / Verde Azulado Sanitario */
        --background-color: #ffffff;
        --secondary-background-color: #f0f8ff;
        --text-color: #333333;
    }
    
    .main {
        background-color: var(--background-color);
        color: var(--text-color);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    h1, h2, h3 {
        color: var(--primary-color);
    }
    
    /* Botones */
    .stButton>button {
        background-color: var(--primary-color);
        color: white;
        border-radius: 8px;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #006666;
        color: white;
    }
    
    /* Tarjetas personalizadas (simuladas con columnas) */
    div[data-testid="column"] {
        border-radius: 10px;
        padding: 1rem;
    }
    
    /* Ajuste del sidebar */
    section[data-testid="stSidebar"] {
        background-color: #f8f9fa;
    }
    
    /* Mensajes de éxito/info */
    .stAlert {
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR & NAVEGACIÓN ---
with st.sidebar:
    st.markdown('<div style="text-align: center;"><img src="https://cdn-icons-png.flaticon.com/512/2966/2966334.png" width="100"></div>', unsafe_allow_html=True)
    st.markdown("<h1 style='text-align: center; color: #008080;'>HealthStats</h1>", unsafe_allow_html=True)
    
    selected = option_menu(
        menu_title=None,
        options=["Inicio", "Servicios", "Paquetes", "Metodología", "Sobre Mí", "Contacto"],
        icons=["house", "list-task", "box-seam", "gear", "person", "envelope"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "5!important", "background-color": "#fafafa"},
            "icon": {"color": "#008080", "font-size": "25px"}, 
            "nav-link": {"font-size": "16px", "text-align": "left", "margin":"0px", "--hover-color": "#eee", "color": "black"},
            "nav-link-selected": {"background-color": "#008080"},
        }
    )
    
    st.markdown("---")
    st.info("💡 **Ética y Rigor**\n\nFinalidad formativa y científica.\nCumplimiento de integridad académica.")

# --- SECCIONES ---

# 1. INICIO
if selected == "Inicio":
    st.title("Asesoramiento y análisis estadístico en ciencias de la salud")
    st.subheader("Apoyo metodológico y estadístico para TFG, TFM, tesis doctorales y artículos científicos sanitarios.")
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("### 🏥\n**Investigación Real**")
        st.write("Estadística aplicada directamente a problemas de salud y clínica.")
    with col2:
        st.markdown("### 📊\n**R & SPSS**")
        st.write("Análisis robustos con los software más demandados, explicados paso a paso.")
    with col3:
        st.markdown("### 🎓\n**Enfoque Ético**")
        st.write("Orientado a tu formación y a la publicación científica de calidad.")
        
    st.markdown("---")
    
    # CTA Principal
    st.markdown("""
    <div style="text-align: center; margin: 2rem 0;">
        <a href="https://wa.me/34665335104" target="_blank">
            <button style="background-color: #25D366; color: white; padding: 15px 32px; text-align: center; text-decoration: none; display: inline-block; font-size: 18px; border-radius: 8px; border: none; cursor: pointer; font-weight: bold;">
                📱 Solicitar valoración gratuita vía WhatsApp
            </button>
        </a>
    </div>
    """, unsafe_allow_html=True)
    

    # EL GANCHO (Interactive Widget) - VELOCÍMETRO
    st.markdown("---")
    st.subheader("🌡️ Termómetro de Datos: Auditoría Interactiva")
    st.write("Mide el pulso de tus datos. Haz clic en los niveles para ver el estado de tu investigación.")

    # Inicializar nivel
    if 'gauge_level' not in st.session_state:
        st.session_state['gauge_level'] = 0 # 0-100 scale

    # Funciones de estado
    def set_level(val):
        st.session_state['gauge_level'] = val

    # Interfaz de Control (Botones de Nivel)
    l1, l2, l3, l4, l5 = st.columns(5)
    
    # Definición de estados y textos
    # Definición de estados y textos
    states = {
        10: {
            "label": "N1: Integridad", 
            "color": "#FF4B4B", 
            "msg": "🔴 **NIVEL 1: INTEGRIDAD BÁSICA** (0-20%)", 
            "desc": "La base debe ser accesible y tener una estructura coherente.",
            "checklist": [
                "¿El archivo abre sin errores (Excel/CSV)?",
                "¿Cada columna tiene un nombre único y válido?",
                "¿Cada fila es un paciente/sujeto único?",
                "¿Existe una variable ID que identifique a cada caso?"
            ],
            "action": "Limpieza estructural previa."
        },
        35: {
            "label": "N2: Tipología", 
            "color": "#FFA500", 
            "msg": "🟠 **NIVEL 2: TIPOLOGÍA DE VARIABLES** (20-40%)", 
            "desc": "Las variables deben estar correctamente definidas y clasificadas.",
            "checklist": [
                "¿Diferencias entre Cualitativas y Cuantitativas?",
                "¿Los números son números (no texto)?",
                "¿Códigos consistentes (ej. 0/1 y no mezclado con H/M)?",
                "¿Variables categóricas bien etiquetadas?"
            ],
            "action": "Diccionario de variables y recodificación."
        },
        55: {
            "label": "N3: Missings", 
            "color": "#FFFF00", 
            "msg": "🟡 **NIVEL 3: VALORES PERDIDOS** (40-60%)", 
            "desc": "El control de los datos faltantes es crítico para evitar sesgos.",
            "checklist": [
                "¿Sabes cuántos valores faltan por variable?",
                "¿Las variables clave tienen menos del 20% de vacíos?",
                "¿Has identificado si la pérdida es aleatoria?",
                "¿Se han eliminado casos vacíos inservibles?"
            ],
            "action": "Imputación de datos o análisis de patrón NA."
        },
        75: {
            "label": "N4: Consistencia", 
            "color": "#90EE90", 
            "msg": "🟢 **NIVEL 4: CONSISTENCIA INTERNA** (60-80%)", 
            "desc": "Los datos deben tener sentido clínico y biológico.",
            "checklist": [
                "¿Rangos biológicos posibles (ej. Edad < 120)?",
                "¿Coherencia lógica (ej. No embarazo en hombres)?",
                "¿Fechas cronológicas correctas (Diagnóstico < Alta)?",
                "¿Outliers (extremos) detectados y justificados?"
            ],
            "action": "Justificar outliers o corregir errores de registro."
        },
        100: {
            "label": "N5: Estadística", 
            "color": "#008080", 
            "msg": "🔵 **NIVEL 5: LISTA PARA ANÁLISIS** (100%)", 
            "desc": "Base perfecta para iniciar estadística inferencial.",
            "checklist": [
                "¿Variable Dependiente (outcome) clara?",
                "¿Tamaño muestral suficiente por grupo?",
                "¿Comprobada Normalidad y Homocedasticidad?",
                "¿Supuestos de modelos multivariantes revisados?"
            ],
            "action": "¡Luz verde! Tests de hipótesis y modelos."
        }
    }

    if l1.button("Nivel 1"): set_level(10)
    if l2.button("Nivel 2"): set_level(35)
    if l3.button("Nivel 3"): set_level(55)
    if l4.button("Nivel 4"): set_level(75)
    if l5.button("Nivel 5"): set_level(100)

    # Valor actual
    current_val = st.session_state['gauge_level'] if st.session_state['gauge_level'] > 0 else 0
    
    # Encontrar estado actual (closest key)
    # Map current_val to state keys
    state_key = 10
    if current_val >= 100: state_key = 100
    elif current_val >= 75: state_key = 75
    elif current_val >= 55: state_key = 55
    elif current_val >= 35: state_key = 35
    
    state_data = states.get(state_key) if current_val > 0 else {"label": "Inicio", "color": "lightgrey", "msg": "Selecciona un nivel para ver los requisitos", "desc": "", "checklist": [], "action": "Haz clic en los botones de arriba."}

    # GRAFICO PLOTLY
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = current_val,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Calidad de Base de Datos (%)"},
        gauge = {
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': "black"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 20], 'color': '#FF4B4B'},  
                {'range': [20, 40], 'color': '#FFA500'}, 
                {'range': [40, 60], 'color': '#FFFF00'}, 
                {'range': [60, 80], 'color': '#90EE90'}, 
                {'range': [80, 100], 'color': '#008080'} 
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': current_val
            }
        }
    ))
    
    fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)

    # PANEL INFORMATIVO
    if current_val > 0:
        st.info(f"### {state_data['msg']}")
        
        c_check, c_act = st.columns([2, 1])
        with c_check:
            st.markdown("**📋 Requisitos de este nivel:**")
            for item in state_data['checklist']:
                st.markdown(f"- {item}")
        with c_act:
            st.markdown("**💡 Siguiente paso:**")
            st.write(state_data['desc'])
            st.success(f"**Recomendación:** {state_data['action']}")

# 2. SERVICIOS
if selected == "Servicios":
    st.title("Mis Servicios")
    st.write("Ofrezco servicios estadísticos especializados en investigación sanitaria, adaptados al nivel académico y al tipo de proyecto.")
    
    with st.expander("🔹 Asesoramiento estadístico inicial", expanded=True):
        st.write("Ideal para las fases iniciales de tu proyecto. Revisamos juntos tus objetivos, definimos las variables correctamente y elegimos las pruebas estadísticas más adecuadas para tu estudio.")
    
    with st.expander("🔹 Análisis estadístico de datos"):
        st.write("Me encargo de la 'carpintería' de datos: limpieza, depuración, análisis descriptivo, inferencial y modelos multivariantes (Regresión, Logística, etc.) usando R o SPSS.")
        
    with st.expander("🔹 Interpretación de resultados"):
        st.write("No te entrego solo tablas. Traduzco los números a lenguaje científico claro y te ayudo con la redacción del apartado de resultados para tu memoria o artículo.")
        
    with st.expander("🔹 Revisión estadística de trabajos"):
        st.write("Si ya tienes el análisis, lo reviso para detectar posibles errores, mejorar el rigor metodológico y asegurar que cumple con los estándares de revisión por pares.")

# 3. PAQUETES
if selected == "Paquetes":
    st.title("Paquetes Disponibles")
    st.write("Elige la opción que mejor se adapte a tu etapa académica.")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("### 🎓 TFG")
        st.info("**Desde 200 €**")
        st.write("- Limpieza básica")
        st.write("- Descriptiva")
        st.write("- Contrastes básicos")
        st.write("- Redacción resultados")
        
    with col2:
        st.markdown("### 🎓 TFM")
        st.success("**Desde 400 €**")
        st.write("- Todo lo del TFG")
        st.write("- Modelos multivariantes")
        st.write("- Gráficos avanzados")
        st.write("- Apoyo defensa")
        
    with col3:
        st.markdown("### 🔬 Artículo")
        st.warning("**Desde 750 €**")
        st.write("- Enfoque 'Paper'")
        st.write("- Normas de revista")
        st.write("- Revisión por pares")
        st.write("- Respuesta a revisores")
        
    with col4:
        st.markdown("### 🚀 Avanzado")
        st.error("**Desde 1500 €** o **250 €/mes**")
        st.write("- Análisis de supervivencia")
        st.write("- Datos longitudinales")
        st.write("- Modelos mixtos")
        st.write("- Consultoría continua")

    st.markdown("---")
    st.info("ℹ️ **Nota:** Si solo se solicitan servicios sueltos de cada paquete y no el paquete entero, se aplicará el precio correspondiente a cada servicio solicitado.")

# 4. METODOLOGÍA
if selected == "Metodología":
    st.title("Metodología de Trabajo")
    
    st.markdown("""
    1. **Contacto:** Me cuentas tu proyecto y necesidades.
    2. **Plan:** Diseñamos una hoja de ruta y presupuesto.
    3. **Análisis:** Ejecuto el análisis manteniendo comunicación constante.
    4. **Interpretación:** Te explico los resultados para que los entiendas.
    5. **Entrega:** Recibes informe, sintaxis y gráficos listos.
    """)
    
    st.markdown("---")
    st.subheader("Software")
    st.write("El cliente elige la herramienta, yo pongo el conocimiento.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 🟦 R Project")
        st.write("Potencia gráfica, reproducibilidad y estándares modernos de ciencia de datos.")
    with col2:
        st.markdown("### 🟥 SPSS")
        st.write("El estándar clásico en el ámbito clínico y hospitalario. Robusto y aceptado.")

# 5. TARIFAS (Integrado en Paquetes o separado según gusto, aquí separado por petición)
# El usuario pidió una sección E. TARIFAS Y PRESUPUESTO pero en el menú puse Paquetes.
# Voy a asumir que Paquetes muestra el QUE y esta sección explica el COMO del dinero, 
# pero dado que el menú tiene un límite, puedo ponerlo brevemente aquí o en Contacto.
# Sin embargo, siguiendo la estructura del menú:
# He puesto "Paquetes" en el menú, que cubre la sección C.
# La sección E "TARIFAS" la integraré visualmente o puedo añadir un subheader aquí.
    st.markdown("---")
    st.subheader("💰 Tarifas y Presupuesto")
    st.write("Las tarifas dependen del nivel académico, tamaño de la base de datos y complejidad del análisis. Trabajo bajo presupuesto cerrado, sin sorpresas.")
    
    st.markdown("""
    <a href="https://wa.me/34665335104?text=Hola%20Sergio,%20quisiera%20un%20presupuesto%20para..." target="_blank">
        <button style="background-color: #008080; color: white; padding: 10px 20px; border-radius: 5px; border: none; cursor: pointer;">
            Solicitar presupuesto sin compromiso
        </button>
    </a>
    """, unsafe_allow_html=True)

# 5. SOBRE MÍ (Ajuste de índice por si acaso)
if selected == "Sobre Mí":
    st.title("Sobre Mí: Sergio")
    
    st.write("""
    ¡Hola! Soy Sergio.
    
    Actualmente soy **estudiante de doctorado** y me apasiona la estadística aplicada a las ciencias de la salud. 
    Entiendo la frustración que sienten muchos profesionales sanitarios cuando se enfrentan al análisis de datos, 
    y mi objetivo es convertir ese estrés en claridad y resultados sólidos.
    
    Mis valores fundamentales son el **rigor científico**, la **ética en el tratamiento de datos** y la **vocación formativa**. 
    No solo analizo tus datos, quiero que entiendas lo que dicen sobre tu investigación.
    """)

# 6. CONTACTO
if selected == "Contacto":
    st.title("Hablemos de tu proyecto")
    
    with st.form("contact_form"):
        name = st.text_input("Nombre")
        work_type = st.selectbox("Tipo de trabajo", ["TFG", "TFM", "Tesis Doctoral", "Artículo Científico", "Otro"])
        health_area = st.text_input("Área sanitaria (ej. Enfermería, Medicina, Psico...)")
        message = st.text_area("Cuéntame brevemente qué necesitas")
        
        submit = st.form_submit_button("Preparar mensaje de contacto")
        
        if submit:
            # Generar link de WhatsApp con los datos
            whatsapp_msg = f"Hola Sergio, soy {name}. Necesito ayuda con un {work_type} en el área de {health_area}. {message}"
            encoded_msg = urllib.parse.quote(whatsapp_msg)
            whatsapp_url = f"https://wa.me/34665335104?text={encoded_msg}"
            
            st.success("¡Formulario procesado! Pulsa el botón de abajo para enviármelo por WhatsApp.")
            st.markdown(f"""
            <a href="{whatsapp_url}" target="_blank">
                <button style="background-color: #25D366; color: white; padding: 10px 24px; border-radius: 8px; border: none; font-size: 16px; cursor: pointer;">
                    🚀 Enviar ahora por WhatsApp
                </button>
            </a>
            """, unsafe_allow_html=True)
            
            # Opción Mailto
            st.write("O si prefieres correo:")
            mailto_link = f"mailto:?subject=Consulta%20Estadística%20-{name}&body={whatsapp_msg.replace(' ', '%20')}"
            st.markdown(f"[Abrir en mi gestor de correo]({mailto_link})")

    st.markdown("---")
    st.write("💬 **WhatsApp:** Contacto directo pulsando el botón")

# Footer simple
st.markdown("---")
st.markdown("<div style='text-align: center; color: grey; font-size: 0.8em;'>© 2025 Sergio - Estadística Salud | Diseño y Análisis</div>", unsafe_allow_html=True)
