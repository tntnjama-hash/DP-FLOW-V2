import streamlit as st
import math
import pandas as pd
import numpy as np
from datetime import datetime
import io

st.set_page_config(page_title="DP FLOW CONVERTER PRO", page_icon="💧", layout="centered")

# --- MODE CLAIR / SOMBRE ---
mode_clair = st.toggle("☀️ Mode Clair / 🌙 Mode Sombre", value=False)
if mode_clair:
    bg, card = "#FFFFFF", "#F0F2F6"
else:
    bg, card = "#0E1117", "#1E2530"

st.markdown(f"""
<style>
    .stApp {{background-color:{bg}}}
    .ok-box {{background-color:#d4edda; padding:15px; border-radius:10px; color:#155724; font-weight:bold; text-align:center}}
    .bad-box {{background-color:#f8d7da; padding:15px; border-radius:10px; color:#721c24; font-weight:bold; text-align:center}}
</style>
""", unsafe_allow_html=True)

st.title("💧 DP FLOW CONVERTER PRO V5")
st.caption("André Mavil Njikeu - Calibration DP | PDF + Excel + Historique")

if "historique" not in st.session_state:
    st.session_state.historique = []

# --- INFOS GENERALES (pour PDF et Excel) ---
st.subheader("Infos Générales")
c0, c1, c2 = st.columns(3)
with c0:
    technicien = st.text_input("Technicien", value="André Mavil Njikeu")
with c1:
    tag = st.text_input("TAG", value="FT-1001")
with c2:
    unite = st.selectbox("Unité Débit", ["m³/h", "L/s", "kg/h", "T/h"])

tab1, tab2, tab3 = st.tabs(["📊 Calibration", "🔄 Convertisseur", "📈 Courbe & Historique"])

