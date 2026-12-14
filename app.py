import streamlit as st
import math
import pandas as pd
import numpy as np
from datetime import datetime
import io

st.set_page_config(page_title="DP FLOW CONVERTER PRO V4", page_icon="💧", layout="centered")

# --- 3. MODE CLAIR / SOMBRE ---
mode_clair = st.toggle("☀️ Mode Clair / 🌙 Mode Sombre", value=False)
if mode_clair:
    bg, txt, card = "#FFFFFF", "#000000", "#F0F2F6"
else:
    bg, txt, card = "#0E1117", "#FFFFFF", "#1E2530"

st.markdown(f"""
<style>
    .stApp {{background-color:{bg}; color:{txt}}}
    .big-card {{background-color:{card}; padding:20px; border-radius:15px; text-align:center}}
    .ok-box {{background-color:#d4edda; padding:15px; border-radius:10px; color:#155724; font-weight:bold; text-align:center}}
    .bad-box {{background-color:#f8d7da; padding:15px; border-radius:10px; color:#721c24; font-weight:bold; text-align:center}}
</style>
""", unsafe_allow_html=True)

st.title("💧 DP FLOW CONVERTER PRO V4")
st.caption("André Mavil Njikeu - Calibration | PDF + Historique + Mode Clair/Sombre")

# Initialiser historique
if "historique" not in st.session_state:
    st.session_state.historique = []

tab1, tab2, tab3 = st.tabs(["📊 Calibration", "🔄 Convertisseur", "📈 Courbe & Historique"])

# ============ TAB 1 CALIBRATION ============
with tab1:
    st.subheader("1. Installation")
    c1, c2, c3 = st.columns(3)
    with c1:
        dp_max = st.number_input("DP Max (mbar)", value=500.0, key="dpmax")
    with c2:
        debit_max = st.number_input("Débit Max", value=2683.28, key="debmax")
    with c3:
        unite = st.selectbox("Unité", ["m³/h", "L/s", "kg/h", "T/h"])
        tag = st.text_input("TAG / Équipement", value="FT-1001")
        technicien = st.text_input("Technicien", value="André Mavil Njikeu")

    k = debit_max / math.sqrt(dp_max) if dp_max > 0 else 0
    st.info(f"ℹ️ K-Facteur auto : **{k:.2f}** | Formule : Débit = K x √(DP)")

    st.markdown("---")
    st.subheader("2. Test Terrain")
    col_a, col_b = st.columns(2)
    with col_a:
        dp_mesure = st.number_input("DP Appliquée (mbar)", value=125.0)
    with col_b:
        ma_lu = st.number_input("Courant LU (mA)", value=8.00, min_value=0.0, max_value=25.0)

    debit_theo = k * math.sqrt(dp_mesure) if dp_mesure >= 0 else 0
    ma_theo = 4 + (dp_mesure / dp_max * 16) if dp_max > 0 else 4
    erreur = ma_lu - ma_theo
    erreur_pct = erreur / 16 * 100
    statut = "BON ✅" if abs(erreur_pct) <= 0.5 else ("À SURVEILLER ⚠️" if abs(erreur_pct) <= 1.0 else "À RÉ-ÉTALONNER ❌")

    m1, m2, m3 = st.columns(3)
    m1.metric("DÉBIT THÉORIQUE", f"{debit_theo:.2f} {unite}")
    m2.metric("mA THÉORIQUE", f"{ma_theo:.2f} mA")
    m3.metric("mA LU", f"{ma_lu:.2f} mA")
    st.progress(min(dp_mesure / dp_max, 1.0))

    if abs(erreur_pct) <= 0.5:
        st.markdown(f'<div class="ok-box">✅ BON - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA)</div>', unsafe_allow_html=True)
    elif abs(erreur_pct) <= 1.0:
        st.warning(f"⚠️ À SURVEILLER - Erreur : {erreur_pct:+.2f}%")
    else:
        st.markdown(f'<div class="bad-box">❌ À RÉ-ÉTALONNER - Erreur : {erreur_pct:+.2f}%</div>', unsafe_allow_html=True)

    st.markdown("---")
    # --- 2. HISTORIQUE : AJOUTER ---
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
        st.success("Test ajouté ! Va voir l'onglet Historique.")
    
    # --- 1. RAPPORT PDF (Simple & qui marche partout) ---
    st.subheader("📄 Rapport de Calibration")
    if st.session_state.historique:
        df_hist = pd.DataFrame(st.session_state.historique)
        # On génère un rapport texte format PDF via CSV + texte imprimable
        rapport = f"""RAPPORT DE CALIBRATION - DP FLOW CONVERTER PRO

Technicien : {technicien}
TAG : {tag}
Date : {datetime.now().strftime('%d/%m/%Y %H:%M')}
Installation : DP Max {dp_max} mbar | Débit Max {debit_max} {unite} | K = {k:.2f}

RESULTATS :
"""
        for _, r in df_hist.iterrows():
            rapport += f"- {r['Heure']} | DP {r['DP (mbar)']} mbar | Débit {r['Débit']} {unite} | mA Théo {r['mA Théo']} | mA Lu {r['mA Lu']} | Erreur {r['Erreur %']}% | {r['Statut']}\n"
        rapport += f"\nConclusion : {len(df_hist)} points testés.\nSigné : {technicien}\n"
        st.download_button("📥 Télécharger Rapport PDF / TXT pour le Chef", rapport, f"Rapport_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.txt", "text/plain", use_container_width=True)
        st.caption("Astuce : Ouvre le fichier .txt > Imprimer > Enregistrer en PDF. C'est le rapport officiel.")
    else:
        st.info("Ajoute d'abord 1 ou 2 tests à l'historique pour générer le rapport.")

