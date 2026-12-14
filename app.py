import streamlit as st
import math
import pandas as pd
import numpy as np
from datetime import datetime
import io

st.set_page_config(page_title="DP FLOW CONVERTER PRO", page_icon="💧", layout="centered")

# ============ 🌍 DICTIONNAIRE LANGUES ============
LANGS = {
    "🇫🇷 Français": "FR",
    "🇬🇧 English": "EN",
    "🇪🇸 Español": "ES",
    "🇵🇹 Português": "PT",
}

T = {
    "FR": {
        "title": "💧 DP FLOW CONVERTER PRO V6",
        "subtitle": "André Mavil Njikeu - Calibration DP | PDF + Excel + Historique",
        "mode": "☀️ Mode Clair / 🌙 Mode Sombre",
        "lang": "🌍 Choisis ta langue / Choose your language",
        "infos": "Infos Générales",
        "tech": "Technicien",
        "tag": "TAG",
        "unite": "Unité Débit",
        "tab1": "📊 Calibration",
        "tab2": "🔄 Convertisseur",
        "tab3": "📈 Courbe & Historique",
        "install": "1. Installation",
        "dpmax": "DP Max (mbar)",
        "debmax": "Débit Max",
        "k": "K-Facteur auto",
        "test": "2. Test Terrain",
        "dp_applique": "DP Appliquée (mbar)",
        "ma_lu": "Courant LU (mA)",
        "debit_theo": "DÉBIT THÉORIQUE",
        "ma_theo": "mA THÉORIQUE",
        "ma_lu_label": "mA LU",
        "bon": "BON - Erreur",
        "surv": "A SURVEILLER - Erreur",
        "mauvais": "A RE-ETALONNER - Erreur",
        "ajouter": "➕ Ajouter ce test à l'Historique",
        "ajoute_ok": "✅ Test ajouté ! Va voir l'onglet Historique.",
        "rapport": "📄 Rapport PDF",
        "tele_pdf": "📥 Télécharger le Rapport PDF",
        "ajoute_dabord": "Ajoute d'abord 1 test à l'historique pour générer le PDF.",
        "conv": "Convertisseur Pression",
        "val_mbar": "Valeur en mbar",
        "courbe": "Courbe DP -> Débit",
        "hist": "Historique",
        "tests": "tests",
        "tele_excel": "📥 Télécharger Fichier Excel (.xlsx)",
        "effacer": "🗑️ Effacer Historique",
        "aucun": "Aucun test. Fais un test dans l'onglet Calibration et clique sur 'Ajouter'.",
        "footer": "V6 - André Mavil Njikeu | Fait pour les instrumentistes",
        "conclusion": "Conclusion",
        "points": "points testes",
        "signe": "Signé",
    },
    "EN": {
        "title": "💧 DP FLOW CONVERTER PRO V6",
        "subtitle": "André Mavil Njikeu - DP Calibration | PDF + Excel + History",
        "mode": "☀️ Light Mode / 🌙 Dark Mode",
        "lang": "🌍 Choose your language",
        "infos": "General Info",
        "tech": "Technician",
        "tag": "TAG",
        "unite": "Flow Unit",
        "tab1": "📊 Calibration",
        "tab2": "🔄 Converter",
        "tab3": "📈 Curve & History",
        "install": "1. Installation",
        "dpmax": "DP Max (mbar)",
        "debmax": "Max Flow",
        "k": "Auto K-Factor",
        "test": "2. Field Test",
        "dp_applique": "Applied DP (mbar)",
        "ma_lu": "Read Current (mA)",
        "debit_theo": "THEORETICAL FLOW",
        "ma_theo": "THEORETICAL mA",
        "ma_lu_label": "READ mA",
        "bon": "GOOD - Error",
        "surv": "WATCH - Error",
        "mauvais": "RE-CALIBRATE - Error",
        "ajouter": "➕ Add this test to History",
        "ajoute_ok": "✅ Test added! Check History tab.",
        "rapport": "📄 PDF Report",
        "tele_pdf": "📥 Download PDF Report",
        "ajoute_dabord": "Add 1 test first to generate PDF.",
        "conv": "Pressure Converter",
        "val_mbar": "Value in mbar",
        "courbe": "Curve DP -> Flow",
        "hist": "History",
        "tests": "tests",
        "tele_excel": "📥 Download Excel File (.xlsx)",
        "effacer": "🗑️ Clear History",
        "aucun": "No test yet. Do a test in Calibration tab and click 'Add'.",
        "footer": "V6 - André Mavil Njikeu | Made for instrument technicians",
        "conclusion": "Conclusion",
        "points": "points tested",
        "signe": "Signed",
    },
    "ES": {
        "title": "💧 DP FLOW CONVERTER PRO V6",
        "subtitle": "André Mavil Njikeu - Calibración DP | PDF + Excel + Historial",
        "mode": "☀️ Modo Claro / 🌙 Modo Oscuro",
        "lang": "🌍 Elige tu idioma",
        "infos": "Información General",
        "tech": "Técnico",
        "tag": "TAG",
        "unite": "Unidad de Caudal",
        "tab1": "📊 Calibración",
        "tab2": "🔄 Convertidor",
        "tab3": "📈 Curva & Historial",
        "install": "1. Instalación",
        "dpmax": "DP Máx (mbar)",
        "debmax": "Caudal Máx",
        "k": "Factor K auto",
        "test": "2. Prueba en Campo",
        "dp_applique": "DP Aplicada (mbar)",
        "ma_lu": "Corriente Leída (mA)",
        "debit_theo": "CAUDAL TEÓRICO",
        "ma_theo": "mA TEÓRICO",
        "ma_lu_label": "mA LEÍDO",
        "bon": "BUENO - Error",
        "surv": "VIGILAR - Error",
        "mauvais": "RE-CALIBRAR - Error",
        "ajouter": "➕ Añadir esta prueba al Historial",
        "ajoute_ok": "✅ ¡Prueba añadida! Ve a la pestaña Historial.",
        "rapport": "📄 Informe PDF",
        "tele_pdf": "📥 Descargar Informe PDF",
        "ajoute_dabord": "Añade primero 1 prueba para generar el PDF.",
        "conv": "Convertidor de Presión",
        "val_mbar": "Valor en mbar",
        "courbe": "Curva DP -> Caudal",
        "hist": "Historial",
        "tests": "pruebas",
        "tele_excel": "📥 Descargar Archivo Excel (.xlsx)",
        "effacer": "🗑️ Borrar Historial",
        "aucun": "Sin pruebas. Haz una prueba en Calibración y haz clic en 'Añadir'.",
        "footer": "V6 - André Mavil Njikeu | Hecho para instrumentistas",
        "conclusion": "Conclusión",
        "points": "puntos probados",
        "signe": "Firmado",
    },
    "PT": {
        "title": "💧 DP FLOW CONVERTER PRO V6",
        "subtitle": "André Mavil Njikeu - Calibração DP | PDF + Excel + Histórico",
        "mode": "☀️ Modo Claro / 🌙 Modo Escuro",
        "lang": "🌍 Escolha seu idioma",
        "infos": "Informações Gerais",
        "tech": "Técnico",
        "tag": "TAG",
        "unite": "Unidade de Vazão",
        "tab1": "📊 Calibração",
        "tab2": "🔄 Conversor",
        "tab3": "📈 Curva & Histórico",
        "install": "1. Instalação",
        "dpmax": "DP Máx (mbar)",
        "debmax": "Vazão Máx",
        "k": "Fator K auto",
        "test": "2. Teste em Campo",
        "dp_applique": "DP Aplicada (mbar)",
        "ma_lu": "Corrente Lida (mA)",
        "debit_theo": "VAZÃO TEÓRICA",
        "ma_theo": "mA TEÓRICO",
        "ma_lu_label": "mA LIDO",
        "bon": "BOM - Erro",
        "surv": "VIGIAR - Erro",
        "mauvais": "RE-CALIBRAR - Erro",
        "ajouter": "➕ Adicionar este teste ao Histórico",
        "ajoute_ok": "✅ Teste adicionado! Veja a aba Histórico.",
        "rapport": "📄 Relatório PDF",
        "tele_pdf": "📥 Baixar Relatório PDF",
        "ajoute_dabord": "Adicione 1 teste primeiro para gerar o PDF.",
        "conv": "Conversor de Pressão",
        "val_mbar": "Valor em mbar",
        "courbe": "Curva DP -> Vazão",
        "hist": "Histórico",
        "tests": "testes",
        "tele_excel": "📥 Baixar Arquivo Excel (.xlsx)",
        "effacer": "🗑️ Limpar Histórico",
        "aucun": "Nenhum teste. Faça um teste na aba Calibração e clique em 'Adicionar'.",
        "footer": "V6 - André Mavil Njikeu | Feito para instrumentistas",
        "conclusion": "Conclusão",
        "points": "pontos testados",
        "signe": "Assinado",
    },
}

