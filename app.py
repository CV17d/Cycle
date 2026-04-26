import streamlit as st
import time
import base64
import streamlit.components.v1 as components
from src.services.clock_service import ClockService
from src.ui.visuals import get_styles, generate_clock_svg, render_info

# Page Configuration
st.set_page_config(
    page_title="CYCLE Premium Clock",
    page_icon="🕒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Logic
if 'clock_service' not in st.session_state:
    st.session_state.clock_service = ClockService()

# Sidebar
st.sidebar.markdown("<br>", unsafe_allow_html=True)

# Theme and Material Selection
col_t1, col_t2 = st.sidebar.columns(2)
with col_t1:
    selected_theme = st.radio("Modo", ["Oscuro", "Claro"], index=0)
with col_t2:
    selected_material = st.radio("Material", ["Acero", "Oro", "Plata", "Carbono"], index=0)

# Movement Type
movement_type = st.sidebar.radio("Movimiento", ["Cuarzo (Tic-Tac)", "Automatico (Barrido)"], index=0)
is_smooth = movement_type == "Automatico (Barrido)"
timezones = ["America/Bogota", "UTC", "America/New_York", "Europe/London", "Asia/Tokyo", "Europe/Madrid"]
selected_tz = st.selectbox("Zona Horaria", timezones, index=0)

# PLUS: Crown Interaction (Ajuste de Hora Realista)
st.sidebar.markdown("---")
st.sidebar.subheader("Interaccion Realista")
crown_extracted = st.sidebar.toggle("Extraer Corona", value=False)

if crown_extracted:
    st.sidebar.warning("🕒 Modo de ajuste activado")
    st.sidebar.write("Usa la **rueda del ratón (scroll)** sobre el reloj para ajustar la hora.")
    
    # Hidden buttons for the JS bridge
    if 'manual_offset' not in st.session_state: st.session_state.manual_offset = 0
    
    col_a, col_b = st.sidebar.columns(2)
    with col_a:
        if st.button("⬅️ Retroceder"):
            st.session_state.manual_offset -= 1
    with col_b:
        if st.button("➡️ Avanzar"):
            st.session_state.manual_offset += 1
            
    current_offset = st.session_state.manual_offset
else:
    current_offset = st.session_state.get('manual_offset', 0)

# PLUS: Chronograph (Idea 3)
st.sidebar.markdown("---")
st.sidebar.subheader("Cronografo")
if 'chrono_on' not in st.session_state: st.session_state.chrono_on = False
if 'chrono_time' not in st.session_state: st.session_state.chrono_time = 0

col_c1, col_c2 = st.sidebar.columns(2)
with col_c1:
    if st.button("Start/Stop"):
        st.session_state.chrono_on = not st.session_state.chrono_on
with col_c2:
    if st.button("Reset"):
        st.session_state.chrono_on = False
        st.session_state.chrono_time = 0

# PLUS: Nokia-style Voice Announcement (Moved to Herramientas)
# show_explorer logic moved down

st.sidebar.markdown("---")
st.sidebar.subheader("Herramientas")
if st.sidebar.button("Decir la hora"):
    st.session_state.should_speak = True
show_explorer = st.sidebar.checkbox("Visualizar Nodos", value=False)
st.sidebar.markdown("<br><br>", unsafe_allow_html=True)

# Apply Styles with dynamic theme and material
st.markdown(get_styles(selected_theme, selected_material), unsafe_allow_html=True)

# Header
st.markdown("<h1 class='title-text'>CYCLE</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle-text' style='letter-spacing: 5px; font-weight: 300;'>PRECISION TIMEKEEPING</p>", unsafe_allow_html=True)

# Main Content Placeholders
clock_placeholder = st.empty()
info_placeholder = st.empty()
explorer_placeholder = st.empty()
voice_placeholder = st.empty()

# EXTRA PLUS: Keyboard Shortcuts (Espacio para hablar)
# Lo registramos una sola vez fuera del loop para mayor estabilidad
import streamlit.components.v1 as components
components.html("""
    <script>
    const doc = window.parent.document;
    doc.addEventListener('keydown', function(e) {
        if (e.code === 'Space') {
            e.preventDefault();
            // Buscamos el botón en el sidebar
            const btn = Array.from(doc.querySelectorAll('button')).find(el => el.innerText.toLowerCase().includes('decir la hora'));
            if (btn) btn.click();
        }
    });

    // Sensor de Scroll para la corona
    doc.addEventListener('wheel', function(e) {
        // Solo si el sidebar indica que la corona está fuera
        // Buscamos los botones de ajuste manual
        if (e.deltaY > 0) {
            const btn = Array.from(doc.querySelectorAll('button')).find(el => el.innerText.toLowerCase().includes('retroceder'));
            if (btn) btn.click();
        } else if (e.deltaY < 0) {
            const btn = Array.from(doc.querySelectorAll('button')).find(el => el.innerText.toLowerCase().includes('avanzar'));
            if (btn) btn.click();
        }
    }, { passive: true });
    </script>
""", height=0)

# Animation Loop
def run_clock():
    # Loop local para evitar el re-run completo de la página
    while True:
        try:
            # PLUS: Handle Manual Mode Offset via Crown
            offset = current_offset
            
            # Fetch data from service
            data = st.session_state.clock_service.get_time_data(selected_tz, offset_minutes=offset, is_smooth=is_smooth)
            
            # Chrono Logic
            if st.session_state.get('chrono_on', False):
                st.session_state.chrono_time += 1
            chrono_angle = (st.session_state.chrono_time * 6) % 360

            chrono_angle = (st.session_state.chrono_time * 6) % 360

            # Generate SVG with theme, crown and material support
            svg_code = generate_clock_svg(
                data["hour_angle"], 
                data["min_angle"], 
                data["sec_angle"],
                theme=selected_theme,
                crown_out=crown_extracted,
                material=selected_material,
                chrono_angle=chrono_angle
            )
            b64_svg = base64.b64encode(svg_code.encode()).decode()
            
            # Sidebar already handled, now main content
            with clock_placeholder.container():
                main_col_left, main_col_right = st.columns([1, 1])
                
                # Analog Clock on the Left
                with main_col_left:
                    st.image(f"data:image/svg+xml;base64,{b64_svg}", use_container_width=True)
                
                # Digital Clock on the Right
                with main_col_right:
                    st.markdown("<div style='height: 120px;'></div>", unsafe_allow_html=True) # Spacer
                    render_info(selected_tz, data["current_time"], theme=selected_theme)

            # PLUS: Node Explorer (Visualizing the CDLL Pointers)
            if show_explorer:
                with explorer_placeholder.container():
                    with st.expander("🔍 Explorador de Nodos (Estructura CDLL)", expanded=True):
                        st.markdown("### Estado de los Punteros en Tiempo Real")
                        cols = st.columns(3)
                        units = [("Horas", "hours"), ("Minutos", "minutes"), ("Segundos", "seconds")]
                        
                        for i, (label, key) in enumerate(units):
                            n = data["nodes"][key]
                            with cols[i]:
                                st.markdown(f"**{label}**")
                                st.code(f"Prev: {n['prev']}\nCurr: {n['curr']}\nNext: {n['next']}")
                        
                        st.info("Esta sección demuestra el uso de la **Lista Circular Doble**, mostrando cómo cada nodo apunta a su anterior y siguiente de forma infinita.")
            else:
                explorer_placeholder.empty()

            # Navigation and adjustment logic handled by the bridge above
            
            # EXTRA PLUS: Nokia-style Voice Announcement (Triggered from Sidebar)
            if st.session_state.get('should_speak', False):
                h, m = data["current_time"].hour, data["current_time"].minute
                time_str = f"La hora es, {h} y {m} minutos"
                # Limpiamos el placeholder y usamos un timestamp para forzar la ejecución
                voice_placeholder.empty()
                with voice_placeholder.container():
                    components.html(f"""
                        <script>
                        // ID Único: {time.time()}
                        const msg = new SpeechSynthesisUtterance("{time_str}");
                        msg.lang = 'es-ES';
                        const synth = window.parent.speechSynthesis || window.speechSynthesis;
                        
                        // Cancelamos cualquier mensaje anterior para evitar que se bloquee la cola
                        synth.cancel();
                        synth.speak(msg);
                        </script>
                    """, height=0)
                st.session_state.should_speak = False

            # Smooth synchronization

            # Smooth synchronization
            # Si es barrido suave, actualizamos más rápido (10 fps aprox)
            # Si es cuarzo, cada segundo es suficiente
            sleep_time = 0.1 if is_smooth else 1
            time.sleep(sleep_time)
        except Exception as e:
            st.error(f"Error en el loop: {e}")
            break

if __name__ == "__main__":
    run_clock()
