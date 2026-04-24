import streamlit as st
import requests
import time

# --- CONFIGURACIÓN ---
API_KEY = "03ac75ad8e2c4cd7926d97fd1b6c1a32"
URL = "https://api.football-data.org/v4/matches"
HEADERS = {"X-Auth-Token": API_KEY}

st.set_page_config(page_title="Resultados Al Minuto", layout="wide")

# --- DISEÑO (Estilo Promiedos) ---
st.markdown("""
    <style>
    .stApp { background-color: #113311 !important; }
    .promiedos-container { max-width: 800px; margin: 0 auto; }
    .comp-header { 
        background-color: #000; color: #fff; padding: 10px; 
        font-weight: bold; border-radius: 5px 5px 0 0; margin-top: 15px;
    }
    .partido-row {
        background-color: #1a1a1a; color: #fff; display: flex;
        align-items: center; padding: 10px; border: 1px solid #333;
    }
    .marcador-neon { 
        color: #00ff00; font-weight: bold; font-size: 20px; 
        width: 60px; text-align: center; font-family: monospace;
    }
    .equipo { width: 40%; text-align: center; }
    .escudo { width: 25px; vertical-align: middle; margin: 0 5px; }
    </style>
    """, unsafe_allow_html=True)

st.title("⚽ Resultados Al Minuto")

def traer_data():
    try:
        r = requests.get(URL, headers=HEADERS)
        return r.json().get('matches', []) if r.status_code == 200 else []
    except:
        return []

placeholder = st.empty()

while True:
    partidos = traer_data()
    html = '<div class="promiedos-container">'
    
    if not partidos:
        html += '<h3 style="color:white; text-align:center;">Cargando partidos...</h3>'
    else:
        for m in partidos:
            comp = m['competition']['name']
            home = m['homeTeam']['shortName']
            away = m['awayTeam']['shortName']
            escudo_l = m['homeTeam'].get('crest', '')
            escudo_v = m['awayTeam'].get('crest', '')
            score = m.get('score', {}).get('fullTime', {})
            gl = score.get('home', 0) if score.get('home') is not None else 0
            gv = score.get('away', 0) if score.get('away') is not None else 0
            
            html += f'''
            <div class="comp-header">🏆 {comp.upper()}</div>
            <div class="partido-row">
                <div style="width:15%; color:#aaa;">{m['status']}</div>
                <div class="equipo">{home} <img src="{escudo_l}" class="escudo"></div>
                <div class="marcador-neon">{gl} - {gv}</div>
                <div class="equipo"><img src="{escudo_v}" class="escudo"> {away}</div>
            </div>
            '''
    
    html += '</div>'
    placeholder.markdown(html, unsafe_allow_html=True)
    time.sleep(60)