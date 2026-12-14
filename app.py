import streamlit as st
import math

st.set_page_config(page_title="DP FLOW CONVERTER", page_icon="💧", layout="centered")

st.title("💧 DP FLOW CONVERTER")
st.caption("André Mavil Njikeu - Calibration & Débit DP")

# --- ONGLETS ---
tab1, tab2 = st.tabs(["📊 Débit DP", "🔄 Convertisseur Pression"])

# ================= TAB 1 : DEBIT DP =================
with tab1:
    st.subheader("Calcul de Débit par Pression Différentielle")
    st.write("Formule : **Débit = K x √(DP)**")

    col1, col2 = st.columns(2)
    with col1:
        dp_max = st.number_input("DP Max (mbar)", value=500.0, min_value=1.0)
        k_factor = st.number_input("K-Facteur", value=120.0)
    with col2:
        dp_mesure = st.number_input("DP Mesurée (mbar)", value=125.0, min_value=0.0)
        unite = st.selectbox("Unité Débit", ["m³/h", "L/s", "kg/h", "T/h"])

    if dp_mesure > dp_max:
        st.warning("⚠️ Attention : DP mesurée > DP Max ! Transmetteur saturé.")
    
    debit = k_factor * math.sqrt(dp_mesure) if dp_mesure >= 0 else 0
    debit_max = k_factor * math.sqrt(dp_max)
    sortie_ma = 4 + (dp_mesure / dp_max * 16) if dp_max > 0 else 4

    st.markdown("---")
    c1, c2, c3 = st.columns(3)
    c1.metric("DÉBIT", f"{debit:.2f} {unite}")
    c2.metric("DÉBIT MAX", f"{debit_max:.2f} {unite}")
    c3.metric("SORTIE", f"{sortie_ma:.2f} mA")

    st.progress(min(dp_mesure / dp_max, 1.0))
    st.info(f"À {dp_mesure} mbar, tu dois lire {sortie_ma:.2f} mA sur ton multimètre.")

# ================= TAB 2 : CONVERTISSEUR =================
with tab2:
    st.subheader("Convertisseur mbar / bar / kPa / psi / mmH2O")
    st.write("Tape une valeur dans n'importe quelle case, les autres se calculent.")

    # On part d'une valeur en mbar comme base
    valeur_mbar = st.number_input("Entre ta valeur en **mbar**", value=500.0, help="Exemple : 500 mbar = DP Max de ton installation")

    # Conversions
    # 1 mbar = 0.001 bar = 0.1 kPa = 0.0145038 psi = 10.1972 mmH2O
    en_bar = valeur_mbar / 1000
    en_kpa = valeur_mbar / 10
    en_psi = valeur_mbar * 0.0145038
    en_mmh2o = valeur_mbar * 10.1972
    en_pa = valeur_mbar * 100

    st.markdown("---")
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("mbar", f"{valeur_mbar:.2f} mbar")
        st.metric("bar", f"{en_bar:.4f} bar")
        st.metric("kPa", f"{en_kpa:.2f} kPa")
    with col_b:
        st.metric("Pa", f"{en_pa:.0f} Pa")
        st.metric("psi", f"{en_psi:.4f} psi")
        st.metric("mmH2O", f"{en_mmh2o:.1f} mmH2O")

    st.success(f"✅ **500 mbar = 0,5 bar = 50 kPa = 7,25 psi** - C'est ton DP Max !")

    st.markdown("### Tableau Rapide")
    st.table({
        "DP (mbar)": [0, 125, 250, 500],
        "bar": [0, 0.125, 0.25, 0.5],
        "kPa": [0, 12.5, 25, 50],
        "psi": [0, 1.81, 3.63, 7.25]
    })

st.markdown("---")
st.caption("Fait avec ❤️ pour les instrumentistes")
