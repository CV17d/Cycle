import streamlit as st

def get_styles(theme="Oscuro", material="Acero"):
    if theme == "Oscuro":
        bg_color = "radial-gradient(circle at center, #1e1e2e 0%, #11111b 100%)"
        text_color = "#cdd6f4"
        accent_color = "#89b4fa"
        subtitle_color = "#a6adc8"
        card_bg = "rgba(49, 50, 68, 0.4)"
    else:
        bg_color = "linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%)"
        text_color = "#1e293b"
        accent_color = "#2563eb"
        subtitle_color = "#64748b"
        card_bg = "rgba(255, 255, 255, 0.8)"
    
    # Material-specific accent adjustments
    if material == "Oro":
        accent_color = "#f9e2af" # Yellow/Gold
    elif material == "Carbono":
        accent_color = "#fab387" # Peach/Orange
        
    # Sidebar specific colors for legibility
    side_text = "#cad3f5" if theme == "Oscuro" else "#0f172a"
    side_label = "#8aadf4" if theme == "Oscuro" else "#2563eb"
    btn_bg = accent_color
    btn_text = "#11111b" if theme == "Oscuro" else "#ffffff"

    return f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Inter:wght@400;600&display=swap');

    .stApp {{
        background: {bg_color};
        color: {text_color};
        font-family: 'Inter', sans-serif;
    }}
    
    /* Sidebar Styling - Maximum Impact */
    [data-testid="stSidebar"] {{
        background-color: {card_bg};
        width: 450px !important;
    }}
    [data-testid="stSidebar"] .stMarkdown p, [data-testid="stSidebar"] label, [data-testid="stSidebar"] .stSelectbox p, [data-testid="stSidebar"] .stMultiSelect p, [data-testid="stSidebar"] .stSelectbox div div {{
        font-size: 1.7rem !important;
        font-weight: 700 !important;
        color: {side_text} !important;
        line-height: 1.4 !important;
    }}
    [data-testid="stSidebar"] .stSubheader h2 {{
        font-size: 2rem !important;
        font-weight: 800 !important;
        color: {side_label} !important;
        text-transform: uppercase;
        letter-spacing: 3px;
        margin-top: 30px !important;
    }}
    [data-testid="stSidebar"] .stRadio div, [data-testid="stSidebar"] .stCheckbox label p {{
        font-size: 1.4rem !important;
        font-weight: 600 !important;
        color: {side_text} !important;
    }}
    [data-testid="stSidebar"] button {{
        font-size: 1.4rem !important;
        padding: 20px 40px !important;
        width: 100% !important;
        font-weight: 800 !important;
        background-color: {btn_bg} !important;
        color: {btn_text} !important;
        border-radius: 15px !important;
        border: none !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 10px 20px rgba(0,0,0,0.2) !important;
        text-transform: uppercase !important;
    }}
    [data-testid="stSidebar"] button:hover {{
        transform: translateY(-3px) !important;
        box-shadow: 0 15px 30px rgba(0,0,0,0.3) !important;
        opacity: 0.9 !important;
    }}
    
    /* Toggle & Warning Styling */
    div[data-testid="stToggle"] > label > div[data-testid="stWidgetLabel"] p {{
        font-size: 1.5rem !important;
        font-weight: 700 !important;
    }}
    div[data-testid="stToggle"] div[role="switch"][aria-checked="true"] {{
        background-color: {accent_color} !important;
    }}
    [data-testid="stSidebar"] .stAlert p {{
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        color: {side_text} !important;
    }}
    
    .title-text {{
        text-align: center;
        color: {accent_color};
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        font-size: 3.5rem;
        margin-top: -40px;
        letter-spacing: -1px;
        text-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }}
    .subtitle-text {{
        text-align: center;
        color: {subtitle_color};
        font-family: 'Inter', sans-serif;
        font-size: 1.1rem;
        margin-bottom: 2.5rem;
        opacity: 0.8;
    }}
    .clock-container {{
        display: flex;
        justify-content: center;
        align-items: center;
        filter: drop-shadow(0 30px 50px rgba(0,0,0,0.4));
    }}
    .info-card {{
        background: {card_bg};
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 30px 40px;
        border: 1px solid rgba(255,255,255,0.1);
        margin-top: 20px;
        width: 100%;
    }}
    </style>
    """

def generate_clock_svg(h_angle, m_angle, s_angle, theme="Oscuro", crown_out=False, material="Acero", chrono_angle=0):
    # Base Colors based on Theme
    if theme == "Oscuro":
        face_start, face_end = "#24273a", "#181926"
        bezel_light, bezel_dark = "#494d64", "#24273a"
        text_color = "#cad3f5"
        hour_hand, min_hand, sec_hand = "#8aadf4", "#cad3f5", "#ed8796"
        tick_major, tick_minor = "#f4dbd6", "#494d64"
    else:
        face_start, face_end = "#ffffff", "#f1f5f9"
        bezel_light, bezel_dark = "#cbd5e1", "#94a3b8"
        text_color = "#0f172a"
        hour_hand, min_hand, sec_hand = "#2563eb", "#64748b", "#ef4444"
        tick_major, tick_minor = "#94a3b8", "#e2e8f0"

    # Material Overrides
    pattern_overlay = ""
    if material == "Oro":
        bezel_light, bezel_dark = "#f9e2af", "#df8e1d" # Gold / Deep Bronze
        face_start = "#313244" if theme == "Oscuro" else "#f9e2af"
    elif material == "Plata":
        bezel_light, bezel_dark = "#cad3f5", "#5b6078" # Silver/Steel
    elif material == "Carbono":
        bezel_light, bezel_dark = "#313244", "#11111b" # Dark Carbon
        face_start = "#1e1e2e"
        pattern_overlay = '''
            <pattern id="carbonPattern" x="0" y="0" width="10" height="10" patternUnits="userSpaceOnUse">
                <rect width="10" height="10" fill="#11111b"/>
                <path d="M0 0L10 10M10 0L0 10" stroke="#313244" stroke-width="1" opacity="0.5"/>
            </pattern>
        '''

    crown_x = 398 if crown_out else 390

    svg = f'''
    <svg viewBox="0 0 440 400" width="100%" style="max-width: 650px; height: auto;" xmlns="http://www.w3.org/2000/svg">
        <defs>
            {pattern_overlay}
            <filter id="handShadow" x="-20%" y="-20%" width="140%" height="140%">
                <feGaussianBlur in="SourceAlpha" stdDeviation="2" />
                <feOffset dx="2" dy="2" result="offsetblur" />
                <feComponentTransfer><feFuncA type="linear" slope="0.5" /></feComponentTransfer>
                <feMerge><feMergeNode /><feMergeNode in="SourceGraphic" /></feMerge>
            </filter>
            <filter id="bezelGlow" x="-10%" y="-10%" width="120%" height="120%">
                <feGaussianBlur in="SourceGraphic" stdDeviation="1" />
            </filter>
            <linearGradient id="bezelGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:{bezel_light}" />
                <stop offset="50%" style="stop-color:{bezel_dark}" />
                <stop offset="100%" style="stop-color:{bezel_light}" />
            </linearGradient>
            <radialGradient id="faceGradient" cx="50%" cy="50%" r="50%">
                <stop offset="0%" style="stop-color:{face_start}" />
                <stop offset="100%" style="stop-color:{face_end}" />
            </radialGradient>
            <linearGradient id="glassReflection" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:white; stop-opacity:0.1" />
                <stop offset="45%" style="stop-color:white; stop-opacity:0.02" />
                <stop offset="50%" style="stop-color:white; stop-opacity:0" />
                <stop offset="100%" style="stop-color:white; stop-opacity:0.05" />
            </linearGradient>
        </defs>
        
        <!-- Crown Stem -->
        <rect x="380" y="195" width="20" height="10" fill="{bezel_dark}" />
        
        <!-- Crown -->
        <rect x="{crown_x}" y="180" width="18" height="40" rx="4" fill="url(#bezelGradient)" stroke="{bezel_dark}" stroke-width="1" />
        <path d="M {crown_x+4} 185 V 215 M {crown_x+8} 185 V 215 M {crown_x+12} 185 V 215" stroke="{bezel_dark}" stroke-width="1" opacity="0.5"/>

        <!-- Case / Outer Bezel -->
        <circle cx="200" cy="200" r="198" fill="url(#bezelGradient)" stroke="{bezel_dark}" stroke-width="2" />
        <circle cx="200" cy="200" r="192" fill="none" stroke="{bezel_light}" stroke-width="1" opacity="0.5"/>
        
        <!-- Dial / Face -->
        <circle cx="200" cy="200" r="185" fill="{ 'url(#carbonPattern)' if material == 'Carbono' else 'url(#faceGradient)' }" stroke="{bezel_dark}" stroke-width="4" />
        
        <!-- Chapter Ring -->
        <circle cx="200" cy="200" r="180" fill="none" stroke="{tick_minor}" stroke-width="1" opacity="0.2"/>
        
        <!-- Tick Marks -->
        {''.join([f'<line x1="200" y1="20" x2="200" y2="45" transform="rotate({i*30} 200 200)" stroke="{tick_major}" stroke-width="5" stroke-linecap="butt"/>' for i in range(12)])}
        {''.join([f'<line x1="200" y1="20" x2="200" y2="35" transform="rotate({i*6} 200 200)" stroke="{tick_minor}" stroke-width="1.5" opacity="0.6"/>' for i in range(60) if i%5 != 0])}

        <!-- Brand Logo / Identity -->
        <g opacity="0.9">
            <!-- Minimalist Cycle Icon -->
            <circle cx="200" cy="118" r="7" fill="none" stroke="{text_color}" stroke-width="1.2" opacity="0.4"/>
            <path d="M 197 118 A 3 3 0 1 1 203 118" fill="none" stroke="{text_color}" stroke-width="1.2" stroke-linecap="round"/>
            
            <!-- Professional Brand Text -->
            <text x="200" y="142" font-family="Outfit" font-size="20" font-weight="700" fill="{text_color}" text-anchor="middle" letter-spacing="8">CYCLE</text>
            <text x="200" y="154" font-family="Outfit" font-size="7" font-weight="600" fill="{text_color}" text-anchor="middle" letter-spacing="4" opacity="0.5">PREMIUM EDITION</text>
        </g>

        <!-- Numbers -->
        <g font-family="Outfit, Arial" font-size="32" font-weight="700" fill="{text_color}" text-anchor="middle" dominant-baseline="central">
            <text x="200" y="80">12</text>
            <text x="320" y="200">3</text>
            <text x="200" y="320">6</text>
            <text x="80" y="200">9</text>
        </g>

        <!-- Hand Group for shadow -->
        <g filter="url(#handShadow)">
            <!-- Hour Hand -->
            <path d="M 200 215 L 194 200 L 200 110 L 206 200 Z" transform="rotate({h_angle} 200 200)" fill="{hour_hand}" stroke="{bezel_dark}" stroke-width="1" />
            <rect x="198" y="140" width="4" height="40" transform="rotate({h_angle} 200 200)" fill="white" opacity="0.3" rx="1" />
            
            <!-- Minute Hand -->
            <path d="M 200 220 L 196 200 L 200 60 L 204 200 Z" transform="rotate({m_angle} 200 200)" fill="{min_hand}" stroke="{bezel_dark}" stroke-width="1" />
            <rect x="199" y="80" width="2" height="80" transform="rotate({m_angle} 200 200)" fill="white" opacity="0.3" rx="1" />
            
            <!-- Second Hand -->
            <g transform="rotate({s_angle} 200 200)">
                <line x1="200" y1="230" x2="200" y2="40" stroke="{sec_hand}" stroke-width="2" stroke-linecap="round" />
                <circle cx="200" cy="70" r="4" fill="{sec_hand}" stroke="{bezel_dark}" stroke-width="1" />
            </g>
        </g>
        
        <!-- Center Pin Hub -->
        <circle cx="200" cy="200" r="10" fill="{bezel_dark}" />
        <circle cx="200" cy="200" r="6" fill="{sec_hand}" />
        <circle cx="200" cy="200" r="2" fill="white" opacity="0.5" />

        <!-- EXTRA: Chronograph Sub-dial (at 6 o'clock) -->
        <g transform="translate(200, 280)">
            <circle cx="0" cy="0" r="45" fill="rgba(0,0,0,0.1)" stroke="{tick_minor}" stroke-width="1" />
            <text x="0" y="-50" font-family="Outfit" font-size="8" font-weight="700" fill="{text_color}" text-anchor="middle">CHRONO</text>
            {''.join([f'<line x1="0" y1="-45" x2="0" y2="-40" transform="rotate({i*30} 0 0)" stroke="{tick_major}" stroke-width="2"/>' for i in range(12)])}
            <!-- Chrono Hand -->
            <line x1="0" y1="0" x2="0" y2="-40" transform="rotate({chrono_angle} 0 0)" stroke="{sec_hand}" stroke-width="2" stroke-linecap="round" />
            <circle cx="0" cy="0" r="4" fill="{bezel_dark}" />
        </g>

        <!-- Glass Reflection -->
        <circle cx="200" cy="200" r="185" fill="url(#glassReflection)" pointer-events="none" />
    </svg>
    '''
    return svg

def render_info(tz_name, current_time, theme="Oscuro"):
    if theme == "Oscuro":
        text_color, time_color, accent = "#a6adc8", "#f5c2e7", "#89b4fa"
    else:
        text_color, time_color, accent = "#475569", "#2563eb", "#3b82f6"
        
    st.markdown(f"""
        <div class="info-card">
            <div style='text-align: center;'>
                <p style='font-size: 1.6rem; color: {text_color}; margin: 0 0 15px 0; letter-spacing: 4px;'><b>📍 {tz_name}</b></p>
                <p style='font-size: 4.5rem; color: {time_color}; font-family: "Outfit", sans-serif; font-weight: 700; margin: 0; letter-spacing: 8px;'>{current_time.strftime('%H:%M:%S')}</p>
                <div style='margin-top: 25px; padding-top: 20px; border-top: 1px solid rgba(255,255,255,0.1); font-size: 1.1rem; color: {text_color}; opacity: 0.6; letter-spacing: 4px;'>
                    ESTRUCTURAS DE DATOS | UCC 2026
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)
