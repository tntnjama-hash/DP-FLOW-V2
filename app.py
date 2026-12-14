import streamlit as st
import math
import pandas as pd
import numpy as np
from datetime import datetime
import io

st.set_page_config(page_title="CALIBRATEUR UNIVERSEL + ECOLE", page_icon="🛠️", layout="centered")

def clean_txt(t):
    t = str(t)
    for e in ["🌡️","🔵","💧","📏","📊","🔄","📈","🛠️","✅","❌","⚠️","ℹ️","🔍","📅","🕐","📍","➕","📄","📥","🗑️","🇫🇷","🇬🇧","🇪🇸","🇵🇹","📸","⚡","✍️","🎓","🏫","📚"]:
        t = t.replace(e, "")
    t = t.replace("°", "deg ").replace("³", "3").replace("²", "2").replace("√", "sqrt ")
    t = t.encode("latin-1", errors="ignore").decode("latin-1")
    return t.strip()

if "historique" not in st.session_state:
    st.session_state.historique = []
if "photo_plaque" not in st.session_state:
    st.session_state.photo_plaque = None
if "signature" not in st.session_state:
    st.session_state.signature = None
if "score_quiz" not in st.session_state:
    st.session_state.score_quiz = 0

langue = st.selectbox("🌍 Langue / Language / Idioma / Lingua", ["🇫🇷 Français", "🇬🇧 English", "🇪🇸 Español", "🇵🇹 Português"])

