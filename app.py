import streamlit as st
import math
import pandas as pd
import numpy as np
from datetime import datetime
import io

st.set_page_config(page_title="CALIBRATEUR + ECOLE", page_icon="🎓", layout="centered")

def clean_txt(t):
    t = str(t)
    for e in ["🌡️","🔵","💧","📏","📊","🔄","📈","🛠️","✅","❌","⚠️","ℹ️","🔍","📅","🕐","📍","➕","📄","📥","🗑️","🇫🇷","🇬🇧","🇪🇸","🇵🇹","📸","⚡","🎓","🏫","📚","🏆","❓"]:
        t = t.replace(e, "")
    t = t.replace("°", "deg ").replace("³", "3").replace("²", "2").replace("√", "sqrt ")
    t = t.encode("latin-1", errors="ignore").decode("latin-1")
    return t.strip()

if "historique" not in st.session_state:
    st.session_state.historique = []
if "photo_plaque" not in st.session_state:
    st.session_state.photo_plaque = None
if "scores_qcm" not in st.session_state:
    st.session_state.scores_qcm = {}

langue = st.selectbox("🌍 Langue / Language / Idioma / Lingua", ["🇫🇷 Français", "🇬🇧 English", "🇪🇸 Español", "🇵🇹 Português"])

if "English" in langue:
    L = {"titre": "CALIBRATOR + SCHOOL V7.5 EDITEE V2", "choisis": "Choose your transmitter", "tech": "Technician", "tag": "TAG", "install": "Installation", "test": "Field Test", "applique": "Applied Value", "lu": "Current READ on Druck (mA)", "theo": "THEORETICAL mA", "lu2": "READ mA (Druck)", "ajouter": "Add this test to History", "rapport": "PDF + Excel Reports", "pdf": "Download PDF Report", "excel": "Download Excel File (.xlsx)", "hist": "History", "effacer": "Clear History", "aucun": "No test yet.", "ajoute_dabord": "Add 1 test first.", "form_lin": "Linear Formula : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Flow = K x sqrt(DP)", "croit": "With", "croit2": "mA read, transmitter thinks value is", "au_lieu": "instead of", "bon": "GOOD", "surv": "TO WATCH", "retal": "RE-CALIBRATE", "conv_p": "Pressure Converter", "conv_t": "Temperature Converter", "courbe": "Curve", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Max Flow", "val_mbar": "Value in mbar", "val_c": "Value in C", "kfact": "Auto K-Factor", "photo": "Photo of Transmitter Nameplate", "photo_btn": "Take / Choose a photo of the plate", "photo_ok": "Photo saved !", "photo_del": "Delete photo", "cinq": "5-Point Auto Calibration (0-25-50-75-100%)", "cinq_info": "Enter only the 5 mA READ.", "cinq_btn": "Add the 5 points to History", "point": "Point", "ecole": "LEARN - Andre's School - Real Courses + QCM", "diplome": "Download my Diploma (PDF)"}
    jours = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    mois = ["January","February","March","April","May","June","July","August","September","October","November","December"]
    type_temp, type_press, type_debit, type_niv = "Temperature", "Pressure", "Flow by DP (Square Root)", "Level"
    unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
elif "Español" in langue:
    L = {"titre": "CALIBRADOR + ESCUELA V7.5 EDITADA V2", "choisis": "Elige tu transmisor", "tech": "Técnico", "tag": "TAG", "install": "Instalación", "test": "Prueba en Campo", "applique": "Valor Aplicado", "lu": "Corriente LEIDA en Druck (mA)", "theo": "mA TEORICO", "lu2": "mA LEIDO (Druck)", "ajouter": "Añadir esta prueba al Historial", "rapport": "Informes PDF + Excel", "pdf": "Descargar Informe PDF", "excel": "Descargar Archivo Excel (.xlsx)", "hist": "Historial", "effacer": "Borrar Historial", "aucun": "Sin prueba.", "ajoute_dabord": "Añade primero 1 prueba.", "form_lin": "Formula Lineal : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Caudal = K x raiz(DP)", "croit": "Con", "croit2": "mA leido, el transmisor cree que el valor es", "au_lieu": "en vez de", "bon": "BUENO", "surv": "A VIGILAR", "retal": "RE-CALIBRAR", "conv_p": "Convertidor de Presion", "conv_t": "Convertidor de Temperatura", "courbe": "Curva", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Caudal Max", "val_mbar": "Valor en mbar", "val_c": "Valor en C", "kfact": "Factor K auto", "photo": "Foto de la Placa del Transmisor", "photo_btn": "Tomar / Elegir foto de la placa", "photo_ok": "Foto guardada !", "photo_del": "Borrar foto", "cinq": "Calibracion Auto 5 Puntos (0-25-50-75-100%)", "cinq_info": "Escribe solo los 5 mA LEIDOS.", "cinq_btn": "Añadir los 5 puntos al Historial", "point": "Punto", "ecole": "APRENDER - Escuela de Andre - Cursos Reales + QCM", "diplome": "Descargar mi Diploma (PDF)"}
    jours = ["Lunes","Martes","Miércoles","Jueves","Viernes","Sábado","Domingo"]
    mois = ["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
    type_temp, type_press, type_debit, type_niv = "Temperatura", "Presion", "Caudal por DP (Raiz Cuadrada)", "Nivel"
    unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
elif "Português" in langue:
    L = {"titre": "CALIBRADOR + ESCOLA V7.5 EDITADA V2", "choisis": "Escolha seu transmissor", "tech": "Técnico", "tag": "TAG", "install": "Instalação", "test": "Teste em Campo", "applique": "Valor Aplicado", "lu": "Corrente LIDA no Druck (mA)", "theo": "mA TEORICO", "lu2": "mA LIDO (Druck)", "ajouter": "Adicionar este teste ao Histórico", "rapport": "Relatórios PDF + Excel", "pdf": "Baixar Relatório PDF", "excel": "Baixar Arquivo Excel (.xlsx)", "hist": "Histórico", "effacer": "Limpar Histórico", "aucun": "Nenhum teste.", "ajoute_dabord": "Adicione primeiro 1 teste.", "form_lin": "Formula Linear : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Vazao = K x raiz(DP)", "croit": "Com", "croit2": "mA lido, o transmissor pensa que o valor e", "au_lieu": "em vez de", "bon": "BOM", "surv": "A OBSERVAR", "retal": "RE-CALIBRAR", "conv_p": "Conversor de Pressao", "conv_t": "Conversor de Temperatura", "courbe": "Curva", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Vazao Max", "val_mbar": "Valor em mbar", "val_c": "Valor em C", "kfact": "Fator K auto", "photo": "Foto da Placa do Transmissor", "photo_btn": "Tirar / Escolher foto da placa", "photo_ok": "Foto salva !", "photo_del": "Apagar foto", "cinq": "Calibracao Auto 5 Pontos (0-25-50-75-100%)", "cinq_info": "Digite so os 5 mA LIDOS.", "cinq_btn": "Adicionar os 5 pontos ao Historico", "point": "Ponto", "ecole": "APRENDER - Escola do Andre - Cursos Reais + QCM", "diplome": "Baixar meu Diploma (PDF)"}
    jours = ["Segunda","Terça","Quarta","Quinta","Sexta","Sábado","Domingo"]
    mois = ["Janeiro","Fevereiro","Marco","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"]
    type_temp, type_press, type_debit, type_niv = "Temperatura", "Pressao", "Vazao por DP (Raiz Quadrada)", "Nivel"
    unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
else:
    L = {"titre": "CALIBRATEUR + ECOLE V7.5 EDITEE V2", "choisis": "Choisis ton transmetteur", "tech": "Technicien", "tag": "TAG", "install": "Installation", "test": "Test Terrain", "applique": "Valeur Appliquée", "lu": "Courant LU sur Druck (mA)", "theo": "mA THÉORIQUE", "lu2": "mA LU (Druck)", "ajouter": "Ajouter ce test à l'Historique", "rapport": "Rapports PDF + Excel", "pdf": "Télécharger le Rapport PDF", "excel": "Télécharger le Fichier Excel (.xlsx)", "hist": "Historique", "effacer": "Effacer Historique", "aucun": "Aucun test.", "ajoute_dabord": "Ajoute d'abord 1 test à l'historique.", "form_lin": "Formule Linéaire : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Débit = K x racine(DP)", "croit": "Avec", "croit2": "mA lu, le transmetteur croit que la valeur est", "au_lieu": "au lieu de", "bon": "BON", "surv": "A SURVEILLER", "retal": "A RE-ETALONNER", "conv_p": "Convertisseur Pression", "conv_t": "Convertisseur Température", "courbe": "Courbe", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Débit Max", "val_mbar": "Valeur en mbar", "val_c": "Valeur en °C", "kfact": "K-Facteur auto", "photo": "Photo de la Plaque du Transmetteur", "photo_btn": "Prendre / Choisir une photo de la plaque", "photo_ok": "Photo enregistrée !", "photo_del": "Supprimer la photo", "cinq": "Calibration Auto 5 Points (0-25-50-75-100%)", "cinq_info": "Tu rentres SEULEMENT les 5 mA LUS.", "cinq_btn": "Ajouter les 5 points à l'Historique", "point": "Point", "ecole": "APPRENDRE - L'Ecole de André - Vrais Cours + QCM", "diplome": "Télécharger mon Diplôme (PDF)"}
    jours = ["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"]
    mois = ["Janvier","Fevrier","Mars","Avril","Mai","Juin","Juillet","Aout","Septembre","Octobre","Novembre","Decembre"]
    type_temp, type_press, type_debit, type_niv = "Température", "Pression", "Débit par DP (Racine Carrée)", "Niveau"
    unite_debit_list = ["m³/h", "L/s", "kg/h", "T/h"]

# ============ 📚 VRAIS COURS + QCM ============
COURS = {
"M1": {"titre": "Module 1 : Le Signal 4-20 mA - Le Langage des Transmetteurs",
"cours": """**1. Pourquoi 4-20 mA et pas 0-20 mA ?**
En instrumentation, on ne dit jamais 0-20 mA. On dit 4-20 mA. Pourquoi ?
- Si le fil est coupé, le courant tombe à 0 mA. Avec 0-20 mA, tu ne sais pas si c'est 0% ou fil coupé. Avec 4-20 mA, 0 mA = PANNE, c'est sûr.
- Les 4 mA servent aussi à ALIMENTER le transmetteur en 2 fils. C'est le courant de vie.
- 4 mA = 0% , 12 mA = 50% , 20 mA = 100%. C'est la règle d'or.

**2. La Formule à connaître par coeur :**
mA = 4 + (PV - Min) / (Max - Min) x 16
Exemple concret à Douala : Transmetteur 0-10 bar. Tu appliques 5 bar.
mA = 4 + (5-0)/(10-0) x 16 = 4 + 0.5 x 16 = 4 + 8 = 12.00 mA
Si tu lis 12.00 mA, c'est PARFAIT. Si tu lis 12.30 mA, erreur = (12.30-12)/16 = 1.87% -> A RE-ETALONNER.

**3. Tableau à retenir :**
0% = 4 mA | 25% = 8 mA | 50% = 12 mA | 75% = 16 mA | 100% = 20 mA
Astuce : Chaque 25% = +4 mA. Tu peux vérifier sans calculatrice.

**4. Erreur classique :**
Un débutant voit 0 mA et dit 'la pression est à 0'. NON. 0 mA = fil coupé, fusible, 24V absent. Toujours vérifier l'alimentation AVANT de changer le transmetteur.""",
"qcm": [
{"q": "Q1 - Un transmetteur 0-10 bar affiche 12 mA. Quelle est la pression ?", "options": ["A) 0 bar", "B) 5 bar", "C) 10 bar", "D) 2.5 bar"], "rep": "B) 5 bar", "expl": "12 mA = 50%. 50% de 10 bar = 5 bar. Formule : 4 + 0.5x16 = 12 mA."},
{"q": "Q2 - Tu lis 0.00 mA sur ton Druck. Qu'est-ce que ça veut dire ?", "options": ["A) La pression est à 0", "B) Le transmetteur est parfait", "C) Fil coupé ou pas de 24V", "D) Il faut faire le Zéro"], "rep": "C) Fil coupé ou pas de 24V", "expl": "0 mA n'est JAMAIS une mesure. C'est une panne d'alimentation ou de câble. Vérifie 24V et fusible."},
{"q": "Q3 - Transmetteur 0-200°C. Tu appliques 100°C. Quel mA théorique ?", "options": ["A) 4 mA", "B) 8 mA", "C) 12 mA", "D) 20 mA"], "rep": "C) 12 mA", "expl": "100°C = 50% de 200°C. 50% = 12 mA. Toujours."}
]},
"M2": {"titre": "Module 2 : TT - PT - FT - LT - Savoir Lire un TAG",
"cours": """**1. Le TAG, c'est la carte d'identité :**
Ex : PT-1001. 1ère lettre = ce qu'il mesure. 2ème lettre = T = Transmetteur.
- TT = Temperature Transmitter
- PT = Pressure Transmitter
- FT = Flow Transmitter (Débit)
- LT = Level Transmitter (Niveau)
- Les chiffres = numéro de boucle, ex 1001 = zone 10, boucle 01.

**2. Le Transmetteur a 3 parties :**
- CAPTEUR = le nez. Il sent la pression, la température.
- ELECTRONIQUE = le cerveau. Il convertit en 4-20 mA.
- SORTIE = la bouche. Elle parle à l'automate en 4-20 mA.
Si le nez est bouché, le cerveau dit n'importe quoi.

**3. Exemple de Douala :**
Tu arrives sur un bac. Tu vois LT-3002. Tu sais déjà : c'est un Niveau, boucle 3002, sans même ouvrir la doc. C'est ça être pro.
Ne confonds pas : FT = Débit, pas Température. TT = Température.

**4. Erreur classique :**
On change un PT par un TT parce que 'ça ressemble'. Résultat : l'automate reçoit une température alors qu'il attend une pression. Toujours vérifier le TAG sur la plaque AVANT de démonter.""",
"qcm": [
{"q": "Q1 - Que veut dire FT-2005 ?", "options": ["A) Transmetteur de Température", "B) Transmetteur de Débit", "C) Transmetteur de Pression", "D) Transmetteur de Niveau"], "rep": "B) Transmetteur de Débit", "expl": "F = Flow = Débit. T = Transmetteur. FT = Débit."},
{"q": "Q2 - Quelle partie du transmetteur convertit en 4-20 mA ?", "options": ["A) Le capteur", "B) Le câble", "C) L'électronique", "D) La vanne"], "rep": "C) L'électronique", "expl": "Capteur = sent, Electronique = convertit, Sortie = envoie."},
{"q": "Q3 - Tu vois LT-1001 sur un réservoir. Tu sais que c'est :", "options": ["A) Une pression", "B) Un débit", "C) Un niveau", "D) Une température"], "rep": "C) Un niveau", "expl": "L = Level = Niveau."}
]},
"M3": {"titre": "Module 3 : PV - LRV - URV - SPAN - Le Range",
"cours": """**1. Les 4 mots à ne plus confondre :**
- PV = Process Value = la vraie valeur en ce moment. Ex : la pression réelle = 5.2 bar.
- LRV = Lower Range Value = valeur pour 4 mA. Ex : 0 bar.
- URV = Upper Range Value = valeur pour 20 mA. Ex : 10 bar.
- SPAN = URV - LRV = l'étendue. Ex : 10 - 0 = 10 bar.

**2. Pourquoi c'est important ?**
Si tu changes le Range dans le transmetteur sans prévenir l'automate, tout est faux.
Exemple : Transmetteur réglé 0-10 bar, mais automate croit 0-16 bar. Tu appliques 5 bar, transmetteur envoie 12 mA, automate croit 8 bar. ERREUR de 3 bar !

**3. Exercice :**
LRV = 0, URV = 5 m. SPAN = ?
Réponse : 5 - 0 = 5 m. Si PV = 2.5 m, c'est 50% donc 12 mA.

**4. Erreur classique à Douala :**
On monte un transmetteur 0-16 bar à la place d'un 0-10 bar 'parce qu'on n'avait que ça'. Sans re-ranger, la mesure est fausse de 60%. Toujours vérifier LRV/URV sur la plaque et dans l'automate.""",
"qcm": [
{"q": "Q1 - LRV = 0 bar, URV = 10 bar. SPAN = ?", "options": ["A) 0 bar", "B) 5 bar", "C) 10 bar", "D) 20 bar"], "rep": "C) 10 bar", "expl": "SPAN = URV - LRV = 10 - 0 = 10 bar."},
{"q": "Q2 - PV = 2.5 m sur un LT 0-5 m. Quel mA ?", "options": ["A) 4 mA", "B) 8 mA", "C) 12 mA", "D) 20 mA"], "rep": "C) 12 mA", "expl": "2.5 m = 50% de 5 m. 50% = 12 mA."},
{"q": "Q3 - Si tu changes le Range sans prévenir l'automate, que se passe-t-il ?", "options": ["A) Rien, c'est automatique", "B) La mesure devient fausse", "C) Le transmetteur grille", "D) Le 24V coupe"], "rep": "B) La mesure devient fausse", "expl": "Transmetteur et automate doivent avoir le MÊME Range. Sinon, l'automate interprète mal le 4-20 mA."}
]},
"M4": {"titre": "Module 4 : Pt100 - Thermocouple - Cellule",
"cours": """**1. Pt100 : le précis**
- C'est une résistance qui change avec la température. A 0°C, elle fait 100 Ohms. D'où le nom Pt100 (Platine 100 Ohms).
- Plage : -50 à +200°C. Très précis, +/- 0.5°C.
- Utilisé pour : cuves, eau, produits alimentaires, climatisation.
- En 3 fils, on compense la résistance du câble. En 2 fils, petite erreur si câble long.

**2. Thermocouple Type K : le costaud**
- 2 métaux différents soudés. Quand ça chauffe, ça crée des millivolts.
- Plage : -200 à +1200°C. Moins précis, mais supporte le four.
- Utilisé pour : four, chaudière, brûleur, échappement.
- Attention : polarité + / -. Si tu inverses, la température baisse quand ça chauffe !

**3. Cellule de Pression :**
- Une membrane qui se déforme avec la pression. La déformation devient 4-20 mA.
- Si la membrane est bouchée par du produit, la mesure est fausse. Il faut purger.

**4. Comment choisir ?**
Température douce et précise -> Pt100. Température très chaude -> Thermocouple K. Pression -> Cellule.
Exemple : Four à 600°C -> Thermocouple K, JAMAIS Pt100, il fondrait.""",
"qcm": [
{"q": "Q1 - A 0°C, un Pt100 fait combien d'Ohms ?", "options": ["A) 0 Ohm", "B) 50 Ohms", "C) 100 Ohms", "D) 1000 Ohms"], "rep": "C) 100 Ohms", "expl": "Pt = Platine, 100 = 100 Ohms à 0°C."},
{"q": "Q2 - Pour un four à 600°C, tu choisis :", "options": ["A) Pt100", "B) Thermocouple Type K", "C) Cellule de pression", "D) Rien"], "rep": "B) Thermocouple Type K", "expl": "600°C > 200°C, le Pt100 ne supporte pas. Il faut un thermocouple K."},
{"q": "Q3 - Tu inverses + / - d'un thermocouple. Que se passe-t-il ?", "options": ["A) Rien", "B) La température affichée baisse quand ça chauffe", "C) Ça grille", "D) Ça fait 20 mA"], "rep": "B) La température affichée baisse quand ça chauffe", "expl": "Polarité inversée = signal inversé. Classique sur le terrain."}
]},
"M5": {"titre": "Module 5 : Calibrer avec le Druck - La Méthode Pro en 5 Étapes",
"cours": """**1. Le matériel :**
- Calibrateur Druck (ou équivalent) : il envoie une pression précise et lit le mA.
- Multimètre en série pour lire le mA si pas de Druck.
- Clés, chiffons, fiche de calibration.

**2. Les 5 Étapes - Ne saute AUCUNE :**
ETAPE 1 - ISOLE : Ferme les vannes, mets le process en manuel. Sinon tu perturbes l'usine.
ETAPE 2 - BRANCHE : Branche le Druck sur la prise de pression, et le mA en série.
ETAPE 3 - 0% : Applique LRV. Ex 0 bar. Tu dois lire 4.00 mA. Si 4.30 mA, note l'erreur.
ETAPE 4 - 50% : Applique milieu. Ex 5 bar. Tu dois lire 12.00 mA.
ETAPE 5 - 100% : Applique URV. Ex 10 bar. Tu dois lire 20.00 mA.
Puis redescends : 75%, 25%, 0% pour vérifier l'hystérésis.

**3. Jugement :**
Erreur <= 0.5% = BON, tu signes.
Erreur 0.5 à 1% = A SURVEILLER, tu notes et tu préviens.
Erreur > 1% = A RE-ETALONNER, tu fais Zéro puis Span.

**4. Erreur classique :**
Calibrer sans isoler. Tu envoies 10 bar dans le process, la vanne s'ouvre, le bac déborde. A Douala, ça arrive. Toujours : MANUEL + VANNES FERMEES avant.""",
"qcm": [
{"q": "Q1 - Avant de calibrer, la 1ère chose à faire ?", "options": ["A) Brancher le Druck", "B) Isoler et mettre en manuel", "C) Faire le Zéro", "D) Appliquer 10 bar"], "rep": "B) Isoler et mettre en manuel", "expl": "Sinon tu perturbes le process et tu peux créer un accident."},
{"q": "Q2 - Tu appliques 0 bar, tu lis 4.30 mA. Erreur = ?", "options": ["A) 0%", "B) 1.87%", "C) 0.30%", "D) 4.30%"], "rep": "B) 1.87%", "expl": "Erreur = (4.30-4.00)/16 x 100 = 1.87%. Donc A RE-ETALONNER."},
{"q": "Q3 - Erreur de 0.3%, tu décides :", "options": ["A) A RE-ETALONNER", "B) BON, tu signes", "C) A SURVEILLER", "D) Tu changes le transmetteur"], "rep": "B) BON, tu signes", "expl": "0.3% < 0.5% = BON."}
]},
"M6": {"titre": "Module 6 : Lire une Plaque - Ne te fais plus avoir",
"cours": """**1. Ce que tu DOIS lire sur chaque plaque :**
- TAG : ex PT-1001
- RANGE : ex 0-10 bar (LRV-URV)
- OUTPUT : 4-20 mA
- SUPPLY : 24 VDC (alimentation)
- SERIAL : numéro de série pour la traçabilité
- MODEL : ex Rosemount, Yokogawa, Endress...

**2. La Photo :**
Toujours photo AVANT de démonter. Pourquoi ? Si la plaque est effacée après, tu as la preuve. Et dans le rapport, c'est pro.
Dans cette app, tu fais la photo et elle part dans le rapport.

**3. Les pièges :**
- Plaque 0-16 bar montée sur un process 0-10 bar : l'automate croit 0-10, c'est faux.
- Alimentation 24V mais tu donnes 12V : le transmetteur marche à moitié, il sature à 15 mA.
- OUTPUT 0-10V confondu avec 4-20 mA : si tu branches un volt sur un mA, tu lis n'importe quoi.

**4. Exercice terrain :**
Tu arrives, plaque illisible. Que fais-tu ? Tu cherches la doc, le TAG sur le plan, tu ne devines JAMAIS le Range. Deviner = erreur garantie.""",
"qcm": [
{"q": "Q1 - Sur la plaque, SUPPLY 24 VDC veut dire :", "options": ["A) La sortie est 24V", "B) L'alimentation doit être 24V", "C) Le Range est 24 bar", "D) Le TAG est 24"], "rep": "B) L'alimentation doit être 24V", "expl": "SUPPLY = alimentation. Si tu mets 12V, ça ne marche pas bien."},
{"q": "Q2 - Pourquoi faire la photo de la plaque AVANT ?", "options": ["A) Pour Instagram", "B) Preuve + traçabilité si plaque effacée", "C) Pour le chef", "D) Ce n'est pas utile"], "rep": "B) Preuve + traçabilité si plaque effacée", "expl": "C'est la preuve de ce que tu as calibré. Pro = photo."},
{"q": "Q3 - Plaque OUTPUT 0-10V, tu branches un milliampèremètre. Que se passe-t-il ?", "options": ["A) Tu lis le bon mA", "B) Tu lis n'importe quoi", "C) Ça grille le Druck", "D) Rien"], "rep": "B) Tu lis n'importe quoi", "expl": "0-10V n'est pas 4-20 mA. Il faut un voltmètre, pas un milliampèremètre."}
]},
"M7": {"titre": "Module 7 : 2 Fils - 3 Fils - 4 Fils - Le Câblage",
"cours": """**1. 2 Fils - Le plus courant (90% des cas) :**
Même paire de fils = Alimentation 24V + Signal 4-20 mA.
C'est une BOUCLE. Le courant part du 24V, passe dans le transmetteur, revient à l'automate.
Avantage : simple, 2 fils seulement.
Schéma : +24V -> Transmetteur -> Automate -> 0V.

**2. 3 Fils :**
1 fil = Alim +, 1 fil = Alim -, 1 fil = Signal. Utilisé pour Pt100 3 fils pour compenser le câble.

**3. 4 Fils :**
2 fils = Alim 220V ou 24V séparée, 2 fils = Signal 4-20 mA. Utilisé pour gros transmetteurs qui consomment beaucoup.

**4. Comment tester une boucle 2 fils ?**
Tu mets ton multimètre en série en mA. Tu dois lire 4-20 mA. Si 0 mA, boucle ouverte. Si 24 mA, boucle en court-circuit ou transmetteur en défaut.
Ne jamais mettre le multimètre en parallèle en mode mA, tu fais un court-circuit.""",
"qcm": [
{"q": "Q1 - En 2 fils, les 2 fils servent à :", "options": ["A) Alim seulement", "B) Signal seulement", "C) Alim + Signal en même temps", "D) Rien"], "rep": "C) Alim + Signal en même temps", "expl": "C'est la boucle 4-20 mA. 2 fils = alim + signal."},
{"q": "Q2 - Pour mesurer le mA d'une boucle, tu mets le multimètre :", "options": ["A) En parallèle en Volts", "B) En série en mA", "C) En parallèle en mA", "D) N'importe où"], "rep": "B) En série en mA", "expl": "En parallèle en mA = court-circuit. Toujours en série."},
{"q": "Q3 - Tu lis 0 mA sur une boucle 2 fils. C'est :", "options": ["A) 0%", "B) Boucle ouverte / fil coupé", "C) 100%", "D) Normal"], "rep": "B) Boucle ouverte / fil coupé", "expl": "0 mA = pas de courant = boucle ouverte."}
]},
"M8": {"titre": "Module 8 : Zéro - Span - Linéarité - Diagnostiquer comme un Pro",
"cours": """**1. Les 3 types d'erreurs :**
- ERREUR DE ZERO : Tout est décalé pareil. Ex : à 0 bar tu lis 4.50 mA (au lieu de 4.00), à 10 bar tu lis 20.50 mA (au lieu de 20.00). Décalage = +0.50 mA partout.
- ERREUR DE SPAN : Le bas est bon, le haut est faux. Ex : à 0 bar 4.00 mA (bon), à 10 bar 19.00 mA (au lieu de 20.00). L'étendue est trop petite.
- ERREUR DE LINEARITE : Le milieu est tordu. Ex : 0% bon, 100% bon, mais 50% = 11.00 mA au lieu de 12.00 mA. Le transmetteur est fatigué, souvent à changer.

**2. Ordre de réglage - NE JAMAIS INVERSER :**
1. D'abord le ZERO (à 0%)
2. Puis le SPAN (à 100%)
3. Revérifie le ZERO, car le SPAN a pu le bouger un peu. Refais 2-3 fois.
Si tu fais SPAN avant ZERO, tu tournes en rond.

**3. Exemple :**
Tu lis 4.50 mA à 0 bar et 20.50 mA à 10 bar. C'est quoi ? ZERO. Tu baisses le Zéro de 0.50 mA. Après, tu dois avoir 4.00 et 20.00.

**4. Quand changer le transmetteur ?**
Si après Zéro + Span, le milieu reste faux (linéarité), le capteur est mort. Ne perds pas 2 heures, change-le.""",
"qcm": [
{"q": "Q1 - 4.50 mA à 0 bar et 20.50 mA à 10 bar. C'est une erreur de :", "options": ["A) Span", "B) Zéro", "C) Linéarité", "D) Câble"], "rep": "B) Zéro", "expl": "Décalage de +0.50 partout = Zéro."},
{"q": "Q2 - 4.00 mA à 0 bar (bon) et 19.00 mA à 10 bar (faux). C'est :", "options": ["A) Zéro", "B) Span", "C) Linéarité", "D) Alimentation"], "rep": "B) Span", "expl": "Bas bon, haut faux = Span."},
{"q": "Q3 - Dans quel ordre on règle ?", "options": ["A) Span puis Zéro", "B) Zéro puis Span", "C) Milieu d'abord", "D) Au hasard"], "rep": "B) Zéro puis Span", "expl": "Toujours Zéro d'abord, puis Span, puis revérifie Zéro."}
]},
"M9": {"titre": "Module 9 : Débit par DP - La Racine Carrée",
"cours": """**1. Le principe :**
On met un diaphragme (une plaque avec un trou) dans la tuyauterie. Quand le fluide passe, ça crée une Différence de Pression (DP).
Plus le débit est grand, plus la DP est grande. Mais pas en ligne droite : c'est une RACINE CARREE.

**2. La Formule :**
Débit = K x Racine(DP)
K = Débit Max / Racine(DP Max)
Exemple : Débit Max = 100 m3/h pour DP Max = 500 mbar. K = 100 / Racine(500) = 100 / 22.36 = 4.47.
Si DP = 125 mbar, Débit = 4.47 x Racine(125) = 4.47 x 11.18 = 50 m3/h.
Vérifie : 125 mbar = 25% de DP Max, mais Débit = 50% du Max. C'est la racine !

**3. La règle magique :**
DP x 4 = Débit x 2. Parce que Racine(4) = 2.
DP / 4 = Débit / 2.
Exemple : DP passe de 100 à 400 mbar (x4), Débit passe de 20 à 40 m3/h (x2). Pas x4 !

**4. Erreur classique :**
Un débutant voit DP à 50% et dit Débit à 50%. FAUX. DP à 50% = Débit à 70.7% car Racine(0.5) = 0.707.
Sur le terrain, utilise cette app : tu rentres DP, elle te donne le Débit.""",
"qcm": [
{"q": "Q1 - DP x 4, le Débit fait ?", "options": ["A) x 4", "B) x 2", "C) x 8", "D) Ne change pas"], "rep": "B) x 2", "expl": "Racine(4) = 2. Donc Débit x2."},
{"q": "Q2 - Débit Max 100 m3/h pour DP Max 500 mbar. DP = 125 mbar, Débit = ?", "options": ["A) 25 m3/h", "B) 50 m3/h", "C) 75 m3/h", "D) 100 m3/h"], "rep": "B) 50 m3/h", "expl": "125 = 25% de DP, Racine(0.25)=0.5, donc 50% de Débit = 50 m3/h."},
{"q": "Q3 - DP à 50%, Débit à ?", "options": ["A) 50%", "B) 70.7%", "C) 25%", "D) 100%"], "rep": "B) 70.7%", "expl": "Racine(0.5) = 0.707 = 70.7%. C'est le piège classique."}
]},
"M10": {"titre": "Module 10 : Vannes - PID - La Boucle Complète",
"cours": """**1. La boucle complète :**
Transmetteur MESURE -> Régulateur PID REFLECHIT -> Vanne AGIT.
Exemple : Cuve de niveau. LT mesure 2.5 m. Régulateur voit consigne 3.0 m. Il ouvre la vanne d'entrée pour monter le niveau.

**2. PID :**
- P = Proportionnel : Plus l'erreur est grande, plus on agit fort. Ex : Erreur 1 m -> Vanne ouvre 50%.
- I = Intégral : Si l'erreur dure longtemps, on corrige petit à petit pour annuler l'erreur restante.
- D = Dérivé : On anticipe. Si le niveau monte trop vite, on freine avant de dépasser.
En simple : P = force, I = patience, D = anticipation.

**3. Vanne :**
- Vanne TOR : Tout Ouvert / Tout Fermé. Comme un interrupteur.
- Vanne de Réglage : Elle s'ouvre 0-100% progressivement. C'est elle qu'on utilise avec PID.
- Si la vanne est bloquée à 50% alors que le régulateur demande 80%, le problème n'est pas le transmetteur, c'est la vanne ou l'air.

**4. Dépannage :**
Le niveau ne monte pas alors que le transmetteur est bon ? Vérifie : 1) La vanne est-elle en AUTO ? 2) Y a-t-il de l'air 4-6 bar pour la vanne ? 3) La vanne est-elle bloquée manuellement ?""",
"qcm": [
{"q": "Q1 - Dans une boucle, qui AGIT ?", "options": ["A) Le transmetteur", "B) Le régulateur", "C) La vanne", "D) Le Druck"], "rep": "C) La vanne", "expl": "Transmetteur = Mesure, Régulateur = Réfléchit, Vanne = Agit."},
{"q": "Q2 - Que fait le P dans PID ?", "options": ["A) Anticipe", "B) Agit proportionnellement à l'erreur", "C) Corrige lentement", "D) Rien"], "rep": "B) Agit proportionnellement à l'erreur", "expl": "P = Proportionnel. Grande erreur = grande action."},
{"q": "Q3 - Le niveau ne monte pas, transmetteur BON. Tu vérifies d'abord :", "options": ["A) Tu changes le transmetteur", "B) Vanne en AUTO + Air + Blocage", "C) Tu changes le Druck", "D) Tu fais le Zéro"], "rep": "B) Vanne en AUTO + Air + Blocage", "expl": "Si le transmetteur est bon, le problème est après : vanne, air, manuel."}
]},
"M11": {"titre": "Module 11 : HART - Fieldbus - Le Transmetteur qui Parle",
"cours": """**1. 4-20 mA classique :**
Il ne dit qu'un chiffre : 12 mA = 5 bar. C'est tout. Il ne dit pas son TAG, son Range, s'il est malade.

**2. HART :**
C'est 4-20 mA + des phrases par-dessus. Avec un communicateur HART, tu peux :
- Lire le TAG, le Range, le diagnostic
- Changer le Range SANS démonter le transmetteur
- Voir : 'Capteur en défaut', 'Température électronique trop haute'
C'est comme si le transmetteur t'envoyait un SMS en plus du chiffre.
Attention : HART ne remplace pas le 4-20 mA, il s'ajoute dessus.

**3. Fieldbus (Foundation Fieldbus / Profibus) :**
Là, plus de 4-20 mA. Tout le monde parle sur le même câble, comme un groupe WhatsApp.
Avantage : beaucoup d'infos, câblage réduit.
Inconvénient : plus complexe, il faut être formé, et si le câble coupe, tout le segment tombe.

**4. Sur le terrain à Douala :**
90% c'est encore 4-20 mA + HART. Fieldbus, c'est pour les nouvelles usines. Apprends d'abord HART, c'est ce qui te fera gagner du temps.""",
"qcm": [
{"q": "Q1 - Avec HART, tu peux :", "options": ["A) Changer le Range sans démonter", "B) Supprimer le 4-20 mA", "C) Faire le café", "D) Rien de plus"], "rep": "A) Changer le Range sans démonter", "expl": "HART = 4-20 mA + communication. Tu changes Range, TAG, diagnostics."},
{"q": "Q2 - Fieldbus, c'est :", "options": ["A) Un seul câble pour plusieurs appareils qui parlent", "B) Un 4-20 mA classique", "C) Un thermocouple", "D) Une vanne"], "rep": "A) Un seul câble pour plusieurs appareils qui parlent", "expl": "Comme un groupe WhatsApp, tout le monde sur le même câble."},
{"q": "Q3 - Le 4-20 mA classique ne dit que :", "options": ["A) Le TAG", "B) Un chiffre (le mA)", "C) Le diagnostic", "D) Le Range"], "rep": "B) Un chiffre (le mA)", "expl": "4-20 mA = juste un chiffre. HART ajoute les phrases."}
]},
"M12": {"titre": "Module 12 : Les 10 Pannes de Douala - Le Dépannage Rapide",
"cours": """**La Méthode : Avant de dire 'transmetteur mort', vérifie TOUJOURS dans cet ordre : ALIM -> CABLE -> VANNES -> PURGE.**

**Les 10 Pannes :**
1. FIL COUPE - 0 mA. Vérifie câble, boîte de jonction, humidité.
2. 24V MANQUANT - 0 mA. Vérifie fusible, alimentation, disjoncteur.
3. VANNE FERMEE - Le transmetteur lit 0 alors que le process tourne. Vérifie les vannes d'isolement.
4. IMPULSION BOUCHEE - La pression n'arrive pas au transmetteur. Purge la ligne.
5. HUMIDITE - Douala = pluie + humidité. Eau dans la boîte = faux contacts, mA qui saute.
6. MAUVAIS RANGE - Transmetteur 0-16 bar à la place de 0-10 bar. Mesure fausse de 60%.
7. POLARITE INVERSEE - + / - inversés. Le transmetteur ne démarre pas ou mA inversé.
8. AIR DANS LA LIGNE - Pour les liquides, bulle d'air = mesure qui danse. Purge.
9. ZERO QUI BOUGE - Transmetteur qui dérive avec la chaleur. Refais Zéro, si ça recommence, change-le.
10. OUBLI REMISE EN SERVICE - Tu as calibré, mais tu as oublié de rouvrir les vannes et remettre en AUTO. L'usine t'appelle 10 minutes après.

**Règle d'Or :**
Un bon dépanneur ne change jamais un transmetteur avant d'avoir vérifié Alim, Câble, Vannes, Purge. 80% des 'transmetteurs morts' ne sont pas morts, c'est juste une vanne fermée ou un fusible.""",
"qcm": [
{"q": "Q1 - Tu lis 0 mA. Tu vérifies en 1er :", "options": ["A) Tu changes le transmetteur", "B) Alim 24V + Fusible + Câble", "C) Tu fais le Span", "D) Tu changes la vanne"], "rep": "B) Alim 24V + Fusible + Câble", "expl": "0 mA = panne alim/câble dans 80% des cas. Jamais changer d'abord."},
{"q": "Q2 - La mesure danse, saute tout le temps à Douala. C'est souvent :", "options": ["A) Le Range", "B) Humidité / Eau dans la boîte", "C) Le thermocouple", "D) Le PID"], "rep": "B) Humidité / Eau dans la boîte", "expl": "Douala = humidité. Eau = faux contacts = mA qui saute."},
{"q": "Q3 - Après calibration, tu dois TOUJOURS :", "options": ["A) Partir vite", "B) Rouvrir les vannes + Remettre en AUTO", "C) Couper le 24V", "D) Fermer les vannes"], "rep": "B) Rouvrir les vannes + Remettre en AUTO", "expl": "Oubli classique : on laisse en manuel, l'usine appelle."}
]},
}

st.title(f"🛠️ {L['titre']}")
st.caption("André Mavil Njikeu - Calibrateur + Ecole | Température - Pression - Débit DP - Niveau")
st.subheader(f"1️⃣ {L['choisis']}")
type_tx = st.selectbox(L['choisis'], [f"🌡️ {type_temp}", f"🔵 {type_press}", f"💧 {type_debit}", f"📏 {type_niv}"], label_visibility="collapsed")

if type_temp in type_tx:
    type_clean = "Temperature"; unite_pv = "°C"; pv_min_def, pv_max_def, pv_app_def = 0.0, 200.0, 100.0; label_pv = type_temp; emoji = "🌡️"; is_dp = False; tag_def = "TT-1001"; couleur1, couleur2 = "#FF4B4B", "#FF8C00"
elif type_press in type_tx:
    type_clean = "Pression"; unite_pv = "bar"; pv_min_def, pv_max_def, pv_app_def = 0.0, 10.0, 5.0; label_pv = type_press; emoji = "🔵"; is_dp = False; tag_def = "PT-1001"; couleur1, couleur2 = "#007BFF", "#00C6FF"
elif type_debit in type_tx:
    type_clean = "Debit DP"; unite_pv = "mbar"; pv_min_def, pv_max_def, pv_app_def = 0.0, 500.0, 125.0; label_pv = "DP"; emoji = "💧"; is_dp = True; tag_def = "FT-1001"; couleur1, couleur2 = "#00B894", "#00CEC9"
else:
    type_clean = "Niveau"; unite_pv = "m"; pv_min_def, pv_max_def, pv_app_def = 0.0, 5.0, 2.5; label_pv = type_niv; emoji = "📏"; is_dp = False; tag_def = "LT-1001"; couleur1, couleur2 = "#6C5CE7", "#A29BFE"

maintenant = datetime.now()
date_texte = f"{jours[maintenant.weekday()]} {maintenant.day} {mois[maintenant.month-1]} {maintenant.year}"
heure_texte = maintenant.strftime("%H:%M:%S")
st.markdown(f"""<div style="background: linear-gradient(90deg, {couleur1}, {couleur2}); padding: 14px 18px; border-radius: 12px; color: white; text-align: center; font-size: 17px; font-weight: bold; margin-bottom: 5px;">📅 {date_texte} &nbsp; | &nbsp; 🕐 {heure_texte} &nbsp; | &nbsp; 📍 Douala</div><div style="text-align:center; font-size:13px; color:{couleur1}; font-weight:bold; margin-bottom:10px;">{emoji} {type_tx}</div>""", unsafe_allow_html=True)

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

tab1, tab2, tab3, tab4 = st.tabs(["📊 Calibration", "🔄 Convertisseur", "📈 Courbe & Historique", "🎓 Apprendre + Diplôme"])

def generer_excel():
    df_h = pd.DataFrame(st.session_state.historique)
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df_h.to_excel(writer, index=False, sheet_name="Calibration")
        infos = pd.DataFrame({"Info": ["Technicien", "TAG", "Type", "PV Min", "PV Max", "Date"], "Valeur": [technicien, tag, type_clean, pv_min, pv_max, datetime.now().strftime("%d/%m/%Y %H:%M")]})
        infos.to_excel(writer, index=False, sheet_name="Infos")
    buffer.seek(0)
    return buffer.getvalue()

def generer_diplome(nom, score):
    from fpdf import FPDF
    pdf = FPDF(orientation="L", unit="mm", format="A4")
    pdf.add_page()
    pdf.set_fill_color(108, 92, 231); pdf.rect(0, 0, 297, 210, "F")
    pdf.set_fill_color(255, 255, 255); pdf.rect(8, 8, 281, 194, "F")
    pdf.set_text_color(108, 92, 231); pdf.set_font("Arial", "B", 32); pdf.cell(0, 25, clean_txt("DIPLOME"), ln=1, align="C")
    pdf.set_font("Arial", "", 16); pdf.cell(0, 10, clean_txt("ECOLE D'INSTRUMENTATION DE DOUALA - VRAIS COURS + QCM"), ln=1, align="C")
    pdf.set_font("Arial", "", 13); pdf.cell(0, 10, clean_txt("Decerne a :"), ln=1, align="C")
    pdf.set_text_color(0, 0, 0); pdf.set_font("Arial", "B", 28); pdf.cell(0, 18, clean_txt(nom.upper()), ln=1, align="C")
    pdf.set_font("Arial", "", 14); pdf.cell(0, 10, clean_txt("Pour avoir reussi les 12 Modules avec QCM :"), ln=1, align="C")
    pdf.set_font("Arial", "", 11); pdf.cell(0, 7, clean_txt("4-20 mA | TT PT FT LT | PV LRV URV SPAN | Pt100 Thermocouple"), ln=1, align="C")
    pdf.cell(0, 7, clean_txt("Calibration Druck | Plaque | 2 fils | Zero Span Linearite | Debit DP"), ln=1, align="C")
    pdf.cell(0, 7, clean_txt("Vannes PID | HART Fieldbus | 10 Pannes de Douala"), ln=1, align="C")
    pdf.ln(5); pdf.set_font("Arial", "B", 16); pdf.set_text_color(0, 184, 148)
    mention = "TRES BIEN" if score >= 30 else ("BIEN" if score >= 20 else "PASSABLE")
    pdf.cell(0, 10, clean_txt(f"MENTION : {mention} - Score QCM : {score} / 36"), ln=1, align="C")
    pdf.set_text_color(0, 0, 0); pdf.set_font("Arial", "", 12)
    pdf.cell(0, 10, clean_txt(f"Douala, le {datetime.now().strftime('%d/%m/%Y')}"), ln=1, align="C")
    pdf.cell(0, 8, clean_txt(f"Fondateur : Andre Mavil Njikeu"), ln=1, align="C")
    pdf.cell(0, 8, clean_txt(f"Signature : {nom}"), ln=1, align="C")
    return bytes(pdf.output())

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
        debit_max = 0; k = 0; st.info(L['form_lin'])
    st.markdown("---")
    st.subheader(f"⚡ {L['cinq']}")
    st.info(L['cinq_info'])
    pourcents = [0, 25, 50, 75, 100]
    lignes_5 = []
    for i, pct in enumerate(pourcents):
        if is_dp:
            pv_point = (pct / 100) * pv_max; pv_theo_point = k * math.sqrt(pv_point) if pv_point >= 0 else 0; ma_theo_point = 4 + (pv_point / pv_max * 16) if pv_max > 0 else 4
        else:
            pv_point = pv_min + (pct / 100) * (pv_max - pv_min); pv_theo_point = pv_point; ma_theo_point = 4 + (pct / 100) * 16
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
        if max_err <= 0.5: st.success(f"✅ {L['bon']} - Erreur Max : {max_err:.2f}%")
        elif max_err <= 1.0: st.warning(f"⚠️ {L['surv']} - Erreur Max : {max_err:.2f}%")
        else: st.error(f"❌ {L['retal']} - Erreur Max : {max_err:.2f}%")
        if st.button(f"➕ {L['cinq_btn']}", use_container_width=True):
            for lig in lignes_5: st.session_state.historique.append(lig)
            st.success(f"✅ 5 points ajoutés ! Total : {len(st.session_state.historique)} tests")
    st.markdown("---")
    st.subheader(f"3️⃣ {L['test']} - 1 Point")
    a, b = st.columns(2)
    with a: pv_mesure = st.number_input(f"{label_pv} ({unite_pv})", value=pv_app_def, key="pv1pt")
    with b: ma_lu = st.number_input(L['lu'], value=12.00, min_value=0.0, max_value=25.0, key="malu1pt")
    if is_dp:
        pv_theo = k * math.sqrt(pv_mesure) if pv_mesure >= 0 else 0; label_theo = "DÉBIT THÉORIQUE"; unite_theo = unite_debit; ma_theo = 4 + (pv_mesure / pv_max * 16) if pv_max > 0 else 4; dp_est = ((ma_lu - 4) / 16 * pv_max) if ma_lu >= 4 else 0; pv_estime = k * math.sqrt(dp_est) if dp_est >= 0 else 0
    else:
        span = pv_max - pv_min; ma_theo = 4 + ((pv_mesure - pv_min) / span * 16) if span != 0 else 4; pv_theo = pv_mesure; label_theo = L['applique']; unite_theo = unite_pv; pv_estime = pv_min + ((ma_lu - 4) / 16 * span) if ma_lu >= 4 else pv_min
    erreur = ma_lu - ma_theo; erreur_pct = erreur / 16 * 100; statut = L['bon'] if abs(erreur_pct) <= 0.5 else (L['surv'] if abs(erreur_pct) <= 1.0 else L['retal'])
    m1, m2, m3 = st.columns(3)
    m1.metric(label_theo, f"{pv_theo:.2f} {unite_theo}"); m2.metric(L['theo'], f"{ma_theo:.2f} mA"); m3.metric(L['lu2'], f"{ma_lu:.2f} mA")
    prog = pv_mesure / pv_max if is_dp and pv_max > 0 else ((pv_mesure - pv_min) / (pv_max - pv_min) if (pv_max - pv_min) != 0 else 0)
    st.progress(min(max(prog, 0.0), 1.0))
    st.info(f"{L['croit']} {ma_lu:.2f} mA {L['croit2']} : {pv_estime:.2f} {unite_theo} ({L['au_lieu']} {pv_theo:.2f})")
    if abs(erreur_pct) <= 0.5: st.success(f"✅ {L['bon']} - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA)")
    elif abs(erreur_pct) <= 1.0: st.warning(f"⚠️ {L['surv']} - Erreur : {erreur_pct:+.2f}%")
    else: st.error(f"❌ {L['retal']} - Erreur : {erreur_pct:+.2f}%")
    if st.button(f"➕ {L['ajouter']}", use_container_width=True):
        st.session_state.historique.append({"Heure": datetime.now().strftime("%H:%M:%S"), "Type": type_clean, "TAG": tag, "PV": pv_mesure, "PV Theo": round(pv_theo, 2), "mA Theo": round(ma_theo, 2), "mA Lu": ma_lu, "Erreur %": round(erreur_pct, 2), "Statut": statut, "Point": "1pt"})
        st.success("✅ Test ajouté !")
    st.markdown("---")
    st.subheader(f"📄 {L['rapport']}")
    if st.session_state.historique:
        try:
            from fpdf import FPDF
            pdf = FPDF(); pdf.add_page(); pdf.set_font("Arial", "B", 16); pdf.cell(0, 10, clean_txt("RAPPORT DE CALIBRATION - UNIVERSEL"), ln=1, align="C"); pdf.set_font("Arial", "", 11); pdf.cell(0, 8, clean_txt(f"Technicien : {technicien}"), ln=1); pdf.cell(0, 8, clean_txt(f"TAG : {tag} | Type : {type_clean}"), ln=1); pdf.cell(0, 8, clean_txt(f"Date : {datetime.now().strftime('%d/%m/%Y %H:%M')}"), ln=1); pdf.cell(0, 8, clean_txt(f"PV Min {pv_min} {unite_pv} | PV Max {pv_max} {unite_pv}"), ln=1)
            if st.session_state.photo_plaque is not None: pdf.cell(0, 8, clean_txt("Photo de la plaque : voir fichier image joint"), ln=1)
            pdf.ln(5); pdf.set_font("Arial", "B", 9); pdf.cell(22, 8, "Point", border=1); pdf.cell(22, 8, "PV", border=1); pdf.cell(22, 8, "PV Theo", border=1); pdf.cell(25, 8, "mA Theo", border=1); pdf.cell(25, 8, "mA Lu", border=1); pdf.cell(25, 8, "Erreur %", border=1); pdf.cell(49, 8, "Statut", border=1, ln=1); pdf.set_font("Arial", "", 9)
            for r in st.session_state.historique:
                pdf.cell(22, 8, clean_txt(str(r.get("Point", ""))), border=1); pdf.cell(22, 8, clean_txt(str(r["PV"])), border=1); pdf.cell(22, 8, clean_txt(str(r["PV Theo"])), border=1); pdf.cell(25, 8, clean_txt(str(r["mA Theo"])), border=1); pdf.cell(25, 8, clean_txt(str(r["mA Lu"])), border=1); pdf.cell(25, 8, clean_txt(str(r["Erreur %"])), border=1); pdf.cell(49, 8, clean_txt(str(r["Statut"])), border=1, ln=1)
            pdf.ln(10); pdf.cell(0, 8, clean_txt(f"Conclusion : {len(st.session_state.historique)} points testes."), ln=1); pdf.cell(0, 8, clean_txt(f"Signe : {technicien}"), ln=1)
            pdf_bytes = bytes(pdf.output())
            st.download_button(f"📥 {L['pdf']}", data=pdf_bytes, file_name=f"Rapport_{tag}.pdf", mime="application/pdf", use_container_width=True)
            if st.session_state.photo_plaque is not None: st.download_button("📸 Télécharger la Photo de la Plaque (JPG)", data=st.session_state.photo_plaque, file_name=f"Plaque_{tag}.jpg", mime="image/jpeg", use_container_width=True)
        except Exception as e: st.warning(f"PDF en maintenance, utilise Excel. Erreur : {e}")
        excel_data = generer_excel()
        st.download_button(f"📥 {L['excel']}", data=excel_data, file_name=f"Historique_{tag}.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
    else: st.info(L['ajoute_dabord'])

with tab2:
    st.subheader(f"🔄 {L['conv_p']}")
    mbar = st.number_input(L['val_mbar'], value=500.0)
    c1, c2 = st.columns(2)
    with c1: st.metric("bar", f"{mbar/1000:.4f} bar"); st.metric("kPa", f"{mbar/10:.2f} kPa"); st.metric("Pa", f"{mbar*100:.0f} Pa")
    with c2: st.metric("psi", f"{mbar*0.0145038:.3f} psi"); st.metric("mmH2O", f"{mbar*10.1972:.1f} mmH2O"); st.metric("inH2O", f"{mbar*0.401463:.2f} inH2O")
    st.markdown("---")
    st.subheader(f"🌡️ {L['conv_t']}")
    tc = st.number_input(L['val_c'], value=100.0)
    st.metric("°F", f"{tc*9/5+32:.1f} °F"); st.metric("Kelvin", f"{tc+273.15:.2f} K")

with tab3:
    st.subheader(f"📈 {L['courbe']}")
    if is_dp:
        dps = np.linspace(0, pv_max, 11); debits = [k * math.sqrt(d) for d in dps]; df_courbe = pd.DataFrame({"DP (mbar)": dps.round(1), "Débit": np.round(debits, 2)}); st.line_chart(df_courbe.set_index("DP (mbar)")); st.dataframe(df_courbe, use_container_width=True)
    else:
        pvs = np.linspace(pv_min, pv_max, 11); mas = [4 + ((p - pv_min)/(pv_max-pv_min)*16) if pv_max!=pv_min else 4 for p in pvs]; df_courbe = pd.DataFrame({f"PV ({unite_pv})": np.round(pvs,2), "mA": np.round(mas,2)}); st.line_chart(df_courbe.set_index(f"PV ({unite_pv})")); st.dataframe(df_courbe, use_container_width=True)
    st.markdown("---")
    st.subheader(f"📋 {L['hist']} ({len(st.session_state.historique)} tests)")
    if st.session_state.historique:
        st.dataframe(pd.DataFrame(st.session_state.historique), use_container_width=True)
        if st.button(f"🗑️ {L['effacer']}", use_container_width=True): st.session_state.historique = []; st.rerun()
    else: st.info(L['aucun'])

with tab4:
    st.markdown(f"""<div style="background: linear-gradient(90deg, #6C5CE7, #00B894); padding: 16px; border-radius: 12px; color: white; text-align: center;"><h2 style="margin:0;">🎓 {L['ecole']}</h2><p style="margin:5px 0 0 0;">Vrais Cours + 36 QCM - Par André Mavil Njikeu - Douala</p></div>""", unsafe_allow_html=True)
    total_qcm = sum(st.session_state.scores_qcm.values()) if st.session_state.scores_qcm else 0
    st.markdown("---")
    col_s1, col_s2, col_s3 = st.columns(3)
    col_s1.metric("Score QCM Total", f"{total_qcm} / 36")
    col_s2.metric("Modules Réussis", f"{len([v for v in st.session_state.scores_qcm.values() if v>=2])} / 12")
    col_s3.metric("Progression", f"{int(total_qcm/36*100)} %")
    st.progress(total_qcm/36 if total_qcm>0 else 0.0)
    if total_qcm >= 30:
        st.success(f"🏆 BRAVO {technicien} ! Tu as {total_qcm}/36. Tu peux télécharger ton Diplôme Mention TRÈS BIEN !")
        try:
            diplome_bytes = generer_diplome(technicien, total_qcm)
            st.download_button(f"🏆 {L['diplome']}", data=diplome_bytes, file_name=f"Diplome_{technicien.replace(' ', '_')}.pdf", mime="application/pdf", use_container_width=True)
        except Exception as e: st.warning(f"Diplôme : {e}")
    elif total_qcm >= 20:
        st.warning(f"👏 Bien {technicien}, {total_qcm}/36. Encore un peu pour le Diplôme Très Bien (il faut 30/36). Continue !")
        try:
            diplome_bytes = generer_diplome(technicien, total_qcm)
            st.download_button(f"🏆 {L['diplome']} (Mention BIEN)", data=diplome_bytes, file_name=f"Diplome_{technicien.replace(' ', '_')}.pdf", mime="application/pdf", use_container_width=True)
        except: pass
    else:
        st.info(f"📚 {technicien}, fais les QCM en bas pour débloquer ton Diplôme. Il faut au moins 20/36 pour BIEN, 30/36 pour TRES BIEN.")
    if st.button("🔄 Recommencer les QCM à zéro"):
        st.session_state.scores_qcm = {}
        st.rerun()
    st.markdown("---")
    st.subheader("📚 Choisis ton Module - Lis le Cours puis fais le QCM")
    choix = st.selectbox("Choisis un Module :", list(COURS.keys()), format_func=lambda x: COURS[x]["titre"])
    data = COURS[choix]
    st.markdown(f"### {data['titre']}")
    st.markdown("#### 📖 LE COURS - Lis bien, tout est dedans")
    st.markdown(data["cours"])
    st.markdown("---")
    st.markdown("#### ❓ QCM - 3 Questions - Choisis la bonne réponse")
    st.write("Astuce : Lis le cours au-dessus, la réponse est dedans. Tu peux refaire autant de fois que tu veux.")
    score_mod = 0
    for idx, q in enumerate(data["qcm"]):
        st.markdown(f"**{q['q']}**")
        rep_user = st.radio(f"Ta réponse Q{idx+1} - {choix}", q["options"], key=f"qcm_{choix}_{idx}", index=None)
        if rep_user is not None:
            if rep_user == q["rep"]:
                st.success(f"✅ BONNE REPONSE ! {q['expl']}")
                score_mod += 1
            else:
                st.error(f"❌ Pas encore. La bonne réponse est : **{q['rep']}**. Explication : {q['expl']}")
    st.markdown("---")
    if st.button(f"✅ Valider mon score pour {data['titre']}", key=f"val_{choix}"):
        st.session_state.scores_qcm[choix] = score_mod
        st.success(f"Score enregistré pour ce module : {score_mod} / 3. Score total : {sum(st.session_state.scores_qcm.values())} / 36")
        st.rerun()
    if choix in st.session_state.scores_qcm:
        st.info(f"Score déjà enregistré pour ce module : {st.session_state.scores_qcm[choix]} / 3")
    st.markdown("---")
    st.write("**Exercice Terrain Final :** Va dans Calibration, mets PV Min 0, PV Max 10 bar, PV 5 bar. Tu dois trouver 12.00 mA. Si tu trouves 12.00 + QCM 30/36, tu es vraiment diplômé !")

st.markdown("---")
st.caption("V7.5 EDITEE V2 - André Mavil Njikeu | Photo + 5 Points + Vrais Cours + 36 QCM + Diplôme | Sans Signature")
