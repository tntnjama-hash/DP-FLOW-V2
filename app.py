import streamlit as st
import pandas as pd
import io
import math
from datetime import datetime

st.set_page_config(page_title="DP Flow Converter", page_icon="💧", layout="centered")

# --- LOGO + NOM PRO ---
st.markdown("""
<div style='text-align:center; padding:10px 0;'>
    <div style='font-size:42px;'>💧</div>
    <h1 style='margin:0; color:#0F4C81;'>DP FLOW CONVERTER</h1>
    <p style='color:#666; margin:4px 0;'>Mesure de débit par pression différentielle</p>
    <p style='color:#888; font-size:13px;'>Douala - Cameroun | Instrumentation & Régulation</p>
</div>
<hr>
""", unsafe_allow_html=True)

# --- SAUVEGARDE ---
if "historique" not in st.session_state:
    st.session_state.historique = []

# --- PARAMETRES ---
st.subheader("⚙️ Paramètres transmetteur")
col1, col2 = st.columns(2)
with col1:
    dp_max = st.number_input("DP Max (mbar)", min_value=0.1, value=500.0, step=10.0)
with col2:
    k_factor = st.number_input("K-factor", min_value=0.0, value=120.0, step=1.0)

mode = st.selectbox("Choisis le mode", [
    "Mode 1 : DP mesuré -> Débit + mA",
    "Mode 2 : Débit souhaité -> DP + mA",
    "Mode 3 : Relevés multiples + Export Excel"
])

def calc_from_dp(dp):
    debit = k_factor * math.sqrt(max(dp,0)) if dp_max>0 else 0
    ma = 4 + 16 * (math.sqrt(max(dp,0)/dp_max)) if dp_max>0 else 4
    return debit, ma

def calc_from_debit(debit):
    dp = (debit/k_factor)**2 if k_factor!=0 else 0
    ma = 4 + 16 * (debit/(k_factor*math.sqrt(dp_max))) if k_factor!=0 and dp_max>0 else 4
    return dp, ma

# --- MODE 1 ---
if mode.startswith("Mode 1"):
    st.subheader("📏 Mode 1 : DP -> Débit")
    dp_mesure = st.number_input("DP mesuré (mbar)", min_value=0.0, value=125.0, step=5.0)
    if st.button("Calculer", type="primary", use_container_width=True):
        debit, ma = calc_from_dp(dp_mesure)
        st.success(f"Débit : {debit:.2f}  |  Sortie : {ma:.2f} mA")
        st.session_state.historique.append({
            "Date": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "Mode": "Mode 1",
            "DP (mbar)": dp_mesure,
            "Débit": round(debit,2),
            "mA": round(ma,2)
        })

# --- MODE 2 ---
elif mode.startswith("Mode 2"):
    st.subheader("🎯 Mode 2 : Débit -> DP")
    debit_souhaite = st.number_input("Débit souhaité", min_value=0.0, value=1341.64, step=10.0)
    if st.button("Calculer", type="primary", use_container_width=True):
        dp, ma = calc_from_debit(debit_souhaite)
        st.success(f"DP nécessaire : {dp:.2f} mbar  |  Sortie : {ma:.2f} mA")
        st.session_state.historique.append({
            "Date": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "Mode": "Mode 2",
            "DP (mbar)": round(dp,2),
            "Débit": debit_souhaite,
            "mA": round(ma,2)
        })

# --- MODE 3 ---
else:
    st.subheader("📋 Mode 3 : Relevés terrain")
    nom_site = st.text_input("Nom du site / Équipement", value="Ex: Pompe P-101")
    dp_mesure = st.number_input("DP mesuré (mbar)", min_value=0.0, value=125.0, step=5.0)
    if st.button("➕ Ajouter ce relevé", type="primary", use_container_width=True):
        debit, ma = calc_from_dp(dp_mesure)
        st.session_state.historique.append({
            "Date": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "Site": nom_site,
            "Mode": "Mode 3",
            "DP (mbar)": dp_mesure,
            "Débit": round(debit,2),
            "mA": round(ma,2)
        })
        st.success(f"Ajouté ! Débit {debit:.2f} - {ma:.2f} mA")

# --- HISTORIQUE + EXPORT EXCEL ---
if st.session_state.historique:
    st.subheader("🗂️ Historique des relevés")
    df = pd.DataFrame(st.session_state.historique)
    st.dataframe(df, use_container_width=True)

    # Export Excel
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Releves_DP_Flow")
    output.seek(0)
    st.download_button(
        label="📥 Télécharger l'export Excel",
        data=output,
        file_name=f"releves_dp_flow_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        type="primary",
        use_container_width=True
    )
    if st.button("🗑️ Vider l'historique"):
        st.session_state.historique = []
        st.rerun()

st.caption("DP Flow Converter - Développé pour le terrain")