if "English" in langue:
    L = {"titre": "UNIVERSAL CALIBRATOR + SCHOOL V7.8", "choisis": "Choose your transmitter", "tech": "Technician", "tag": "TAG", "install": "Installation", "test": "Field Test", "applique": "Applied Value", "lu": "Current READ on Druck (mA)", "theo": "THEORETICAL mA", "lu2": "READ mA (Druck)", "ajouter": "Add this test to History", "rapport": "PDF + Excel Reports", "pdf": "Download PDF Report", "excel": "Download Excel File (.xlsx)", "hist": "History", "effacer": "Clear History", "aucun": "No test yet.", "ajoute_dabord": "Add 1 test first.", "form_lin": "Linear Formula : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Flow = K x sqrt(DP)", "croit": "With", "croit2": "mA read, transmitter thinks value is", "au_lieu": "instead of", "bon": "GOOD", "surv": "TO WATCH", "retal": "RE-CALIBRATE", "conv_p": "Pressure Converter", "conv_t": "Temperature Converter", "courbe": "Curve", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Max Flow", "val_mbar": "Value in mbar", "val_c": "Value in C", "kfact": "Auto K-Factor", "photo": "Photo of Transmitter Nameplate", "photo_btn": "Take / Choose a photo of the plate", "photo_ok": "Photo saved !", "photo_del": "Delete photo", "cinq": "5-Point Auto Calibration (0-25-50-75-100%)", "cinq_info": "Enter only the 5 mA READ.", "cinq_btn": "Add the 5 points to History", "point": "Point", "pourcent": "%", "sign": "Technician Signature", "sign_info": "Sign with your finger / mouse in the white box below, then click Save.", "sign_save": "Save Signature", "sign_ok": "Signature saved !", "sign_del": "Delete Signature", "sign_nom": "Name for signature", "certif": "I certify this calibration is correct", "ecole": "LEARN - Andre's School", "module1": "Module 1 : What is 4-20 mA ?"}
    jours = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    mois = ["January","February","March","April","May","June","July","August","September","October","November","December"]
    type_temp, type_press, type_debit, type_niv = "Temperature", "Pressure", "Flow by DP (Square Root)", "Level"
    unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
elif "Español" in langue:
    L = {"titre": "CALIBRADOR UNIVERSAL + ESCUELA V7.8", "choisis": "Elige tu transmisor", "tech": "Técnico", "tag": "TAG", "install": "Instalación", "test": "Prueba en Campo", "applique": "Valor Aplicado", "lu": "Corriente LEIDA en Druck (mA)", "theo": "mA TEORICO", "lu2": "mA LEIDO (Druck)", "ajouter": "Añadir esta prueba al Historial", "rapport": "Informes PDF + Excel", "pdf": "Descargar Informe PDF", "excel": "Descargar Archivo Excel (.xlsx)", "hist": "Historial", "effacer": "Borrar Historial", "aucun": "Sin prueba.", "ajoute_dabord": "Añade primero 1 prueba.", "form_lin": "Formula Lineal : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Caudal = K x raiz(DP)", "croit": "Con", "croit2": "mA leido, el transmisor cree que el valor es", "au_lieu": "en vez de", "bon": "BUENO", "surv": "A VIGILAR", "retal": "RE-CALIBRAR", "conv_p": "Convertidor de Presion", "conv_t": "Convertidor de Temperatura", "courbe": "Curva", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Caudal Max", "val_mbar": "Valor en mbar", "val_c": "Valor en C", "kfact": "Factor K auto", "photo": "Foto de la Placa del Transmisor", "photo_btn": "Tomar / Elegir foto de la placa", "photo_ok": "Foto guardada !", "photo_del": "Borrar foto", "cinq": "Calibracion Auto 5 Puntos (0-25-50-75-100%)", "cinq_info": "Escribe solo los 5 mA LEIDOS.", "cinq_btn": "Añadir los 5 puntos al Historial", "point": "Punto", "pourcent": "%", "sign": "Firma del Tecnico", "sign_info": "Firma con tu dedo / raton en el cuadro blanco, luego Guardar.", "sign_save": "Guardar Firma", "sign_ok": "Firma guardada !", "sign_del": "Borrar Firma", "sign_nom": "Nombre para firma", "certif": "Certifico que esta calibracion es correcta", "ecole": "APRENDER - Escuela de Andre", "module1": "Modulo 1 : Que es 4-20 mA ?"}
    jours = ["Lunes","Martes","Miércoles","Jueves","Viernes","Sábado","Domingo"]
    mois = ["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
    type_temp, type_press, type_debit, type_niv = "Temperatura", "Presion", "Caudal por DP (Raiz Cuadrada)", "Nivel"
    unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
elif "Português" in langue:
    L = {"titre": "CALIBRADOR UNIVERSAL + ESCOLA V7.8", "choisis": "Escolha seu transmissor", "tech": "Técnico", "tag": "TAG", "install": "Instalação", "test": "Teste em Campo", "applique": "Valor Aplicado", "lu": "Corrente LIDA no Druck (mA)", "theo": "mA TEORICO", "lu2": "mA LIDO (Druck)", "ajouter": "Adicionar este teste ao Histórico", "rapport": "Relatórios PDF + Excel", "pdf": "Baixar Relatório PDF", "excel": "Baixar Arquivo Excel (.xlsx)", "hist": "Histórico", "effacer": "Limpar Histórico", "aucun": "Nenhum teste.", "ajoute_dabord": "Adicione primeiro 1 teste.", "form_lin": "Formula Linear : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Vazao = K x raiz(DP)", "croit": "Com", "croit2": "mA lido, o transmissor pensa que o valor e", "au_lieu": "em vez de", "bon": "BOM", "surv": "A OBSERVAR", "retal": "RE-CALIBRAR", "conv_p": "Conversor de Pressao", "conv_t": "Conversor de Temperatura", "courbe": "Curva", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Vazao Max", "val_mbar": "Valor em mbar", "val_c": "Valor em C", "kfact": "Fator K auto", "photo": "Foto da Placa do Transmissor", "photo_btn": "Tirar / Escolher foto da placa", "photo_ok": "Foto salva !", "photo_del": "Apagar foto", "cinq": "Calibracao Auto 5 Pontos (0-25-50-75-100%)", "cinq_info": "Digite so os 5 mA LIDOS.", "cinq_btn": "Adicionar os 5 pontos ao Historico", "point": "Ponto", "pourcent": "%", "sign": "Assinatura do Tecnico", "sign_info": "Assine com o dedo / mouse no quadro branco, depois Salvar.", "sign_save": "Salvar Assinatura", "sign_ok": "Assinatura salva !", "sign_del": "Apagar Assinatura", "sign_nom": "Nome para assinatura", "certif": "Certifico que esta calibracao esta correta", "ecole": "APRENDER - Escola do Andre", "module1": "Modulo 1 : O que e 4-20 mA ?"}
    jours = ["Segunda","Terça","Quarta","Quinta","Sexta","Sábado","Domingo"]
    mois = ["Janeiro","Fevereiro","Marco","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"]
    type_temp, type_press, type_debit, type_niv = "Temperatura", "Pressao", "Vazao por DP (Raiz Quadrada)", "Nivel"
    unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
else:
    L = {"titre": "CALIBRATEUR UNIVERSEL + ECOLE V7.8", "choisis": "Choisis ton transmetteur", "tech": "Technicien", "tag": "TAG", "install": "Installation", "test": "Test Terrain", "applique": "Valeur Appliquée", "lu": "Courant LU sur Druck (mA)", "theo": "mA THÉORIQUE", "lu2": "mA LU (Druck)", "ajouter": "Ajouter ce test à l'Historique", "rapport": "Rapports PDF + Excel", "pdf": "Télécharger le Rapport PDF", "excel": "Télécharger le Fichier Excel (.xlsx)", "hist": "Historique", "effacer": "Effacer Historique", "aucun": "Aucun test.", "ajoute_dabord": "Ajoute d'abord 1 test à l'historique.", "form_lin": "Formule Linéaire : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Débit = K x racine(DP)", "croit": "Avec", "croit2": "mA lu, le transmetteur croit que la valeur est", "au_lieu": "au lieu de", "bon": "BON", "surv": "A SURVEILLER", "retal": "A RE-ETALONNER", "conv_p": "Convertisseur Pression", "conv_t": "Convertisseur Température", "courbe": "Courbe", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Débit Max", "val_mbar": "Valeur en mbar", "val_c": "Valeur en °C", "kfact": "K-Facteur auto", "photo": "Photo de la Plaque du Transmetteur", "photo_btn": "Prendre / Choisir une photo de la plaque", "photo_ok": "Photo enregistrée !", "photo_del": "Supprimer la photo", "cinq": "Calibration Auto 5 Points (0-25-50-75-100%)", "cinq_info": "Tu rentres SEULEMENT les 5 mA LUS.", "cinq_btn": "Ajouter les 5 points à l'Historique", "point": "Point", "pourcent": "%", "sign": "Signature du Technicien", "sign_info": "Signe avec ton doigt / souris dans le cadre blanc, puis clique sur Enregistrer.", "sign_save": "Enregistrer ma Signature", "sign_ok": "Signature enregistrée !", "sign_del": "Effacer la Signature", "sign_nom": "Nom pour la signature", "certif": "Je certifie que cette calibration est correcte", "ecole": "APPRENDRE - L'Ecole de André", "module1": "Module 1 : C'est quoi le 4-20 mA ?"}
    jours = ["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"]
    mois = ["Janvier","Fevrier","Mars","Avril","Mai","Juin","Juillet","Aout","Septembre","Octobre","Novembre","Decembre"]
    type_temp, type_press, type_debit, type_niv = "Température", "Pression", "Débit par DP (Racine Carrée)", "Niveau"
    unite_debit_list = ["m³/h", "L/s", "kg/h", "T/h"]

st.title(f"🛠️ {L['titre']}")
st.caption("André Mavil Njikeu - Calibrateur + Ecole | Température - Pression - Débit DP - Niveau")
st.subheader(f"1️⃣ {L['choisis']}")
type_tx = st.selectbox(L['choisis'], [f"🌡️ {type_temp}", f"🔵 {type_press}", f"💧 {type_debit}", f"📏 {type_niv}"], label_visibility="collapsed")

if type_temp in type_tx:
    type_clean = "Temperature"
    unite_pv = "°C"
    pv_min_def, pv_max_def, pv_app_def = 0.0, 200.0, 100.0
    label_pv = type_temp
    emoji = "🌡️"
    is_dp = False
    tag_def = "TT-1001"
    couleur1, couleur2 = "#FF4B4B", "#FF8C00"
elif type_press in type_tx:
    type_clean = "Pression"
    unite_pv = "bar"
    pv_min_def, pv_max_def, pv_app_def = 0.0, 10.0, 5.0
    label_pv = type_press
    emoji = "🔵"
    is_dp = False
    tag_def = "PT-1001"
    couleur1, couleur2 = "#007BFF", "#00C6FF"
elif type_debit in type_tx:
    type_clean = "Debit DP"
    unite_pv = "mbar"
    pv_min_def, pv_max_def, pv_app_def = 0.0, 500.0, 125.0
    label_pv = "DP"
    emoji = "💧"
    is_dp = True
    tag_def = "FT-1001"
    couleur1, couleur2 = "#00B894", "#00CEC9"
else:
    type_clean = "Niveau"
    unite_pv = "m"
    pv_min_def, pv_max_def, pv_app_def = 0.0, 5.0, 2.5
    label_pv = type_niv
    emoji = "📏"
    is_dp = False
    tag_def = "LT-1001"
    couleur1, couleur2 = "#6C5CE7", "#A29BFE"

maintenant = datetime.now()
date_texte = f"{jours[maintenant.weekday()]} {maintenant.day} {mois[maintenant.month-1]} {maintenant.year}"
heure_texte = maintenant.strftime("%H:%M:%S")
st.markdown(f"""
<div style="background: linear-gradient(90deg, {couleur1}, {couleur2}); padding: 14px 18px; border-radius: 12px; color: white; text-align: center; font-size: 17px; font-weight: bold; margin-bottom: 5px;">
📅 {date_texte} &nbsp; | &nbsp; 🕐 {heure_texte} &nbsp; | &nbsp; 📍 Douala
</div>
<div style="text-align:center; font-size:13px; color:{couleur1}; font-weight:bold; margin-bottom:10px;">
{emoji} {type_tx}
</div>
""", unsafe_allow_html=True)

c0, c1, c2 = st.columns(3)
with c0: technicien = st.text_input(L['tech'], value="André Mavil Njikeu")
with c1: tag = st.text_input(L['tag'], value=tag_def)
with c2: unite_debit = st.selectbox("Unité Débit", unite_debit_list)

st.markdown("---")
st.subheader(f"📸 {L['photo']}")
photo = st.camera_input(L['photo_btn'])
if photo is not None:
    st.session_state.photo_plaque = photo.getvalue()
    st.image(photo, caption=f"Plaque - {tag}", width=300)
    st.success(L['photo_ok'])
elif st.session_state.photo_plaque is not None:
    st.image(st.session_state.photo_plaque, caption=f"Plaque - {tag}", width=300)
    if st.button(f"🗑️ {L['photo_del']}"):
        st.session_state.photo_plaque = None
        st.rerun()

st.markdown("---")
st.subheader(f"✍️ {L['sign']}")
st.info(L['sign_info'])
nom_sign = st.text_input(L['sign_nom'], value=technicien)
try:
    from streamlit_drawable_canvas import st_canvas
    canvas_result = st_canvas(fill_color="rgba(255, 255, 255, 0)", stroke_width=3, stroke_color="#000000", background_color="#FFFFFF", height=150, width=350, drawing_mode="freedraw", key="canvas_sign")
    if canvas_result.image_data is not None:
        import PIL.Image
        img_sig = PIL.Image.fromarray((canvas_result.image_data).astype("uint8"), mode="RGBA")
        import numpy as np
        if np.sum(canvas_result.image_data[:, :, 0] < 200) > 100:
            if st.button(f"✅ {L['sign_save']}", use_container_width=True):
                buf = io.BytesIO()
                img_sig.convert("RGB").save(buf, format="PNG")
                st.session_state.signature = buf.getvalue()
                st.session_state.signature_nom = nom_sign
                st.success(L['sign_ok'])
except Exception as e:
    st.warning(f"Signature en mode texte : {e}")
    if st.button(f"✅ {L['sign_save']} (Nom)", use_container_width=True):
        st.session_state.signature_nom = nom_sign
        st.session_state.signature = b"texte"
        st.success(L['sign_ok'])
if st.session_state.signature is not None:
    st.success(f"✍️ Signature de : {st.session_state.get('signature_nom', technicien)} - {L['certif']}")
    if st.session_state.signature != b"texte":
        st.image(st.session_state.signature, width=250)
    if st.button(f"🗑️ {L['sign_del']}"):
        st.session_state.signature = None
        st.rerun()
certif_check = st.checkbox(f"✅ {L['certif']}", value=True)

tab1, tab2, tab3, tab4 = st.tabs(["📊 Calibration", "🔄 Convertisseur", "📈 Courbe & Historique", "🎓 Apprendre"])

def generer_excel():
    df_h = pd.DataFrame(st.session_state.historique)
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df_h.to_excel(writer, index=False, sheet_name="Calibration")
        infos = pd.DataFrame({"Info": ["Technicien", "TAG", "Type", "PV Min", "PV Max", "Date", "Signature", "Certifie"], "Valeur": [technicien, tag, type_clean, pv_min, pv_max, datetime.now().strftime("%d/%m/%Y %H:%M"), st.session_state.get("signature_nom", ""), "Oui" if certif_check else "Non"]})
        infos.to_excel(writer, index=False, sheet_name="Infos")
    buffer.seek(0)
    return buffer.getvalue()

with tab1:
    st.subheader(f"2️⃣ {L['install']} - {emoji} {type_tx}")
    col1, col2 = st.columns(2)
    with col1: pv_min = st.number_input(f"{L['pvmin']} ({unite_pv})", value=pv_min_def, key="pvmin1")
    with col2: pv_max = st.number_input(f"{L['pvmax']} ({unite_pv})", value=pv_max_def, key="pvmax1")
    if is_dp:
        debit_max = st.number_input(f"{L['debitmax']} (m³/h)", value=2683.28, key="dmax")
        k = debit_max / math.sqrt(pv_max) if pv_max > 0 else 0
        st.info(f"{L['kfact']} : {k:.2f} | {L['form_dp']}")
    else:
        debit_max = 0
        k = 0
        st.info(L['form_lin'])
    st.markdown("---")
    st.subheader(f"⚡ {L['cinq']}")
    st.info(L['cinq_info'])
    pourcents = [0, 25, 50, 75, 100]
    lignes_5 = []
    for i, pct in enumerate(pourcents):
        if is_dp:
            pv_point = (pct / 100) * pv_max
            pv_theo_point = k * math.sqrt(pv_point) if pv_point >= 0 else 0
            ma_theo_point = 4 + (pv_point / pv_max * 16) if pv_max > 0 else 4
        else:
            pv_point = pv_min + (pct / 100) * (pv_max - pv_min)
            pv_theo_point = pv_point
            ma_theo_point = 4 + (pct / 100) * 16
        cA, cB, cC, cD = st.columns([1, 1, 1, 1])
        with cA: st.write(f"**{pct}%**")
        with cB: st.write(f"{pv_point:.1f} {unite_pv}")
        with cC: st.write(f"{ma_theo_point:.2f} mA")
        with cD: ma_lu_point = st.number_input(f"mA lu {pct}%", value=float(round(ma_theo_point, 2)), min_value=0.0, max_value=25.0, key=f"ma5_{pct}", label_visibility="collapsed")
        err_pct = (ma_lu_point - ma_theo_point) / 16 * 100
        stat = L['bon'] if abs(err_pct) <= 0.5 else (L['surv'] if abs(err_pct) <= 1.0 else L['retal'])
        lignes_5.append({"Heure": datetime.now().strftime("%H:%M:%S"), "Type": type_clean, "TAG": tag, "PV": round(pv_point, 2), "PV Theo": round(pv_theo_point, 2), "mA Theo": round(ma_theo_point, 2), "mA Lu": ma_lu_point, "Erreur %": round(err_pct, 2), "Statut": stat, "Point": f"{pct}%"})
    if lignes_5:
        df5 = pd.DataFrame(lignes_5)
        st.dataframe(df5[["Point", "PV", "mA Theo", "mA Lu", "Erreur %", "Statut"]], use_container_width=True, hide_index=True)
        max_err = max([abs(x["Erreur %"]) for x in lignes_5])
        if max_err <= 0.5:
            st.success(f"✅ {L['bon']} - Erreur Max : {max_err:.2f}%")
        elif max_err <= 1.0:
            st.warning(f"⚠️ {L['surv']} - Erreur Max : {max_err:.2f}%")
        else:
            st.error(f"❌ {L['retal']} - Erreur Max : {max_err:.2f}%")
        if st.button(f"➕ {L['cinq_btn']}", use_container_width=True):
            for lig in lignes_5:
                st.session_state.historique.append(lig)
            st.success(f"✅ 5 points ajoutés ! Total : {len(st.session_state.historique)} tests")
    st.markdown("---")
    st.subheader(f"3️⃣ {L['test']} - 1 Point")
    a, b = st.columns(2)
    with a: pv_mesure = st.number_input(f"{label_pv} ({unite_pv})", value=pv_app_def, key="pv1pt")
    with b: ma_lu = st.number_input(L['lu'], value=12.00, min_value=0.0, max_value=25.0, key="malu1pt")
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
        label_theo = L['applique']
        unite_theo = unite_pv
        pv_estime = pv_min + ((ma_lu - 4) / 16 * span) if ma_lu >= 4 else pv_min
    erreur = ma_lu - ma_theo
    erreur_pct = erreur / 16 * 100
    statut = L['bon'] if abs(erreur_pct) <= 0.5 else (L['surv'] if abs(erreur_pct) <= 1.0 else L['retal'])
    m1, m2, m3 = st.columns(3)
    m1.metric(label_theo, f"{pv_theo:.2f} {unite_theo}")
    m2.metric(L['theo'], f"{ma_theo:.2f} mA")
    m3.metric(L['lu2'], f"{ma_lu:.2f} mA")
    if is_dp:
        prog = pv_mesure / pv_max if pv_max > 0 else 0
    else:
        prog = (pv_mesure - pv_min) / (pv_max - pv_min) if (pv_max - pv_min) != 0 else 0
    st.progress(min(max(prog, 0.0), 1.0))
    st.info(f"{L['croit']} {ma_lu:.2f} mA {L['croit2']} : {pv_estime:.2f} {unite_theo} ({L['au_lieu']} {pv_theo:.2f})")
    if abs(erreur_pct) <= 0.5:
        st.success(f"✅ {L['bon']} - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA)")
    elif abs(erreur_pct) <= 1.0:
        st.warning(f"⚠️ {L['surv']} - Erreur : {erreur_pct:+.2f}%")
    else:
        st.error(f"❌ {L['retal']} - Erreur : {erreur_pct:+.2f}%")
    if st.button(f"➕ {L['ajouter']}", use_container_width=True):
        st.session_state.historique.append({"Heure": datetime.now().strftime("%H:%M:%S"), "Type": type_clean, "TAG": tag, "PV": pv_mesure, "PV Theo": round(pv_theo, 2), "mA Theo": round(ma_theo, 2), "mA Lu": ma_lu, "Erreur %": round(erreur_pct, 2), "Statut": statut, "Point": "1pt"})
        st.success("✅ Test ajouté !")
    st.markdown("---")
    st.subheader(f"📄 {L['rapport']}")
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
            if st.session_state.photo_plaque is not None:
                pdf.cell(0, 8, clean_txt("Photo de la plaque : voir fichier image joint"), ln=1)
            if st.session_state.signature is not None:
                pdf.cell(0, 8, clean_txt(f"Signature : {st.session_state.get('signature_nom', technicien)} - Certifie : Oui"), ln=1)
            pdf.ln(5)
            pdf.set_font("Arial", "B", 9)
            pdf.cell(22, 8, "Point", border=1)
            pdf.cell(22, 8, "PV", border=1)
            pdf.cell(22, 8, "PV Theo", border=1)
            pdf.cell(25, 8, "mA Theo", border=1)
            pdf.cell(25, 8, "mA Lu", border=1)
            pdf.cell(25, 8, "Erreur %", border=1)
            pdf.cell(49, 8, "Statut", border=1, ln=1)
            pdf.set_font("Arial", "", 9)
            for r in st.session_state.historique:
                pdf.cell(22, 8, clean_txt(str(r.get("Point", ""))), border=1)
                pdf.cell(22, 8, clean_txt(str(r["PV"])), border=1)
                pdf.cell(22, 8, clean_txt(str(r["PV Theo"])), border=1)
                pdf.cell(25, 8, clean_txt(str(r["mA Theo"])), border=1)
                pdf.cell(25, 8, clean_txt(str(r["mA Lu"])), border=1)
                pdf.cell(25, 8, clean_txt(str(r["Erreur %"])), border=1)
                pdf.cell(49, 8, clean_txt(str(r["Statut"])), border=1, ln=1)
            pdf.ln(10)
            pdf.cell(0, 8, clean_txt(f"Conclusion : {len(st.session_state.historique)} points testes."), ln=1)
            pdf.cell(0, 8, clean_txt(f"Signe : {st.session_state.get('signature_nom', technicien)}"), ln=1)
            if st.session_state.signature is not None and st.session_state.signature != b"texte":
                try:
                    import tempfile, os
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tf:
                        tf.write(st.session_state.signature)
                        tf_path = tf.name
                    pdf.image(tf_path, x=10, y=pdf.get_y(), w=60)
                    os.unlink(tf_path)
                except:
                    pass
            pdf_bytes = bytes(pdf.output())
            st.download_button(f"📥 {L['pdf']}", data=pdf_bytes, file_name=f"Rapport_{tag}.pdf", mime="application/pdf", use_container_width=True)
            if st.session_state.photo_plaque is not None:
                st.download_button("📸 Télécharger la Photo de la Plaque (JPG)", data=st.session_state.photo_plaque, file_name=f"Plaque_{tag}.jpg", mime="image/jpeg", use_container_width=True)
            if st.session_state.signature is not None and st.session_state.signature != b"texte":
                st.download_button("✍️ Télécharger la Signature (PNG)", data=st.session_state.signature, file_name=f"Signature_{tag}.png", mime="image/png", use_container_width=True)
        except Exception as e:
            st.warning(f"PDF en maintenance, utilise Excel. Erreur : {e}")
        excel_data = generer_excel()
        st.download_button(f"📥 {L['excel']}", data=excel_data, file_name=f"Historique_{tag}.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
    else:
        st.info(L['ajoute_dabord'])

with tab2:
    st.subheader(f"🔄 {L['conv_p']}")
    mbar = st.number_input(L['val_mbar'], value=500.0)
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
    st.subheader(f"🌡️ {L['conv_t']}")
    tc = st.number_input(L['val_c'], value=100.0)
    st.metric("°F", f"{tc*9/5+32:.1f} °F")
    st.metric("Kelvin", f"{tc+273.15:.2f} K")

with tab3:
    st.subheader(f"📈 {L['courbe']}")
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
    st.subheader(f"📋 {L['hist']} ({len(st.session_state.historique)} tests)")
    if st.session_state.historique:
        st.dataframe(pd.DataFrame(st.session_state.historique), use_container_width=True)
        if st.button(f"🗑️ {L['effacer']}", use_container_width=True):
            st.session_state.historique = []
            st.rerun()
    else:
        st.info(L['aucun'])

# ============ 🎓 ECOLE ============
with tab4:
    st.markdown(f"""
    <div style="background: linear-gradient(90deg, #6C5CE7, #00B894); padding: 16px; border-radius: 12px; color: white; text-align: center;">
    <h2 style="margin:0;">🎓 {L['ecole']}</h2>
    <p style="margin:5px 0 0 0;">De Zéro à Pro - Par André Mavil Njikeu - Douala</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    st.subheader("📚 Programme Complet - 12 Modules")
    modules = [
        ("✅ Module 1 - DISPONIBLE", "C'est quoi le 4-20 mA ?"),
        ("🔒 Module 2 - Bientôt", "C'est quoi un transmetteur ? TT, PT, FT, LT"),
        ("🔒 Module 3 - Bientôt", "PV, LRV, URV, Span - Les 4 mots magiques"),
        ("🔒 Module 4 - Bientôt", "Capteurs : Pt100, Thermocouple, Cellule de pression"),
        ("🔒 Module 5 - Bientôt", "Calibrer avec un Druck, étape par étape"),
        ("🔒 Module 6 - Bientôt", "Lire une plaque de transmetteur"),
        ("🔒 Module 7 - Bientôt", "Branchement 2 fils, 3 fils, 4 fils"),
        ("🔒 Module 8 - Bientôt", "Les erreurs : Zéro, Span, Linéarité"),
        ("🔒 Module 9 - Bientôt", "Débit par DP et Racine Carrée"),
        ("🔒 Module 10 - Bientôt", "Vannes + PID, c'est quoi ?"),
        ("🔒 Module 11 - Bientôt", "HART et Fieldbus"),
        ("🔒 Module 12 - Bientôt", "Les 10 pannes les plus courantes à Douala"),
    ]
    for titre, desc in modules:
        st.write(f"**{titre}** - {desc}")
    st.markdown("---")
    st.subheader(f"📖 {L['module1']}")
    st.write("**Imagine ça, c'est très simple :**")
    st.write("Le transmetteur, c'est comme un **traducteur**. Il voit la température, la pression, le niveau... et il la traduit en **courant électrique** pour que l'automate comprenne.")
    st.write("Et ce langage, c'est le **4-20 mA**.")
    st.markdown("### 🧠 La règle d'or :")
    st.info("**4 mA = 0% = Valeur Minimum**\n\n**12 mA = 50% = Milieu**\n\n**20 mA = 100% = Valeur Maximum**")
    st.write("**Exemple concret :** Transmetteur de Température 0 à 200°C")
    df_ex = pd.DataFrame({"Température": ["0°C (0%)", "50°C (25%)", "100°C (50%)", "150°C (75%)", "200°C (100%)"], "Courant": ["4 mA", "8 mA", "12 mA", "16 mA", "20 mA"]})
    st.table(df_ex)
    st.write("**Pourquoi on commence à 4 mA et pas à 0 mA ?**")
    st.write("1. **Si le fil est coupé** -> 0 mA -> On sait tout de suite qu'il y a un problème ! Si on commençait à 0, on ne saurait pas si c'est 0% ou fil coupé.")
    st.write("2. **Le transmetteur a besoin d'énergie** -> Les 4 mA servent à alimenter le transmetteur lui-même. C'est comme son petit repas.")
    st.write("**Formule à retenir par coeur :**")
    st.code("mA = 4 + (PV - Min) / (Max - Min) x 16")
    st.markdown("---")
    st.subheader("✏️ Petit Quiz - Module 1")
    q1 = st.radio("1. Si un transmetteur 0-10 bar affiche 12 mA, c'est combien ?", ["2.5 bar", "5 bar", "7.5 bar"], key="q1")
    if st.button("Vérifier ma réponse", key="btn_q1"):
        if q1 == "5 bar":
            st.success("✅ BRAVO André ! 12 mA = 50% = 5 bar. Tu as compris !")
        else:
            st.error("❌ Pas encore. Astuce : 12 mA = 50%. 50% de 10 bar = 5 bar. Réessaie !")
    q2 = st.radio("2. Si tu lis 0 mA sur ton Druck, ça veut dire quoi ?", ["C'est 0%", "Fil coupé ou pas d'alimentation", "C'est 100%"], key="q2")
    if st.button("Vérifier", key="btn_q2"):
        if q2 == "Fil coupé ou pas d'alimentation":
            st.success("✅ EXACT ! 0 mA = Problème ! Jamais normal.")
        else:
            st.error("❌ Non. 0 mA = Alarme ! Fil coupé.")
    st.markdown("---")
    st.subheader("🛠️ Exercice Pratique - Avec ton App")
    st.write("Va dans l'onglet **📊 Calibration**, mets :")
    st.write("**PV Min = 0, PV Max = 10 bar, PV = 5 bar**")
    st.write("Combien de mA théorique ton app te donne ?")
    st.write("Si tu as trouvé **12.00 mA**, tu as réussi le Module 1 ! 🎉")
    st.write("Écris-moi : **Module 1 réussi** quand tu as trouvé.")

st.markdown("---")
st.caption("V7.8 Universelle + Ecole - André Mavil Njikeu | Photo + 5 Points + Signature + Ecole | Température - Pression - Débit DP - Niveau")