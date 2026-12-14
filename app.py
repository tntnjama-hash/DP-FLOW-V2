import streamlit as st
import math
import pandas as pd
import numpy as np
from datetime import datetime
import io
import re

st.set_page_config(page_title="CALIBRATEUR UNIVERSEL", page_icon="🛠️", layout="centered")

def clean_pdf(text):
    # Enleve emojis et caracteres speciaux que le PDF n'aime pas
    text = str(text)
    text = text.replace("🌡️", "").replace("🔵", "").replace("💧", "").replace("📏", "").replace("📊", "").replace("🔄", "").replace("📈", "").replace("🛠️", "")
    text = text.replace(import streamlit as st
import math
import pandas as pd
import numpy as np
from datetime import datetime
import io

st.set_page_config(page_title="CALIBRATEUR UNIVERSEL", page_icon="🛠️", layout="centered")

def clean_pdf(text):
    text = str(text)
    text = text.replace("🌡️", "").replace("🔵", "").replace("💧", "").replace("📏", "").replace("📊", "").replace("🔄", "").replace("📈", "").replace("🛠️", "")
    text = text.replace("°", "deg ").replace("√", "sqrt ").replace("³", "3").replace("²", "2")
    text = text.encode("latin-1", errors="ignore").decode("latin-1")
    return text.strip()

# ============ DATE + HEURE ============
maintenant = datetime.now()
jours_fr = ["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"]
mois_fr = ["Janvier","Fevrier","Mars","Avril","Mai","Juin","Juillet","Aout","Septembre","Octobre","Novembre","Decembre"]
date_texte = f"{jours_fr[maintenant.weekday()]} {maintenant.day} {mois_fr[maintenant.month-1]} {maintenant.year}"
heure_texte = maintenant.strftime("%H:%M:%S")

st.markdown(f"""
<div style="background: linear-gradient(90deg, #FF4B4B, #FF8C00); padding: 12px 18px; border-radius: 12px; color: white; text-align: center; font-size: 17px; font-weight: bold; margin-bottom: 10px;">
📅 {date_texte} &nbsp; | &nbsp; 🕐 {heure_texte} &nbsp; | &nbsp; 📍 Douala, Cameroun
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div style="position: fixed; top: 55px; right: 20px; z-index: 999999; background-color: #FF4B4B; color: white; padding: 10px 16px; border-radius: 25px; font-weight: bold; font-size: 14px; box-shadow: 0 4px 12px rgba(0,0,0,0.4); border: 2px solid white;">
🕐 {heure_texte}
</div>
""", unsafe_allow_html=True)

st.markdown("<style>.ok-box{background-color:#d4edda; padding:15px; border-radius:10px; color:#155724; font-weight:bold; text-align:center} .bad-box{background-color:#f8d7da; padding:15px; border-radius:10px; color:#721c24; font-weight:bold; text-align:center}</style>", unsafe_allow_html=True)

st.title("🛠️ CALIBRATEUR UNIVERSEL V7.2")
st.caption("André Mavil Njikeu - Température | Pression | Débit DP | Niveau | PDF + Excel")

if "historique" not in st.session_state:
    st.session_state.historique = []

st.subheader("1️⃣ Choisis ton transmetteur")
type_tx = st.selectbox("Quel transmetteur tu calibres ?", 
    ["🌡️ Température", "🔵 Pression", "💧 Débit par DP (Racine Carrée)", "📏 Niveau"],
    key="type_tx")

if "Température" in type_tx:
    type_clean = "Temperature"
    unite_pv = "°C"
    pv_min_def, pv_max_def = 0.0, 200.0
    pv_applique_def = 100.0
    label_pv = "Température Appliquée"
    emoji = "🌡️"
    is_dp = False
elif "Pression" in type_tx:
    type_clean = "Pression"
    unite_pv = "bar"
    pv_min_def, pv_max_def = 0.0, 10.0
    pv_applique_def = 5.0
    label_pv = "Pression Appliquée"
    emoji = "🔵"
    is_dp = False
elif "Débit" in type_tx:
    type_clean = "Debit DP"
    unite_pv = "mbar"
    pv_min_def, pv_max_def = 0.0, 500.0
    pv_applique_def = 125.0
    label_pv = "DP Appliquée"
    emoji = "💧"
    is_dp = True
else:
    type_clean = "Niveau"
    unite_pv = "m"
    pv_min_def, pv_max_def = 0.0, 5.0
    pv_applique_def = 2.5
    label_pv = "Niveau Appliqué"
    emoji = "📏"
    is_dp = False

st.subheader("Infos Générales")
c0, c1, c2 = st.columns(3)
with c0: technicien = st.text_input("Technicien", value="André Mavil Njikeu", key="tech")
with c1: tag = st.text_input("TAG", value="TT-1001" if "Temp" in type_tx else ("PT-1001" if "Pression" in type_tx else ("FT-1001" if "Débit" in type_tx else "LT-1001")), key="tag")
with c2: unite_debit = st.selectbox("Unité Débit (si Débit)", ["m³/h", "L/s", "kg/h", "T/h"], key="unite_debit")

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
    with col1: pv_min = st.number_input(f"PV Min ({unite_pv})", value=pv_min_def, key="pv_min")
    with col2: pv_max = st.number_input(f"PV Max ({unite_pv})", value=pv_max_def, key="pv_max")
    
    if is_dp:
        debit_max = st.number_input("Débit Max (m³/h)", value=2683.28, key="debit_max")
        st.write(f"Unité : {unite_debit}")
        k = debit_max / math.sqrt(pv_max) if pv_max > 0 else 0
        st.info(f"ℹ️ K-Facteur auto : **{k:.2f}** | Formule Débit = K x √DP")
    else:
        debit_max = 0
        k = 0
        st.info(f"ℹ️ Formule Linéaire : mA = 4 + (PV - Min) / (Max - Min) x 16")

    st.markdown("---")
    st.subheader("3️⃣ Test Terrain")
    a, b = st.columns(2)
    with a: pv_mesure = st.number_input(f"{label_pv} ({unite_pv})", value=pv_applique_def, key="pv_mesure")
    with b: ma_lu = st.number_input("Courant LU sur Druck (mA)", value=12.00, min_value=0.0, max_value=25.0, key="ma_lu")

    if is_dp:
        pv_theo = k * math.sqrt(pv_mesure) if pv_mesure >= 0 else 0
        label_pv_theo = "DÉBIT THÉORIQUE"
        unite_pv_theo = unite_debit
        ma_theo = 4 + (pv_mesure / pv_max * 16) if pv_max > 0 else 4
        dp_estime = ((ma_lu - 4) / 16 * pv_max) if ma_lu >= 4 else 0
        pv_estime = k * math.sqrt(dp_estime) if dp_estime >= 0 else 0
    else:
        span = pv_max - pv_min
        ma_theo = 4 + ((pv_mesure - pv_min) / span * 16) if span != 0 else 4
        pv_theo = pv_mesure
        label_pv_theo = "VALEUR APPLIQUÉE"
        unite_pv_theo = unite_pv
        pv_estime = pv_min + ((ma_lu - 4) / 16 * span) if ma_lu >= 4 else pv_min

    erreur = ma_lu - ma_theo
    erreur_pct = erreur / 16 * 100
    statut = "BON" if abs(erreur_pct) <= 0.5 else ("A SURVEILLER" if abs(erreur_pct) <= 1.0 else "A RE-ETALONNER")

    m1, m2, m3 = st.columns(3)
    m1.metric(label_pv_theo, f"{pv_theo:.2f} {unite_pv_theo}")
    m2.metric("mA THÉORIQUE", f"{ma_theo:.2f} mA")
    m3.metric("mA LU (Druck)", f"{ma_lu:.2f} mA")
    
    if is_dp:
        prog = pv_mesure / pv_max if pv_max > 0 else 0
    else:
        prog = (pv_mesure - pv_min) / (pv_max - pv_min) if (pv_max - pv_min) != 0 else 0
    st.progress(min(max(prog, 0.0), 1.0))
    
    st.info(f"🔍 Avec {ma_lu:.2f} mA lu, le transmetteur croit que la valeur est : **{pv_estime:.2f} {unite_pv_theo}** (au lieu de {pv_theo:.2f})")

    if abs(erreur_pct) <= 0.5:
        st.markdown(f'<div class="ok-box">✅ BON - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA)</div>', unsafe_allow_html=True)
    elif abs(erreur_pct) <= 1.0:
        st.warning(f"⚠️ A SURVEILLER - Erreur : {erreur_pct:+.2f}%")
    else:
        st.markdown(f'<div class="bad-box">❌ A RE-ETALONNER - Erreur : {erreur_pct:+.2f}%</div>', unsafe_allow_html=True)

    st.markdown("---")
    if st.button("➕ Ajouter ce test à l'Historique", use_container_width=True, key="btn_ajouter"):
        st.session_state.historique.append({
            "Heure": datetime.now().strftime("%H:%M:%S"),
            "Type": type_clean,
            "TAG": tag,
            "PV": pv_mesure,
            "PV Théo": round(pv_theo, 2),
            "mA Théo": round(ma_theo, 2),
            "mA Lu": ma_lu,
            "Erreur %": round(erreur_pct, 2),
            "Statut": statut
        })
        st.success("✅ Test ajouté !")
    st.markdown("---")
    st.subheader("📄 Rapports PDF + Excel")
    if st.session_state.historique:
        from fpdf import FPDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 16)
        # --- CORRECTION ICI : on utilise text= partout ---
        pdf.cell(w=0, h=10, text=clean_pdf("RAPPORT DE CALIBRATION - UNIVERSEL"), new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.set_font("Arial", "", 11)
        pdf.cell(w=0, h=8, text=clean_pdf(f"Technicien : {technicien}"), new_x="LMARGIN", new_y="NEXT")
        pdf.cell(w=0, h=8, text=clean_pdf(f"TAG : {tag} | Type : {type_clean}"), new_x="LMARGIN", new_y="NEXT")
        pdf.cell(w=0, h=8, text=clean_pdf(f"Date : {datetime.now().strftime('%d/%m/%Y %H:%M')}"), new_x="LMARGIN", new_y="NEXT")
        pdf.cell(w=0, h=8, text=clean_pdf(f"PV Min {pv_min} {unite_pv} | PV Max {pv_max} {unite_pv}"), new_x="LMARGIN", new_y="NEXT")
        pdf.ln(5)
        pdf.set_font("Arial", "B", 8)
        headers = ["Heure", "Type", "PV", "mA Theo", "mA Lu", "Erreur %", "Statut"]
        for col in headers:
            pdf.cell(w=27, h=8, text=clean_pdf(col), border=1)
        pdf.ln()
        pdf.set_font("Arial", "", 8)
        for _, r in pd.DataFrame(st.session_state.historique).iterrows():
            pdf.cell(w=27, h=8, text=clean_pdf(str(r['Heure'])), border=1)
            pdf.cell(w=27, h=8, text=clean_pdf(str(r['Type'])[:12]), border=1)
            pdf.cell(w=27, h=8, text=clean_pdf(str(r['PV'])), border=1)
            pdf.cell(w=27, h=8, text=clean_pdf(str(r['mA Théo'])), border=1)
            pdf.cell(w=27, h=8, text=clean_pdf(str(r['mA Lu'])), border=1)
            pdf.cell(w=27, h=8, text=clean_pdf(str(r['Erreur %'])), border=1)
            pdf.cell(w=28, h=8, text=clean_pdf(str(r['Statut'])), border=1, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(10)
        pdf.cell(w=0, h=8, text=clean_pdf(f"Conclusion : {len(st.session_state.historique)} points testes."), new_x="LMARGIN", new_y="NEXT")
        pdf.cell(w=0, h=8, text=clean_pdf(f"Signe : {technicien}"), new_x="LMARGIN", new_y="NEXT")
        pdf_bytes = bytes(pdf.output())
        st.download_button("📥 Télécharger le Rapport PDF", data=pdf_bytes, file_name=f"Rapport_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf", mime="application/pdf", use_container_width=True, key="pdf_tab1")
        excel_data = generer_excel()
        st.download_button("📥 Télécharger le Fichier Excel (.xlsx)", data=excel_data, file_name=f"Historique_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True, key="excel_tab1")
    else:
        st.info("Ajoute d'abord 1 test à l'historique pour générer PDF et Excel.")

with tab2:
    st.subheader("🔄 Convertisseur Pression")
    mbar = st.number_input("Valeur en mbar", value=500.0, key="mbar_conv")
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
    st.markdown("---")
    st.subheader("🌡️ Convertisseur Température")
    tc = st.number_input("Valeur en °C", value=100.0, key="temp_conv")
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
        df_h = pd.DataFrame(st.session_state.historique)
        st.dataframe(df_h, use_container_width=True)
        excel_data2 = generer_excel()
        st.download_button("📥 Télécharger le Fichier Excel (.xlsx)", data=excel_data2, file_name=f"Historique_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True, key="excel_tab3")
        if st.button("🗑️ Effacer Historique", use_container_width=True, key="btn_effacer"):
            st.session_state.historique = []
            st.rerun()
    else:
        st.info("Aucun test. Fais un test et clique sur 'Ajouter'.")

st.markdown("---")
st.caption("V7.2 Universelle - André Mavil Njikeu | Température - Pression - Débit DP - Niveau")"°", "deg ").replace("√", "sqrt ").replace("³", "3").replace("²", "2")
    # Enleve tout ce qui n'est pas latin-1
    text = text.encode("latin-1", errors="ignore").decode("latin-1")
    return text.strip()

# ============ DATE + HEURE ============
maintenant = datetime.now()
jours_fr = ["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"]
mois_fr = ["Janvier","Fevrier","Mars","Avril","Mai","Juin","Juillet","Aout","Septembre","Octobre","Novembre","Decembre"]
date_texte = f"{jours_fr[maintenant.weekday()]} {maintenant.day} {mois_fr[maintenant.month-1]} {maintenant.year}"
heure_texte = maintenant.strftime("%H:%M:%S")

st.markdown(f"""
<div style="background: linear-gradient(90deg, #FF4B4B, #FF8C00); padding: 12px 18px; border-radius: 12px; color: white; text-align: center; font-size: 17px; font-weight: bold; margin-bottom: 10px;">
📅 {date_texte} &nbsp; | &nbsp; 🕐 {heure_texte} &nbsp; | &nbsp; 📍 Douala, Cameroun
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div style="position: fixed; top: 55px; right: 20px; z-index: 999999; background-color: #FF4B4B; color: white; padding: 10px 16px; border-radius: 25px; font-weight: bold; font-size: 14px; box-shadow: 0 4px 12px rgba(0,0,0,0.4); border: 2px solid white;">
🕐 {heure_texte}
</div>
""", unsafe_allow_html=True)

st.markdown("<style>.ok-box{background-color:#d4edda; padding:15px; border-radius:10px; color:#155724; font-weight:bold; text-align:center} .bad-box{background-color:#f8d7da; padding:15px; border-radius:10px; color:#721c24; font-weight:bold; text-align:center}</style>", unsafe_allow_html=True)

st.title("🛠️ CALIBRATEUR UNIVERSEL V7.1")
st.caption("André Mavil Njikeu - Température | Pression | Débit DP | Niveau | PDF + Excel")

if "historique" not in st.session_state:
    st.session_state.historique = []

st.subheader("1️⃣ Choisis ton transmetteur")
type_tx = st.selectbox("Quel transmetteur tu calibres ?", 
    ["🌡️ Température", "🔵 Pression", "💧 Débit par DP (Racine Carrée)", "📏 Niveau"],
    key="type_tx")

# Nom propre sans emoji pour le PDF et l'Excel
if "Température" in type_tx:
    type_clean = "Temperature"
    unite_pv = "°C"
    pv_min_def, pv_max_def = 0.0, 200.0
    pv_applique_def = 100.0
    label_pv = "Température Appliquée"
    emoji = "🌡️"
    is_dp = False
elif "Pression" in type_tx:
    type_clean = "Pression"
    unite_pv = "bar"
    pv_min_def, pv_max_def = 0.0, 10.0
    pv_applique_def = 5.0
    label_pv = "Pression Appliquée"
    emoji = "🔵"
    is_dp = False
elif "Débit" in type_tx:
    type_clean = "Debit DP"
    unite_pv = "mbar"
    pv_min_def, pv_max_def = 0.0, 500.0
    pv_applique_def = 125.0
    label_pv = "DP Appliquée"
    emoji = "💧"
    is_dp = True
else:
    type_clean = "Niveau"
    unite_pv = "m"
    pv_min_def, pv_max_def = 0.0, 5.0
    pv_applique_def = 2.5
    label_pv = "Niveau Appliqué"
    emoji = "📏"
    is_dp = False

st.subheader("Infos Générales")
c0, c1, c2 = st.columns(3)
with c0: technicien = st.text_input("Technicien", value="André Mavil Njikeu", key="tech")
with c1: tag = st.text_input("TAG", value="TT-1001" if "Temp" in type_tx else ("PT-1001" if "Pression" in type_tx else ("FT-1001" if "Débit" in type_tx else "LT-1001")), key="tag")
with c2: unite_debit = st.selectbox("Unité Débit (si Débit)", ["m³/h", "L/s", "kg/h", "T/h"], key="unite_debit")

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
    with col1: pv_min = st.number_input(f"PV Min ({unite_pv})", value=pv_min_def, key="pv_min")
    with col2: pv_max = st.number_input(f"PV Max ({unite_pv})", value=pv_max_def, key="pv_max")
    
    if is_dp:
        col3, col4 = st.columns(2)
        with col3: debit_max = st.number_input("Débit Max (m³/h)", value=2683.28, key="debit_max")
        with col4: st.write(f"Unité : {unite_debit}")
        k = debit_max / math.sqrt(pv_max) if pv_max > 0 else 0
        st.info(f"ℹ️ K-Facteur auto : **{k:.2f}** | Formule Débit = K x √DP")
    else:
        debit_max = 0
        k = 0
        st.info(f"ℹ️ Formule Linéaire : mA = 4 + (PV - Min) / (Max - Min) x 16")

    st.markdown("---")
    st.subheader("3️⃣ Test Terrain")
    a, b = st.columns(2)
    with a: pv_mesure = st.number_input(f"{label_pv} ({unite_pv})", value=pv_applique_def, key="pv_mesure")
    with b: ma_lu = st.number_input("Courant LU sur Druck (mA)", value=12.00, min_value=0.0, max_value=25.0, key="ma_lu")

    if is_dp:
        pv_theo = k * math.sqrt(pv_mesure) if pv_mesure >= 0 else 0
        label_pv_theo = "DÉBIT THÉORIQUE"
        unite_pv_theo = unite_debit
        ma_theo = 4 + (pv_mesure / pv_max * 16) if pv_max > 0 else 4
        dp_estime = ((ma_lu - 4) / 16 * pv_max) if ma_lu >= 4 else 0
        pv_estime = k * math.sqrt(dp_estime) if dp_estime >= 0 else 0
    else:
        span = pv_max - pv_min
        ma_theo = 4 + ((pv_mesure - pv_min) / span * 16) if span != 0 else 4
        pv_theo = pv_mesure
        label_pv_theo = "VALEUR APPLIQUÉE"
        unite_pv_theo = unite_pv
        pv_estime = pv_min + ((ma_lu - 4) / 16 * span) if ma_lu >= 4 else pv_min

    erreur = ma_lu - ma_theo
    erreur_pct = erreur / 16 * 100
    statut = "BON" if abs(erreur_pct) <= 0.5 else ("A SURVEILLER" if abs(erreur_pct) <= 1.0 else "A RE-ETALONNER")

    m1, m2, m3 = st.columns(3)
    m1.metric(label_pv_theo, f"{pv_theo:.2f} {unite_pv_theo}")
    m2.metric("mA THÉORIQUE", f"{ma_theo:.2f} mA")
    m3.metric("mA LU (Druck)", f"{ma_lu:.2f} mA")
    
    if is_dp:
        prog = pv_mesure / pv_max if pv_max > 0 else 0
    else:
        prog = (pv_mesure - pv_min) / (pv_max - pv_min) if (pv_max - pv_min) != 0 else 0
    st.progress(min(max(prog, 0.0), 1.0))
    
    st.info(f"🔍 Avec {ma_lu:.2f} mA lu, le transmetteur croit que la valeur est : **{pv_estime:.2f} {unite_pv_theo}** (au lieu de {pv_theo:.2f})")

    if abs(erreur_pct) <= 0.5:
        st.markdown(f'<div class="ok-box">✅ BON - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA)</div>', unsafe_allow_html=True)
    elif abs(erreur_pct) <= 1.0:
        st.warning(f"⚠️ A SURVEILLER - Erreur : {erreur_pct:+.2f}%")
    else:
        st.markdown(f'<div class="bad-box">❌ A RE-ETALONNER - Erreur : {erreur_pct:+.2f}%</div>', unsafe_allow_html=True)

    st.markdown("---")
    if st.button("➕ Ajouter ce test à l'Historique", use_container_width=True, key="btn_ajouter"):
        st.session_state.historique.append({
            "Heure": datetime.now().strftime("%H:%M:%S"),
            "Type": type_clean,
            "TAG": tag,
            f"PV ({unite_pv})": pv_mesure,
            "PV Théo": round(pv_theo, 2),
            "mA Théo": round(ma_theo, 2),
            "mA Lu": ma_lu,
            "Erreur %": round(erreur_pct, 2),
            "Statut": statut
        })
        st.success("✅ Test ajouté !")
    st.markdown("---")
    st.subheader("📄 Rapports PDF + Excel")
    if st.session_state.historique:
        from fpdf import FPDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 16)
        pdf.cell(0, 10, clean_pdf("RAPPORT DE CALIBRATION - UNIVERSEL"), new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.set_font("Arial", "", 11)
        pdf.cell(0, 8, clean_pdf(f"Technicien : {technicien}"), new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, clean_pdf(f"TAG : {tag} | Type : {type_clean}"), new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, clean_pdf(f"Date : {datetime.now().strftime('%d/%m/%Y %H:%M')}"), new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, clean_pdf(f"PV Min {pv_min} {unite_pv} | PV Max {pv_max} {unite_pv}"), new_x="LMARGIN", new_y="NEXT")
        pdf.ln(5)
        pdf.set_font("Arial", "B", 8)
        for col in ["Heure", "Type", "PV", "mA Theo", "mA Lu", "Erreur %", "Statut"]:
            pdf.cell(27 if col != "Statut" else 28, 8, clean_pdf(col), border=1)
        pdf.ln()
        pdf.set_font("Arial", "", 8)
        for _, r in pd.DataFrame(st.session_state.historique).iterrows():
            pdf.cell(27, 8, clean_pdf(str(r['Heure'])), border=1)
            pdf.cell(27, 8, clean_pdf(str(r['Type'])[:12]), border=1)
            pdf.cell(27, 8, clean_pdf(str(list(r.values())[3])), border=1)
            pdf.cell(27, 8, clean_pdf(str(r['mA Théo'])), border=1)
            pdf.cell(27, 8, clean_pdf(str(r['mA Lu'])), border=1)
            pdf.cell(27, 8, clean_pdf(str(r['Erreur %'])), border=1)
            pdf.cell(28, 8, clean_pdf(str(r['Statut'])), border=1, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(10)
        pdf.cell(0, 8, clean_pdf(f"Conclusion : {len(st.session_state.historique)} points testes."), new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, clean_pdf(f"Signe : {technicien}"), new_x="LMARGIN", new_y="NEXT")
        pdf_bytes = bytes(pdf.output())
        st.download_button("📥 Télécharger le Rapport PDF", data=pdf_bytes, file_name=f"Rapport_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf", mime="application/pdf", use_container_width=True, key="pdf_tab1")
        excel_data = generer_excel()
        st.download_button("📥 Télécharger le Fichier Excel (.xlsx)", data=excel_data, file_name=f"Historique_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True, key="excel_tab1")
    else:
        st.info("Ajoute d'abord 1 test à l'historique pour générer PDF et Excel.")

with tab2:
    st.subheader("🔄 Convertisseur Pression")
    mbar = st.number_input("Valeur en mbar", value=500.0, key="mbar_conv")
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
    st.markdown("---")
    st.subheader("🌡️ Convertisseur Température")
    tc = st.number_input("Valeur en °C", value=100.0, key="temp_conv")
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
        df_h = pd.DataFrame(st.session_state.historique)
        st.dataframe(df_h, use_container_width=True)
        excel_data2 = generer_excel()
        st.download_button("📥 Télécharger le Fichier Excel (.xlsx)", data=excel_data2, file_name=f"Historique_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True, key="excel_tab3")
        if st.button("🗑️ Effacer Historique", use_container_width=True, key="btn_effacer"):
            st.session_state.historique = []
            st.rerun()
    else:
        st.info("Aucun test. Fais un test et clique sur 'Ajouter'.")

st.markdown("---")
st.caption("V7.1 Universelle - André Mavil Njikeu | Température - Pression - Débit DP - Niveau")