# ================= TAB 1 =================
with tab1:
    st.subheader("1. Installation")
    col1, col2 = st.columns(2)
    with col1:
        dp_max = st.number_input("DP Max (mbar)", value=500.0)
    with col2:
        debit_max = st.number_input("Débit Max", value=2683.28)

    k = debit_max / math.sqrt(dp_max) if dp_max > 0 else 0
    st.info(f"ℹ️ K-Facteur auto : **{k:.2f}** | Formule : Débit = K x √(DP)")

    st.markdown("---")
    st.subheader("2. Test Terrain")
    a, b = st.columns(2)
    with a:
        dp_mesure = st.number_input("DP Appliquée (mbar)", value=125.0)
    with b:
        ma_lu = st.number_input("Courant LU (mA)", value=8.00, min_value=0.0, max_value=25.0)

    debit_theo = k * math.sqrt(dp_mesure) if dp_mesure >= 0 else 0
    ma_theo = 4 + (dp_mesure / dp_max * 16) if dp_max > 0 else 4
    erreur = ma_lu - ma_theo
    erreur_pct = erreur / 16 * 100
    statut = "BON" if abs(erreur_pct) <= 0.5 else ("A SURVEILLER" if abs(erreur_pct) <= 1.0 else "A RE-ETALONNER")

    m1, m2, m3 = st.columns(3)
    m1.metric("DÉBIT THÉORIQUE", f"{debit_theo:.2f} {unite}")
    m2.metric("mA THÉORIQUE", f"{ma_theo:.2f} mA")
    m3.metric("mA LU", f"{ma_lu:.2f} mA")
    st.progress(min(dp_mesure / dp_max, 1.0))

    if abs(erreur_pct) <= 0.5:
        st.markdown(f'<div class="ok-box">✅ BON - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA)</div>', unsafe_allow_html=True)
    elif abs(erreur_pct) <= 1.0:
        st.warning(f"⚠️ A SURVEILLER - Erreur : {erreur_pct:+.2f}%")
    else:
        st.markdown(f'<div class="bad-box">❌ A RE-ETALONNER - Erreur : {erreur_pct:+.2f}%</div>', unsafe_allow_html=True)

    st.markdown("---")
    if st.button("➕ Ajouter ce test à l'Historique", use_container_width=True):
        st.session_state.historique.append({
            "Heure": datetime.now().strftime("%H:%M:%S"),
            "TAG": tag,
            "DP (mbar)": dp_mesure,
            "Débit": round(debit_theo, 2),
            "mA Théo": round(ma_theo, 2),
            "mA Lu": ma_lu,
            "Erreur %": round(erreur_pct, 2),
            "Statut": statut
        })
        st.success("✅ Test ajouté ! Va voir l'onglet Historique.")

    st.markdown("---")
    st.subheader("📄 Rapport PDF")
    if st.session_state.historique:
        from fpdf import FPDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 16)
        pdf.cell(0, 10, "RAPPORT DE CALIBRATION - DP FLOW", new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.set_font("Arial", "", 11)
        pdf.cell(0, 8, f"Technicien : {technicien}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, f"TAG : {tag}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, f"Date : {datetime.now().strftime('%d/%m/%Y %H:%M')}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, f"DP Max {dp_max} mbar | Debit Max {debit_max} {unite} | K = {k:.2f}", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(5)
        pdf.set_font("Arial", "B", 9)
        pdf.cell(22, 8, "Heure", border=1)
        pdf.cell(22, 8, "DP mbar", border=1)
        pdf.cell(28, 8, "Debit", border=1)
        pdf.cell(22, 8, "mA Theo", border=1)
        pdf.cell(22, 8, "mA Lu", border=1)
        pdf.cell(22, 8, "Erreur %", border=1)
        pdf.cell(32, 8, "Statut", border=1, new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Arial", "", 9)
        for _, r in pd.DataFrame(st.session_state.historique).iterrows():
            pdf.cell(22, 8, str(r['Heure']), border=1)
            pdf.cell(22, 8, str(r['DP (mbar)']), border=1)
            pdf.cell(28, 8, str(r['Débit']), border=1)
            pdf.cell(22, 8, str(r['mA Théo']), border=1)
            pdf.cell(22, 8, str(r['mA Lu']), border=1)
            pdf.cell(22, 8, str(r['Erreur %']), border=1)
            pdf.cell(32, 8, str(r['Statut']), border=1, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(10)
        pdf.set_font("Arial", "I", 11)
        pdf.cell(0, 8, f"Conclusion : {len(st.session_state.historique)} points testes.", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, f"Signe : {technicien}", new_x="LMARGIN", new_y="NEXT")
        pdf_bytes = bytes(pdf.output())
        st.download_button("📥 Télécharger le Rapport PDF", data=pdf_bytes, file_name=f"Rapport_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf", mime="application/pdf", use_container_width=True)
    else:
        st.info("Ajoute d'abord 1 test à l'historique pour générer le PDF.")

# ================= TAB 2 =================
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
    st.success(f"✅ {mbar} mbar = {mbar/1000} bar = {mbar/10} kPa = {mbar*0.0145038:.2f} psi")

# ================= TAB 3 =================
with tab3:
    st.subheader("Courbe DP -> Débit")
    dps = np.linspace(0, dp_max, 11)
    debits = [k * math.sqrt(d) for d in dps]
    df_courbe = pd.DataFrame({"DP": dps.round(1), "Débit": np.round(debits, 2)})
    st.line_chart(df_courbe.set_index("DP"))
    st.dataframe(df_courbe, use_container_width=True)

    st.markdown("---")
    st.subheader(f"📋 Historique ({len(st.session_state.historique)} tests)")
    if st.session_state.historique:
        df_h = pd.DataFrame(st.session_state.historique)
        st.dataframe(df_h, use_container_width=True)
        # VRAI EXCEL
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df_h.to_excel(writer, index=False, sheet_name="Calibration")
            infos = pd.DataFrame({"Info": ["Technicien", "TAG", "DP Max", "Débit Max", "K", "Date"], "Valeur": [technicien, tag, dp_max, debit_max, round(k, 2), datetime.now().strftime("%d/%m/%Y %H:%M")]})
            infos.to_excel(writer, index=False, sheet_name="Infos")
        st.download_button("📥 Télécharger Fichier Excel (.xlsx)", data=buffer.getvalue(), file_name=f"Historique_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
        if st.button("🗑️ Effacer Historique", use_container_width=True):
            st.session_state.historique = []
            st.rerun()
    else:
        st.info("Aucun test. Fais un test dans l'onglet Calibration et clique sur 'Ajouter'.")

st.markdown("---")
st.caption("V5 - André Mavil Njikeu | Fait pour les instrumentistes")