# --- SELECTEUR DE LANGUE ---
choix = st.selectbox("🌍 Choisis ta langue / Choose your language / Elige tu idioma / Escolha seu idioma", list(LANGS.keys()), index=0)
lang = LANGS[choix]
t = T[lang]

# --- MODE CLAIR / SOMBRE ---
mode_clair = st.toggle(t["mode"], value=False)
bg = "#FFFFFF" if mode_clair else "#0E1117"
st.markdown(f"<style>.stApp{{background-color:{bg}}} .ok-box{{background-color:#d4edda; padding:15px; border-radius:10px; color:#155724; font-weight:bold; text-align:center}} .bad-box{{background-color:#f8d7da; padding:15px; border-radius:10px; color:#721c24; font-weight:bold; text-align:center}}</style>", unsafe_allow_html=True)

st.title(t["title"])
st.caption(t["subtitle"])

if "historique" not in st.session_state:
    st.session_state.historique = []

st.subheader(t["infos"])
c0, c1, c2 = st.columns(3)
with c0:
    technicien = st.text_input(t["tech"], value="André Mavil Njikeu")
with c1:
    tag = st.text_input(t["tag"], value="FT-1001")
with c2:
    unite = st.selectbox(t["unite"], ["m³/h", "L/s", "kg/h", "T/h"])

