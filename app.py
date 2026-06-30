import streamlit as st

# Configuración de página estilo Dashboard deportivo
st.set_page_config(
    page_title="World Cup Bracket Pro",
    page_icon="🏆",
    layout="wide"
)

# Base de datos limpia con los emojis nativos que funcionan en cualquier servidor de internet
team_database = {
    "Países Bajos": "🇳🇱", "Marruecos": "🇲🇦", "Costa de Marfil": "🇨🇮", "Noruega": "🇳🇴",
    "Francia": "🇫🇷", "Suecia": "🇸🇪", "México": "🇲🇽", "Ecuador": "🇪🇨",
    "Alemania": "🇩🇪", "Paraguay": "🇵🇾", "Inglaterra": "🇬🇧", "RD Congo": "🇨🇩",
    "Bélgica": "🇧🇪", "Senegal": "🇸🇳", "Estados Unidos": "🇺🇸", "Bosnia y Herzegovina": "🇧🇦",
    "España": "🇪🇸", "Austria": "🇦🇹", "Portugal": "🇵🇹", "Croacia": "🇭🇷",
    "Suiza": "🇨🇭", "Argelia": "🇩🇿", "Australia": "🇦🇺", "Egipto": "🇪🇬",
    "Argentina": "🇦🇷", "Cabo Verde": "🇨🇻", "Colombia": "🇨🇴", "Ghana": "🇬🇭",
    "Brasil": "🇧🇷", "Canadá": "🇨🇦", "Sudáfrica": "🇿🇦", "Japón": "🇯🇵", "TBD": "🏳️"
}

# Estructura del torneo corregida sin textos duplicados ni prefijos extras
default_structure = {
    "r32": [
        {"id": "m1", "team1": "Países Bajos", "team2": "Marruecos", "info": "Hoy - 9:00 p.m.", "next": "r16_1", "slot": "team1"},
        {"id": "m2", "team1": "Costa de Marfil", "team2": "Noruega", "info": "Mañana - 1:00 p.m.", "next": "r16_1", "slot": "team2"},
        {"id": "m3", "team1": "Francia", "team2": "Suecia", "info": "Mañana - 5:00 p.m.", "next": "r16_2", "slot": "team1"},
        {"id": "m4", "team1": "México", "team2": "Ecuador", "info": "Mañana - 9:00 p.m.", "next": "r16_2", "slot": "team2"},
        {"id": "m5", "team1": "Alemania", "team2": "Paraguay", "info": "En vivo - 57'", "next": "r16_3", "slot": "team1"},
        {"id": "m6", "team1": "Inglaterra", "team2": "RD Congo", "info": "Mié, 1/7 - 12:00 p.m.", "next": "r16_3", "slot": "team2"},
        {"id": "m7", "team1": "Bélgica", "team2": "Senegal", "info": "Mié, 1/7 - 4:00 p.m.", "next": "r16_4", "slot": "team1"},
        {"id": "m8", "team1": "Estados Unidos", "team2": "Bosnia y Herzegovina", "info": "Mié, 1/7 - 8:00 p.m.", "next": "r16_4", "slot": "team2"},
        {"id": "m9", "team1": "España", "team2": "Austria", "info": "Jue, 2/7 - 3:00 p.m.", "next": "r16_5", "slot": "team1"},
        {"id": "m10", "team1": "Portugal", "team2": "Croacia", "info": "Jue, 2/7 - 7:00 p.m.", "next": "r16_5", "slot": "team2"},
        {"id": "m11", "team1": "Suiza", "team2": "Argelia", "info": "Jue, 2/7 - 11:00 p.m.", "next": "r16_6", "slot": "team1"},
        {"id": "m12", "team1": "Australia", "team2": "Egipto", "info": "Vie, 3/7 - 2:00 p.m.", "next": "r16_6", "slot": "team2"},
        {"id": "m13", "team1": "Argentina", "team2": "Cabo Verde", "info": "Vie, 3/7 - 6:00 p.m.", "next": "r16_7", "slot": "team1"},
        {"id": "m14", "team1": "Colombia", "team2": "Ghana", "info": "Vie, 3/7 - 9:30 p.m.", "next": "r16_8", "slot": "team1"}
    ],
    "r16": {f"r16_{i}": {"team1": "TBD", "team2": "Brasil" if i==7 else "Canadá" if i==8 else "TBD", "info": f"Octavos {i}", "next": f"q{(i+1)//2}", "slot": "team1" if i%2!=0 else "team2"} for i in range(1, 9)},
    "quarters": {f"q{i}": {"team1": "TBD", "team2": "TBD", "info": f"Cuartos {i}", "next": f"s{(i+1)//2}", "slot": "team1" if i%2!=0 else "team2"} for i in range(1, 5)},
    "semis": {f"s{i}": {"team1": "TBD", "team2": "TBD", "info": f"Semifinal {i}", "next": "final_1", "slot": "team1" if i==1 else "team2"} for i in range(1, 3)},
    "final": {"final_1": {"team1": "TBD", "team2": "TBD", "info": "Gran Final", "next": None, "slot": None}}
}

# Inicializar Estado de la App
if "tournament" not in st.session_state:
    st.session_state.tournament = default_structure
if "champion" not in st.session_state:
    st.session_state.champion = None