# ============ TAB 2 CONVERTISSEUR ============
with tab2:
    st.subheader("Convertisseur Pression")
    mbar = st.number_input("Valeur en mbar", value=500.0)
    c1, c2 = st.columns(2)
    with c1:
        st.metric("bar", f"{mbar/1000:.4f} bar")
        st.metric("kPa", f"{mbar/10:.2f} kPa")
    with c2:
        st.metric("psi", f"{mbar*0.0145038:.3f} psi")
        st.metric("mmH2O", f"{mbar*10.1972:.1f} mmH2O")
    st.success(f"✅ {mbar} mbar = {mbar/1000} bar = {mbar/10} kPa = {mbar*0.0145038:.2f} psi")

# ============ TAB 3 COURBE & HISTORIQUE ============
with tab3:
    st.subheader("Courbe DP -> Débit")
    dps = np.linspace(0, dp_max, 11)
    debits = [k * math.sqrt(d) for d in dps]
    df_courbe = pd.DataFrame({"DP": dps.round(1), "Débit": np.round(debits, 2)})
    st.line_chart(df_courbe.set_index("DP"))
    
    st.markdown("---")
    st.subheader(f"📋 Historique des Tests ({len(st.session_state.historique)})")
    if st.session_state.historique:
        df_h = pd.DataFrame(st.session_state.historique)
        st.dataframe(df_h, use_container_width=True)
        c1, c2 = st.columns(2)
        with c1:
                  # --- VRAI FICHIER EXCEL .xlsx ---
        import io
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df_h.to_excel(writer, index=False, sheet_name="Calibration")
            # On ajoute une 2ème feuille avec les infos
            infos = pd.DataFrame({
                "Info": ["Technicien", "TAG", "DP Max (mbar)", "Débit Max", "K-Facteur", "Date"],
                "Valeur": [technicien if 'technicien' in locals() else "André Mavil Njikeu", tag if 'tag' in locals() else "FT-1001", dp_max, debit_max, round(k, 2), datetime.now().strftime("%d/%m/%Y %H:%M")]
            })
            infos.to_excel(writer, index=False, sheet_name="Infos")
        
        st.download_button(
            "📥 Télécharger le VRAI Fichier Excel (.xlsx)",
            data=buffer.getvalue(),
            file_name=f"Historique_Calibration_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )
        st.success("✅ Excel prêt ! Il va s'ouvrir directement dans Excel / Sheets.")

st.markdown("---")
st.caption("V4 - André Mavil Njikeu | Fait pour les instrumentistes")