tab1, tab2, tab3 = st.tabs([t["tab1"], t["tab2"], t["tab3"]])

# ================= TAB 1 =================
with tab1:
    st.subheader(t["install"])
    col1, col2 = st.columns(2)
    with col1:
        dp_max = st.number_input(t["dpmax"], value=500.0)
    with col2:
        debit_max = st.number_input(t["debmax"], value=2683.28)
    k = debit_max / math.sqrt(dp_max) if dp_max > 0 else 0
    st.info(f"ℹ️ {t['k']} : **{k:.2f}**")

    st.markdown("---")
    st.subheader(t["test"])
    a, b = st.columns(2)
    with a:
        dp_mesure = st.number_input(t["dp_applique"], value=125.0)
    with b:
        ma_lu = st.number_input(t["ma_lu"], value=8.00, min_value=0.0, max_value=25.0)

    debit_theo = k * math.sqrt(dp_mesure) if dp_mesure >= 0 else 0
    ma_theo = 4 + (dp_mesure / dp_max * 16) if dp_max > 0 else 4
    erreur = ma_lu - ma_theo
    erreur_pct = erreur / 16 * 100
    statut = "BON" if abs(erreur_pct) <= 0.5 else ("A SURVEILLER" if abs(erreur_pct) <= 1.0 else "A RE-ETALONNER")

    m1, m2, m3 = st.columns(3)
    m1.metric(t["debit_theo"], f"{debit_theo:.2f} {unite}")
    m2.metric(t["ma_theo"], f"{ma_theo:.2f} mA")
    m3.metric(t["ma_lu_label"], f"{ma_lu:.2f} mA")
    st.progress(min(dp_mesure / dp_max, 1.0))

    if abs(erreur_pct) <= 0.5:
        st.markdown(f'<div class="ok-box">✅ {t["bon"]} : {erreur_pct:+.2f}% ({erreur:+.2f} mA)</div>', unsafe_allow_html=True)
    elif abs(erreur_pct) <= 1.0:
        st.warning(f"⚠️ {t['surv']} : {erreur_pct:+.2f}%")
    else:
        st.markdown(f'<div class="bad-box">❌ {t["mauvais"]} : {erreur_pct:+.2f}%</div>', unsafe_allow_html=True)

    st.markdown("---")
    if st.button(t["ajouter"], use_container_width=True):
        st.session_state.historique.append({"Heure": datetime.now().strftime("%H:%M:%S"), "TAG": tag, "DP (mbar)": dp_mesure, "Débit": round(debit_theo, 2), "mA Théo": round(ma_theo, 2), "mA Lu": ma_lu, "Erreur %": round(erreur_pct, 2), "Statut": statut})
        st.success(t["ajoute_ok"])

    st.markdown("---")
    st.subheader(t["rapport"])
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
        for col in ["Heure", "DP mbar", "Debit", "mA Theo", "mA Lu", "Erreur %", "Statut"]:
            pdf.cell(27 if col != "Statut" else 28, 8, col, border=1)
        pdf.ln()
        pdf.set_font("Arial", "", 9)
        for _, r in pd.DataFrame(st.session_state.historique).iterrows():
            pdf.cell(27, 8, str(r['Heure']), border=1)
            pdf.cell(27, 8, str(r['DP (mbar)']), border=1)
            pdf.cell(27, 8, str(r['Débit']), border=1)
            pdf.cell(27, 8, str(r['mA Théo']), border=1)
            pdf.cell(27, 8, str(r['mA Lu']), border=1)
            pdf.cell(27, 8, str(r['Erreur %']), border=1)
            pdf.cell(28, 8, str(r['Statut']), border=1, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(10)
        pdf.cell(0, 8, f"{t['conclusion']} : {len(st.session_state.historique)} {t['points']}.", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, f"{t['signe']} : {technicien}", new_x="LMARGIN", new_y="NEXT")
        pdf_bytes = bytes(pdf.output())
        st.download_button(t["tele_pdf"], data=pdf_bytes, file_name=f"Rapport_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf", mime="application/pdf", use_container_width=True)
    else:
        st.info(t["ajoute_dabord"])

# ================= TAB 2 =================
with tab2:
    st.subheader(t["conv"])
    mbar = st.number_input(t["val_mbar"], value=500.0)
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
    st.subheader(t["courbe"])
    dps = np.linspace(0, dp_max, 11)
    debits = [k * math.sqrt(d) for d in dps]
    df_courbe = pd.DataFrame({"DP": dps.round(1), "Débit": np.round(debits, 2)})
    st.line_chart(df_courbe.set_index("DP"))
    st.dataframe(df_courbe, use_container_width=True)
    st.markdown("---")
    st.subheader(f"📋 {t['hist']} ({len(st.session_state.historique)} {t['tests']})")
    if st.session_state.historique:
        df_h = pd.DataFrame(st.session_state.historique)
        st.dataframe(df_h, use_container_width=True)
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df_h.to_excel(writer, index=False, sheet_name="Calibration")
            infos = pd.DataFrame({"Info": ["Technicien", "TAG", "DP Max", "Débit Max", "K", "Date"], "Valeur": [technicien, tag, dp_max, debit_max, round(k, 2), datetime.now().strftime("%d/%m/%Y %H:%M")]})
            infos.to_excel(writer, index=False, sheet_name="Infos")
        st.download_button(t["tele_excel"], data=buffer.getvalue(), file_name=f"Historique_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
        if st.button(t["effacer"], use_container_width=True):
            st.session_state.historique = []
            st.rerun()
    else:
        st.info(t["aucun"])

st.markdown("---")
st.caption(t["footer"])