def propagate_winner(phase, match_id, winner_name):
    for p_key in ["r16", "quarters", "semis", "final"]:
        if phase == "r32":
            match = next((m for m in st.session_state.tournament["r32"] if m["id"] == match_id), None)
        else:
            match = st.session_state.tournament[phase].get(match_id)
            
        if match and match["next"]:
            next_id = match["next"]
            target_slot = match["slot"]
            
            next_phase = "quarters" if "q" in next_id else "semis" if "s" in next_id else "final" if "final" in next_id else "r16"
            
            old_team = st.session_state.tournament[next_phase][next_id][target_slot]
            st.session_state.tournament[next_phase][next_id][target_slot] = winner_name
            
            if old_team != winner_name:
                propagate_winner(next_phase, next_id, "TBD")
            break

# UI - Encabezado
st.title("🏆 World Cup Bracket Pro App")
st.caption("Gestiona tu árbol de predicciones en tiempo real.")

if st.button("🔄 Reiniciar Todo el Torneo"):
    st.session_state.tournament = default_structure
    st.session_state.champion = None
    st.rerun()

# Banner de Campeón
if st.session_state.champion and st.session_state.champion != "TBD":
    st.balloons()
    st.success(f"### 🎉 ¡El Campeón del Mundo según tus predicciones es **{st.session_state.champion}** {team_database.get(st.session_state.champion, '🏳️')}! 🏆")

# Render de Columnas organizadas
col1, col2, col3, col4, col5 = st.columns(5)

# --- COLUMNA 1: R32 ---
with col1:
    st.subheader("Ronda de 32")
    for m in st.session_state.tournament["r32"]:
        with st.container(border=True):
            st.caption(m["info"])
            flag1 = team_database.get(m['team1'], '🏳️')
            flag2 = team_database.get(m['team2'], '🏳️')
            t1 = st.button(f"{flag1} {m['team1']}", key=f"btn_{m['id']}_1", use_container_width=True)
            t2 = st.button(f"{flag2} {m['team2']}", key=f"btn_{m['id']}_2", use_container_width=True)
            if t1: propagate_winner("r32", m["id"], m["team1"]); st.rerun()
            if t2: propagate_winner("r32", m["id"], m["team2"]); st.rerun()

# --- COLUMNA 2: OCTAVOS ---
with col2:
    st.subheader("Octavos")
    for mid, m in st.session_state.tournament["r16"].items():
        with st.container(border=True):
            st.caption(m["info"])
            flag1 = team_database.get(m['team1'], '🏳️')
            flag2 = team_database.get(m['team2'], '🏳️')
            t1 = st.button(f"{flag1} {m['team1']}", key=f"btn_{mid}_1", use_container_width=True)
            t2 = st.button(f"{flag2} {m['team2']}", key=f"btn_{mid}_2", use_container_width=True)
            if t1 and m["team1"] != "TBD": propagate_winner("r16", mid, m["team1"]); st.rerun()
            if t2 and m["team2"] != "TBD": propagate_winner("r16", mid, m["team2"]); st.rerun()

# --- COLUMNA 3: CUARTOS ---
with col3:
    st.subheader("Cuartos")
    for mid, m in st.session_state.tournament["quarters"].items():
        with st.container(border=True):
            st.caption(m["info"])
            flag1 = team_database.get(m['team1'], '🏳️')
            flag2 = team_database.get(m['team2'], '🏳️')
            t1 = st.button(f"{flag1} {m['team1']}", key=f"btn_{mid}_1", use_container_width=True)
            t2 = st.button(f"{flag2} {m['team2']}", key=f"btn_{mid}_2", use_container_width=True)
            if t1 and m["team1"] != "TBD": propagate_winner("quarters", mid, m["team1"]); st.rerun()
            if t2 and m["team2"] != "TBD": propagate_winner("quarters", mid, m["team2"]); st.rerun()

# --- COLUMNA 4: SEMIFINALES ---
with col4:
    st.subheader("Semifinal")
    for mid, m in st.session_state.tournament["semis"].items():
        with st.container(border=True):
            st.caption(m["info"])
            flag1 = team_database.get(m['team1'], '🏳️')
            flag2 = team_database.get(m['team2'], '🏳️')
            t1 = st.button(f"{flag1} {m['team1']}", key=f"btn_{mid}_1", use_container_width=True)
            t2 = st.button(f"{flag2} {m['team2']}", key=f"btn_{mid}_2", use_container_width=True)
            if t1 and m["team1"] != "TBD": propagate_winner("semis", mid, m["team1"]); st.rerun()
            if t2 and m["team2"] != "TBD": propagate_winner("semis", mid, m["team2"]); st.rerun()

# --- COLUMNA 5: FINAL ---
with col5:
    st.subheader("Finalísima")
    m = st.session_state.tournament["final"]["final_1"]
    with st.container(border=True):
        st.caption(m["info"])
        flag1 = team_database.get(m['team1'], '🏳️')
        flag2 = team_database.get(m['team2'], '🏳️')
        t1 = st.button(f"{flag1} {m['team1']}", key="btn_final_1", use_container_width=True)
        t2 = st.button(f"{flag2} {m['team2']}", key="btn_final_2", use_container_width=True)
        if t1 and m["team1"] != "TBD": st.session_state.champion = m["team1"]; st.rerun()
        if t2 and m["team2"] != "TBD": st.session_state.champion = m["team2"]; st.rerun()
