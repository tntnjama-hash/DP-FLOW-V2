import streamlit as st
import math
import pandas as pd
import numpy as np
from datetime import datetime
import io

st.set_page_config(page_title="CALIBRATEUR UNIVERSEL", page_icon="🛠️", layout="centered")

def clean_txt(t):
    t = str(t)
    for e in ["🌡️","🔵","💧","📏","📊","🔄","📈","🛠️","✅","❌","⚠️","ℹ️","🔍","📅","🕐","📍","➕","📄","📥","🗑️"]:
        t = t.replace(e, "")
    t = t.replace("°", "deg ").replace("³", "3").replace("²", "2").replace("√", "sqrt ")
    t = t.encode("latin-1", errors="ignore").decode("latin-1")
    return t.strip()

if "historique" not in st.session_state:
    st.session_state.historique = []

# ============ 1. CHOIX DU TRANSMETTEUR D'ABORD ============
st.title("🛠️ CALIBRATEUR UNIVERSEL V7.4")
st.caption("André Mavil Njikeu - Température | Pression | Débit DP | Niveau")

st.subheader("1️⃣ Choisis ton transmetteur")
type_tx = st.selectbox("Quel transmetteur tu calibres ?", ["🌡️ Température", "🔵 Pression", "💧 Débit par DP (Racine Carrée)", "📏 Niveau"], label_visibility="collapsed")

# ============ 2. COULEUR SELON LE CHOIX ============
if "Température" in type_tx:
    type_clean = "Temperature"
    unite_pv = "°C"
    pv_min_def, pv_max_def, pv_app_def = 0.0, 200.0, 100.0
    label_pv = "Température Appliquée"
    emoji = "🌡️"
    is_dp = False
    tag_def = "TT-1001"
    couleur1, couleur2 = "#FF4B4B", "#FF8C00"
    nom_couleur = "Rouge / Orange - Chaud"
elif "Pression" in type_tx:
    type_clean = "Pression"
    unite_pv = "bar"
    pv_min_def, pv_max_def, pv_app_def = 0.0, 10.0, 5.0
    label_pv = "Pression Appliquée"
    emoji = "🔵"
    is_dp = False
    tag_def = "PT-1001"
    couleur1, couleur2 = "#007BFF", "#00C6FF"
    nom_couleur = "Bleu - Air"
elif "Débit" in type_tx:
    type_clean = "Debit DP"
    unite_pv = "mbar"
    pv_min_def, pv_max_def, pv_app_def = 0.0, 500.0, 125.0
    label_pv = "DP Appliquée"
    emoji = "💧"
    is_dp = True
    tag_def = "FT-1001"
    couleur1, couleur2 = "#00B894", "#00CEC9"
    nom_couleur = "Vert / Turquoise - Eau"
else:
    type_clean = "Niveau"
    unite_pv = "m"
    pv_min_def, pv_max_def, pv_app_def = 0.0, 5.0, 2.5
    label_pv = "Niveau Appliqué"
    emoji = "📏"
    is_dp = False
    tag_def = "LT-1001"
    couleur1, couleur2 = "#6C5CE7", "#A29BFE"
    nom_couleur = "Violet - Réservoir"

# ============ 3. BARRE DATE + HEURE QUI CHANGE DE COULEUR ============
maintenant = datetime.now()
jours = ["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"]
mois = ["Janvier","Fevrier","Mars","Avril","Mai","Juin","Juillet","Aout","Septembre","Octobre","Novembre","Decembre"]
date_texte = f"{jours[maintenant.weekday()]} {maintenant.day} {mois[maintenant.month-1]} {maintenant.year}"
heure_texte = maintenant.strftime("%H:%M:%S")

st.markdown(f"""
<div style="background: linear-gradient(90deg, {couleur1}, {couleur2}); padding: 14px 18px; border-radius: 12px; color: white; text-align: center; font-size: 17px; font-weight: bold; margin-bottom: 5px; box-shadow: 0 4px 10px rgba(0,0,0,0.2);">
📅 {date_texte} &nbsp; | &nbsp; 🕐 {heure_texte} &nbsp; | &nbsp; 📍 Douala
</div>
<div style="text-align:center; font-size:13px; color:{couleur1}; font-weight:bold; margin-bottom:10px;">
{emoji} Mode : {type_tx} - {nom_couleur}
</div>
""", unsafe_allow_html=True)

# ============ INFOS ============
c0, c1, c2 = st.columns(3)
with c0: technicien = st.text_input("Technicien", value="André Mavil Njikeu")
with c1: tag = st.text_input("TAG", value=tag_def)
with c2: unite_debit = st.selectbox("Unité Débit", ["m³/h", "L/s", "kg/h", "T/h"])

