import streamlit as st
import base64
import os

# --- 1. CONFIGURAÇÃO INICIAL ---
st.set_page_config(
    page_title="Chop & Cheese Co.",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- 2. CARREGAMENTO DE IMAGENS ---
def get_base64_of_bin_file(bin_file):
    try:
        with open(bin_file, 'rb') as f:
            data = f.read()
        return base64.b64encode(data).decode()
    except FileNotFoundError:
        return ""

img_ny_path = os.path.join('static', 'ny.jpg')
img_sp_path = os.path.join('static', 'sp.jpg')
img_menu1_path = os.path.join('static', 'menu_comida.jpg')
img_menu2_path = os.path.join('static', 'menu_bebida.jpg')

ny_b64 = get_base64_of_bin_file(img_ny_path)
sp_b64 = get_base64_of_bin_file(img_sp_path)

# --- 3. CSS "BLINDADO" ---
st.markdown(f"""
<style>
    /* Zera margens do Streamlit */
    .block-container {{ padding: 0 !important; max-width: 100%; }}
    header, footer, #MainMenu {{ visibility: hidden; }}

    /* CAMADA 1: FOTOS DAS CIDADES (No Container Principal) */
    [data-testid="stAppViewContainer"] {{
        background-color: #ffffff;
        background-image: url("data:image/jpg;base64,{ny_b64}"), url("data:image/jpg;base64,{sp_b64}");
        background-position: left center, right center;
        background-repeat: no-repeat;
        background-size: 50% 100%; /* Divide a tela: NY na esq, SP na dir */
        background-attachment: fixed;
    }}

    /* CAMADA 2: O XADREZ (Overlay usando pseudo-elemento) */
    [data-testid="stAppViewContainer"]::before {{
        content: "";
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        z-index: 0; /* Fica acima das fotos */
        pointer-events: none;
        
        /* MÁGICA DO XADREZ AZUL E BRANCO TRANSLÚCIDO */
        background-image:
            conic-gradient(
                #1a237e 90deg,                  /* AZUL SÓLIDO */
                rgba(255, 255, 255, 0.4) 90deg 180deg,  /* BRANCO 40% TRANSPARENTE */
                #1a237e 180deg 270deg,          /* AZUL SÓLIDO */
                rgba(255, 255, 255, 0.4) 270deg /* BRANCO 40% TRANSPARENTE */
            );
        background-size: 50px 50px;
        
        /* Filtro para deixar as fotos de fundo em Preto e Branco */
        backdrop-filter: grayscale(100%);
    }}

    /* HEADER */
    .custom-header {{
        position: relative;
        z-index: 100; /* Garante que fique MUITO acima do fundo */
        background-color: white;
        background-image: conic-gradient(#1a237e 90deg, #fff 90deg 180deg, #1a237e 180deg 270deg, #fff 270deg);
        background-size: 40px 40px;
        padding: 3rem 1rem;
        text-align: center;
        border-bottom: 8px solid #1a237e;
        box-shadow: 0 4px 20px rgba(0,0,0,0.6);
    }}
    
    .title-box {{
        font-family: 'Arial Black', sans-serif;
        font-size: 3rem;
        color: black;
        background: rgba(255,255,255,0.95);
        padding: 15px 40px;
        border: 5px solid black;
        border-radius: 4px;
        box-shadow: 8px 8px 0px rgba(0,0,0,0.8);
        display: inline-block;
    }}
    
    .subtitle-box {{
        background: #1a237e;
        color: white;
        padding: 10px 30px;
        font-weight: bold;
        font-family: 'Arial', sans-serif;
        border: 3px solid white;
        box-shadow: 5px 5px 0px black;
        display: table;
        margin: 15px auto 0 auto;
        text-transform: uppercase;
        font-size: 1.1rem;
    }}

    /* CONTAINER DO CARDÁPIO (CENTRAL) */
    .menu-container {{
        position: relative;
        z-index: 100; /* Fica acima do fundo */
        max-width: 800px;
        margin: 0 auto;
        background: white; /* Importante ser sólido */
        box-shadow: 0 0 50px rgba(0,0,0,0.8);
        border-left: 5px solid #1a237e;
        border-right: 5px solid #1a237e;
    }}
    
    /* RODAPÉ */
    .custom-footer {{
        position: relative;
        z-index: 100;
        background-color: #111;
        color: white;
        text-align: center;
        padding: 50px 20px;
        border-top: 5px solid #1a237e;
        max-width: 800px;
        margin: 0 auto;
    }}
    
    .btn-link {{
        display: block;
        width: 100%;
        max-width: 400px;
        padding: 18px;
        margin: 15px auto;
        text-align: center;
        text-decoration: none;
        color: white !important;
        font-weight: 900;
        font-size: 1.1rem;
        font-family: 'Arial', sans-serif;
        text-transform: uppercase;
        border-radius: 8px;
        border: 2px solid white;
    }}
    .btn-zap {{ background-color: #25D366; box-shadow: 0 5px 0 #128C7E; }}
    .btn-food {{ background-color: #e53935; box-shadow: 0 5px 0 #b71c1c; }}
    .btn-zap:hover, .btn-food:hover {{ transform: translateY(2px); box-shadow: 0 2px 0; }}

    /* MOBILE: Simplifica para não ficar pesado */
    @media (max-width: 600px) {{
        [data-testid="stAppViewContainer"] {{ background-image: none; background-color: #f4f4f4; }}
        [data-testid="stAppViewContainer"]::before {{ display: none; }}
        .menu-container {{ border: none; box-shadow: none; }}
        .title-box {{ font-size: 1.8rem; padding: 10px 20px; }}
    }}
</style>
""", unsafe_allow_html=True)

# --- 4. ESTRUTURA ---

# HEADER
st.markdown("""
<div class="custom-header">
    <div class="title-box">CHOP & CHEESE CO.</div>
    <div class="subtitle-box">Sandwich & Beer • New York Style</div>
</div>
""", unsafe_allow_html=True)

# LAYOUT CENTRAL
c1, c2, c3 = st.columns([1, 6, 1])

with c2:
    st.markdown('<div class="menu-container">', unsafe_allow_html=True)
    
    try:
        st.image(img_menu1_path, use_container_width=True)
        st.image(img_menu2_path, use_container_width=True)
    except:
        st.error("⚠️ Erro: Imagens não encontradas na pasta static.")
        
    st.markdown('</div>', unsafe_allow_html=True)

    # RODAPÉ
    st.markdown("""
    <div class="custom-footer">
        <p style="font-size: 1.2rem;">📍 São Paulo - SP</p>
        <br>
        <a href="https://wa.me/5511998798357?text=Ol%C3%A1%2C%20vi%20o%20card%C3%A1pio%20digital%20e%20gostaria%20de%20fazer%20um%20pedido%21" target="_blank" class="btn-link btn-zap">
            FAZER PEDIDO NO WHATSAPP
        </a>
        <a href="#" class="btn-link btn-food">
            PEDIR NO IFOOD / 99 FOOD
        </a>
        <br><br>
        <p style="color: #FFD700; font-weight: bold; font-size: 1.2rem; letter-spacing: 1px;">@OFICIALCHOPCHEESE.SP</p>
    </div>
    """, unsafe_allow_html=True)