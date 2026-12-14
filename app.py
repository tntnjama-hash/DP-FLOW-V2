import streamlit as st
import math
import pandas as pd
import numpy as np

st.set_page_config(page_title="DP FLOW CONVERTER PRO", page_icon="💧", layout="centered")

# --- STYLE PRO ---
st.markdown("""
<style>
    .big-box {background-color:#0B2C4A; padding:20px; border-radius:15px; color:white; text-align:center}
    .ok-box {background-color:#d4edda; padding:15px; border-radius:10px; color:#155724; font-weight:bold; text-align:center}
    .bad-box {background-color:#f8d7da; padding:15px; border-radius:10px; color:#721c24; font-weight:bold; text-align:center}
</style>
""", unsafe_allow_html=True)

st.title("💧 DP FLOW CONVERTER PRO")
st.caption("André Mavil Njikeu - Calibration & Débit DP | Version PRO V3")

tab1, tab2, tab3 = st.tabs(["📊 Débit & Calibration", "🔄 Convertisseur Pression", "📈 Courbe & K"])

# ============ TAB 1 ============
with tab1:
    st.subheader("1. Paramètres de l'installation")
    c1, c2, c3 = st.columns(3)
    with c1:
        dp_max = st.number_input("DP Max (mbar)", value=500.0)
    with c2:
        debit_max = st.number_input("Débit Max", value=2683.28)
    with c3:
        unite = st.selectbox("Unité", ["m³/h", "L/s", "kg/h", "T/h"])
    
    # Calcul auto du K
    k_auto = debit_max / math.sqrt(dp_max) if dp_max > 0 else 0
    st.info(f"ℹ️ K-Facteur calculé automatiquement : **{k_auto:.2f}** | Formule : Débit = K x √(DP)")
    k = k_auto

    st.markdown("---")
    st.subheader("2. Test sur le terrain - Calibration")
    st.write("Tape ce que tu lis VRAIMENT sur ton transmetteur :")
    
    col_a, col_b = st.columns(2)
    with col_a:
        dp_mesure = st.number_input("DP Appliquée (mbar) - avec ta pompe", value=125.0)
    with col_b:
        ma_lu = st.number_input("Courant LU sur le terrain (mA)", value=8.00, min_value=0.0, max_value=25.0)

    # Calculs théoriques
    debit_theo = k * math.sqrt(dp_mesure) if dp_mesure >= 0 else 0
    ma_theo = 4 + (dp_mesure / dp_max * 16) if dp_max > 0 else 4
    erreur = ma_lu - ma_theo
    erreur_pct = (erreur / 16 * 100) if True else 0
    dp_equivalent_ma = ((ma_lu - 4) / 16 * dp_max) if ma_lu >= 4 else 0

    m1, m2, m3 = st.columns(3)
    m1.metric("DÉBIT THÉORIQUE", f"{debit_theo:.2f} {unite}")
    m2.metric("mA THÉORIQUE", f"{ma_theo:.2f} mA")
    m3.metric("mA LU", f"{ma_lu:.2f} mA")

    st.progress(min(dp_mesure / dp_max, 1.0))

    # Verdict
    if abs(erreur_pct) <= 0.5:
        st.markdown(f'<div class="ok-box">✅ TRANSMETTEUR BON - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA) - Tolérance 0,5% respectée</div>', unsafe_allow_html=True)
    elif abs(erreur_pct) <= 1.0:
        st.warning(f"⚠️ ACCEPTABLE MAIS À SURVEILLER - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA)")
    else:
        st.markdown(f'<div class="bad-box">❌ TRANSMETTEUR À RÉ-ÉTALONNER - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA) - Hors tolérance !</div>', unsafe_allow_html=True)
    
    st.caption(f"Si tu lis {ma_lu:.2f} mA, ça correspond à une DP de {dp_equivalent_ma:.1f} mbar.")

# ============ TAB 2 ============
with tab2:
    st.subheader("Convertisseur Pression")
    mbar = st.number_input("Valeur en mbar", value=500.0)
    c1, c2 = st.columns(2)
    with c1:
        st.metric("bar", f"{mbar/1000:.4f} bar")
        st.metric("kPa", f"{mbar/10:.2f} kPa")
        st.metric("Pa", f"{mbar*100:.0f} Pa")
    with c2:
        st.metric("psi", f"{mbar*0.0145038:.3f} psi")
        st.metric("mmH2O", f"{mbar*10.1972:.1f} mmH2O")
        st.metric("inH2O", f"{mbar*0.401463:.2f} inH2O")
    st.success(f"✅ 500 mbar = 0,5 bar = 50 kPa = 7,25 psi")

# ============ TAB 3 ============
with tab3:
    st.subheader("Courbe de Calibration DP -> Débit")
    dps = np.linspace(0, dp_max, 11)
    debits = [k * math.sqrt(d) for d in dps]
    mas = [4 + (d/dp_max*16) for d in dps]
    df = pd.DataFrame({"DP (mbar)": dps.round(1), "Débit": np.round(debits, 2), "Sortie (mA)": np.round(mas, 2)})
    st.line_chart(df.set_index("DP (mbar)"))
    st.dataframe(df, use_container_width=True)
    st.download_button("📥 Télécharger Tableau en CSV", df.to_csv(index=False), "calibration_dp.csv", "text/csv")

st.markdown("---")
st.caption("Fait pour les instrumentistes - André Mavil Njikeu")