tab1, tab2, tab3 = st.tabs(["📊 Calibration", "🔄 Convertisseur", "📈 Courbe & Historique"])

def generer_excel():
    df_h = pd.DataFrame(st.session_state.historique)
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df_h.to_excel(writer, index=False, sheet_name="Calibration")
        infos = pd.DataFrame({"Info": ["Technicien", "TAG", "Type", "PV Min", "PV Max", "Date"], "Valeur": [technicien, tag, type_clean, pv_min, pv_max, datetime.now().strftime("%d/%m/%Y %H:%M")]})
        infos.to_excel(writer, index=False, sheet_name="Infos")
    buffer.seek(0)
    return buffer.getvalue()

with tab1:
    st.subheader(f"2️⃣ Installation - {emoji} {type_tx}")
    col1, col2 = st.columns(2)
    with col1: pv_min = st.number_input(f"PV Min ({unite_pv})", value=pv_min_def)
    with col2: pv_max = st.number_input(f"PV Max ({unite_pv})", value=pv_max_def)
    
    if is_dp:
        debit_max = st.number_input("Débit Max (m³/h)", value=2683.28)
        k = debit_max / math.sqrt(pv_max) if pv_max > 0 else 0
        st.info(f"K-Facteur auto : {k:.2f} | Formule Débit = K x racine(DP)")
    else:
        debit_max = 0
        k = 0
        st.info("Formule Linéaire : mA = 4 + (PV - Min) / (Max - Min) x 16")

    st.markdown("---")
    st.subheader("3️⃣ Test Terrain")
    a, b = st.columns(2)
    with a: pv_mesure = st.number_input(f"{label_pv} ({unite_pv})", value=pv_app_def)
    with b: ma_lu = st.number_input("Courant LU sur Druck (mA)", value=12.00, min_value=0.0, max_value=25.0)

    if is_dp:
        pv_theo = k * math.sqrt(pv_mesure) if pv_mesure >= 0 else 0
        label_theo = "DÉBIT THÉORIQUE"
        unite_theo = unite_debit
        ma_theo = 4 + (pv_mesure / pv_max * 16) if pv_max > 0 else 4
        dp_est = ((ma_lu - 4) / 16 * pv_max) if ma_lu >= 4 else 0
        pv_estime = k * math.sqrt(dp_est) if dp_est >= 0 else 0
    else:
        span = pv_max - pv_min
        ma_theo = 4 + ((pv_mesure - pv_min) / span * 16) if span != 0 else 4
        pv_theo = pv_mesure
        label_theo = "VALEUR APPLIQUÉE"
        unite_theo = unite_pv
        pv_estime = pv_min + ((ma_lu - 4) / 16 * span) if ma_lu >= 4 else pv_min

    erreur = ma_lu - ma_theo
    erreur_pct = erreur / 16 * 100
    statut = "BON" if abs(erreur_pct) <= 0.5 else ("A SURVEILLER" if abs(erreur_pct) <= 1.0 else "A RE-ETALONNER")

    m1, m2, m3 = st.columns(3)
    m1.metric(label_theo, f"{pv_theo:.2f} {unite_theo}")
    m2.metric("mA THÉORIQUE", f"{ma_theo:.2f} mA")
    m3.metric("mA LU (Druck)", f"{ma_lu:.2f} mA")
    
    if is_dp:
        prog = pv_mesure / pv_max if pv_max > 0 else 0
    else:
        prog = (pv_mesure - pv_min) / (pv_max - pv_min) if (pv_max - pv_min) != 0 else 0
    st.progress(min(max(prog, 0.0), 1.0))
    st.info(f"Avec {ma_lu:.2f} mA lu, le transmetteur croit que la valeur est : {pv_estime:.2f} {unite_theo} (au lieu de {pv_theo:.2f})")

    if abs(erreur_pct) <= 0.5:
        st.success(f"✅ BON - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA)")
    elif abs(erreur_pct) <= 1.0:
        st.warning(f"⚠️ A SURVEILLER - Erreur : {erreur_pct:+.2f}%")
    else:
        st.error(f"❌ A RE-ETALONNER - Erreur : {erreur_pct:+.2f}%")

    st.markdown("---")
    if st.button("➕ Ajouter ce test à l'Historique", use_container_width=True):
        st.session_state.historique.append({"Heure": datetime.now().strftime("%H:%M:%S"), "Type": type_clean, "TAG": tag, "PV": pv_mesure, "PV Theo": round(pv_theo, 2), "mA Theo": round(ma_theo, 2), "mA Lu": ma_lu, "Erreur %": round(erreur_pct, 2), "Statut": statut})
        st.success("✅ Test ajouté !")

    st.markdown("---")
    st.subheader("📄 Rapports PDF + Excel")
    if st.session_state.historique:
        try:
            from fpdf import FPDF
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", "B", 16)
            pdf.cell(0, 10, clean_txt("RAPPORT DE CALIBRATION - UNIVERSEL"), ln=1, align="C")
            pdf.set_font("Arial", "", 11)
            pdf.cell(0, 8, clean_txt(f"Technicien : {technicien}"), ln=1)
            pdf.cell(0, 8, clean_txt(f"TAG : {tag} | Type : {type_clean}"), ln=1)
            pdf.cell(0, 8, clean_txt(f"Date : {datetime.now().strftime('%d/%m/%Y %H:%M')}"), ln=1)
            pdf.cell(0, 8, clean_txt(f"PV Min {pv_min} {unite_pv} | PV Max {pv_max} {unite_pv}"), ln=1)
            pdf.ln(5)
            pdf.set_font("Arial", "B", 9)
            pdf.cell(27, 8, "Heure", border=1)
            pdf.cell(27, 8, "Type", border=1)
            pdf.cell(27, 8, "PV", border=1)
            pdf.cell(27, 8, "mA Theo", border=1)
            pdf.cell(27, 8, "mA Lu", border=1)
            pdf.cell(27, 8, "Erreur %", border=1)
            pdf.cell(28, 8, "Statut", border=1, ln=1)
            pdf.set_font("Arial", "", 9)
            for r in st.session_state.historique:
                pdf.cell(27, 8, clean_txt(str(r["Heure"])), border=1)
                pdf.cell(27, 8, clean_txt(str(r["Type"])[:12]), border=1)
                pdf.cell(27, 8, clean_txt(str(r["PV"])), border=1)
                pdf.cell(27, 8, clean_txt(str(r["mA Theo"])), border=1)
                pdf.cell(27, 8, clean_txt(str(r["mA Lu"])), border=1)
                pdf.cell(27, 8, clean_txt(str(r["Erreur %"])), border=1)
                pdf.cell(28, 8, clean_txt(str(r["Statut"])), border=1, ln=1)
            pdf.ln(10)
            pdf.cell(0, 8, clean_txt(f"Conclusion : {len(st.session_state.historique)} points testes."), ln=1)
            pdf.cell(0, 8, clean_txt(f"Signe : {technicien}"), ln=1)
            pdf_bytes = bytes(pdf.output())
            st.download_button("📥 Télécharger le Rapport PDF", data=pdf_bytes, file_name=f"Rapport_{tag}.pdf", mime="application/pdf", use_container_width=True)
        except Exception as e:
            st.warning(f"PDF en maintenance, utilise Excel. Erreur : {e}")
        excel_data = generer_excel()
        st.download_button("📥 Télécharger le Fichier Excel (.xlsx)", data=excel_data, file_name=f"Historique_{tag}.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
    else:
        st.info("Ajoute d'abord 1 test à l'historique.")

with tab2:
    st.subheader("🔄 Convertisseur Pression")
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
    st.markdown("---")
    st.subheader("🌡️ Convertisseur Température")
    tc = st.number_input("Valeur en °C", value=100.0)
    st.metric("°F", f"{tc*9/5+32:.1f} °F")
    st.metric("Kelvin", f"{tc+273.15:.2f} K")

with tab3:
    st.subheader("📈 Courbe")
    if is_dp:
        dps = np.linspace(0, pv_max, 11)
        debits = [k * math.sqrt(d) for d in dps]
        df_courbe = pd.DataFrame({"DP (mbar)": dps.round(1), "Débit": np.round(debits, 2)})
        st.line_chart(df_courbe.set_index("DP (mbar)"))
        st.dataframe(df_courbe, use_container_width=True)
    else:
        pvs = np.linspace(pv_min, pv_max, 11)
        mas = [4 + ((p - pv_min)/(pv_max-pv_min)*16) if pv_max!=pv_min else 4 for p in pvs]
        df_courbe = pd.DataFrame({f"PV ({unite_pv})": np.round(pvs,2), "mA": np.round(mas,2)})
        st.line_chart(df_courbe.set_index(f"PV ({unite_pv})"))
        st.dataframe(df_courbe, use_container_width=True)
    st.markdown("---")
    st.subheader(f"📋 Historique ({len(st.session_state.historique)} tests)")
    if st.session_state.historique:
        st.dataframe(pd.DataFrame(st.session_state.historique), use_container_width=True)
        if st.button("🗑️ Effacer Historique", use_container_width=True):
            st.session_state.historique = []
            st.rerun()
    else:
        st.info("Aucun test.")

st.markdown("---")
st.caption("V7.4 Universelle - André Mavil Njikeu | Température - Pression - Débit DP - Niveau")
