import streamlit as st
import math
import pandas as pd
import numpy as np
from datetime import datetime
import io

st.set_page_config(page_title="ECOLE INSTRUMENTATION", page_icon="🎓", layout="centered")

def clean_txt(t):
    t = str(t)
    for e in ["🌡️","🔵","💧","📏","📊","🔄","📈","🛠️","✅","❌","⚠️","ℹ️","🔍","📅","🕐","📍","➕","📄","📥","🗑️","🇫🇷","🇬🇧","🇪🇸","🇵🇹","📸","⚡","🎓","🏫","📚","🏆","❓","🎯","📌","📖"]:
        t = t.replace(e, "")
    t = t.replace("°", "deg ").replace("³", "3").replace("²", "2").replace("√", "sqrt ")
    t = t.encode("latin-1", errors="ignore").decode("latin-1")
    return t.strip()

if "historique" not in st.session_state: st.session_state.historique = []
if "photo_plaque" not in st.session_state: st.session_state.photo_plaque = None
if "scores_qcm" not in st.session_state: st.session_state.scores_qcm = {}
if "chapitre_fini" not in st.session_state: st.session_state.chapitre_fini = []

langue = st.selectbox("🌍 Langue / Language / Idioma / Lingua", ["🇫🇷 Français", "🇬🇧 English", "🇪🇸 Español", "🇵🇹 Português"])

if "English" in langue:
    L = {"titre": "CALIBRATOR + SCHOOL V7.5 V3 - REAL SCHOOL", "choisis": "Choose your transmitter", "tech": "Technician", "tag": "TAG", "install": "Installation", "test": "Field Test", "applique": "Applied Value", "lu": "Current READ on Druck (mA)", "theo": "THEORETICAL mA", "lu2": "READ mA (Druck)", "ajouter": "Add this test to History", "rapport": "PDF + Excel Reports", "pdf": "Download PDF Report", "excel": "Download Excel File (.xlsx)", "hist": "History", "effacer": "Clear History", "aucun": "No test yet.", "ajoute_dabord": "Add 1 test first.", "form_lin": "Linear Formula : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Flow = K x sqrt(DP)", "croit": "With", "croit2": "mA read, transmitter thinks value is", "au_lieu": "instead of", "bon": "GOOD", "surv": "TO WATCH", "retal": "RE-CALIBRATE", "conv_p": "Pressure Converter", "conv_t": "Temperature Converter", "courbe": "Curve", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Max Flow", "val_mbar": "Value in mbar", "val_c": "Value in C", "kfact": "Auto K-Factor", "photo": "Photo of Transmitter Nameplate", "photo_btn": "Take / Choose a photo of the plate", "photo_ok": "Photo saved !", "photo_del": "Delete photo", "cinq": "5-Point Auto Calibration (0-25-50-75-100%)", "cinq_info": "Enter only the 5 mA READ.", "cinq_btn": "Add the 5 points to History", "point": "Point", "ecole": "SCHOOL - Instrumentation - Chapter by Chapter", "diplome": "Download my Diploma (PDF)"}
    jours = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]; mois = ["January","February","March","April","May","June","July","August","September","October","November","December"]; type_temp, type_press, type_debit, type_niv = "Temperature", "Pressure", "Flow by DP (Square Root)", "Level"; unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
elif "Español" in langue:
    L = {"titre": "CALIBRADOR + ESCUELA V7.5 V3 - ESCUELA REAL", "choisis": "Elige tu transmisor", "tech": "Técnico", "tag": "TAG", "install": "Instalación", "test": "Prueba en Campo", "applique": "Valor Aplicado", "lu": "Corriente LEIDA en Druck (mA)", "theo": "mA TEORICO", "lu2": "mA LEIDO (Druck)", "ajouter": "Añadir esta prueba al Historial", "rapport": "Informes PDF + Excel", "pdf": "Descargar Informe PDF", "excel": "Descargar Archivo Excel (.xlsx)", "hist": "Historial", "effacer": "Borrar Historial", "aucun": "Sin prueba.", "ajoute_dabord": "Añade primero 1 prueba.", "form_lin": "Formula Lineal : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Caudal = K x raiz(DP)", "croit": "Con", "croit2": "mA leido, el transmisor cree que el valor es", "au_lieu": "en vez de", "bon": "BUENO", "surv": "A VIGILAR", "retal": "RE-CALIBRAR", "conv_p": "Convertidor de Presion", "conv_t": "Convertidor de Temperatura", "courbe": "Curva", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Caudal Max", "val_mbar": "Valor en mbar", "val_c": "Valor en C", "kfact": "Factor K auto", "photo": "Foto de la Placa del Transmisor", "photo_btn": "Tomar / Elegir foto de la placa", "photo_ok": "Foto guardada !", "photo_del": "Borrar foto", "cinq": "Calibracion Auto 5 Puntos (0-25-50-75-100%)", "cinq_info": "Escribe solo los 5 mA LEIDOS.", "cinq_btn": "Añadir los 5 puntos al Historial", "point": "Punto", "ecole": "ESCUELA - Instrumentacion - Capitulo por Capitulo", "diplome": "Descargar mi Diploma (PDF)"}
    jours = ["Lunes","Martes","Miércoles","Jueves","Viernes","Sábado","Domingo"]; mois = ["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]; type_temp, type_press, type_debit, type_niv = "Temperatura", "Presion", "Caudal por DP (Raiz Cuadrada)", "Nivel"; unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
elif "Português" in langue:
    L = {"titre": "CALIBRADOR + ESCOLA V7.5 V3 - ESCOLA REAL", "choisis": "Escolha seu transmissor", "tech": "Técnico", "tag": "TAG", "install": "Instalação", "test": "Teste em Campo", "applique": "Valor Aplicado", "lu": "Corrente LIDA no Druck (mA)", "theo": "mA TEORICO", "lu2": "mA LIDO (Druck)", "ajouter": "Adicionar este teste ao Histórico", "rapport": "Relatórios PDF + Excel", "pdf": "Baixar Relatório PDF", "excel": "Baixar Arquivo Excel (.xlsx)", "hist": "Histórico", "effacer": "Limpar Histórico", "aucun": "Nenhum teste.", "ajoute_dabord": "Adicione primeiro 1 teste.", "form_lin": "Formula Linear : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Vazao = K x raiz(DP)", "croit": "Com", "croit2": "mA lido, o transmissor pensa que o valor e", "au_lieu": "em vez de", "bon": "BOM", "surv": "A OBSERVAR", "retal": "RE-CALIBRAR", "conv_p": "Conversor de Pressao", "conv_t": "Conversor de Temperatura", "courbe": "Curva", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Vazao Max", "val_mbar": "Valor em mbar", "val_c": "Valor em C", "kfact": "Fator K auto", "photo": "Foto da Placa do Transmissor", "photo_btn": "Tirar / Escolher foto da placa", "photo_ok": "Foto salva !", "photo_del": "Apagar foto", "cinq": "Calibracao Auto 5 Pontos (0-25-50-75-100%)", "cinq_info": "Digite so os 5 mA LIDOS.", "cinq_btn": "Adicionar os 5 pontos ao Historico", "point": "Ponto", "ecole": "ESCOLA - Instrumentacao - Capitulo por Capitulo", "diplome": "Baixar meu Diploma (PDF)"}
    jours = ["Segunda","Terça","Quarta","Quinta","Sexta","Sábado","Domingo"]; mois = ["Janeiro","Fevereiro","Marco","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"]; type_temp, type_press, type_debit, type_niv = "Temperatura", "Pressao", "Vazao por DP (Raiz Quadrada)", "Nivel"; unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
else:
    L = {"titre": "CALIBRATEUR + ECOLE V7.5 V3 - VRAIE ECOLE", "choisis": "Choisis ton transmetteur", "tech": "Technicien", "tag": "TAG", "install": "Installation", "test": "Test Terrain", "applique": "Valeur Appliquée", "lu": "Courant LU sur Druck (mA)", "theo": "mA THÉORIQUE", "lu2": "mA LU (Druck)", "ajouter": "Ajouter ce test à l'Historique", "rapport": "Rapports PDF + Excel", "pdf": "Télécharger le Rapport PDF", "excel": "Télécharger le Fichier Excel (.xlsx)", "hist": "Historique", "effacer": "Effacer Historique", "aucun": "Aucun test.", "ajoute_dabord": "Ajoute d'abord 1 test à l'historique.", "form_lin": "Formule Linéaire : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Débit = K x racine(DP)", "croit": "Avec", "croit2": "mA lu, le transmetteur croit que la valeur est", "au_lieu": "au lieu de", "bon": "BON", "surv": "A SURVEILLER", "retal": "A RE-ETALONNER", "conv_p": "Convertisseur Pression", "conv_t": "Convertisseur Température", "courbe": "Courbe", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Débit Max", "val_mbar": "Valeur en mbar", "val_c": "Valeur en °C", "kfact": "K-Facteur auto", "photo": "Photo de la Plaque du Transmetteur", "photo_btn": "Prendre / Choisir une photo de la plaque", "photo_ok": "Photo enregistrée !", "photo_del": "Supprimer la photo", "cinq": "Calibration Auto 5 Points (0-25-50-75-100%)", "cinq_info": "Tu rentres SEULEMENT les 5 mA LUS.", "cinq_btn": "Ajouter les 5 points à l'Historique", "point": "Point", "ecole": "ECOLE - Instrumentation - Chapitre par Chapitre", "diplome": "Télécharger mon Diplôme (PDF)"}
    jours = ["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"]; mois = ["Janvier","Fevrier","Mars","Avril","Mai","Juin","Juillet","Aout","Septembre","Octobre","Novembre","Decembre"]; type_temp, type_press, type_debit, type_niv = "Température", "Pression", "Débit par DP (Racine Carrée)", "Niveau"; unite_debit_list = ["m³/h", "L/s", "kg/h", "T/h"]

# ==================== 📚 ECOLE CHAPITRE PAR CHAPITRE ====================
CHAPITRES = {
"CH1": {"titre": "Chapitre 1 : Découvrir l'Instrumentation - A quoi ça sert ?",
"prerequis": "Aucun. Juste savoir lire, compter, et avoir déjà vu une usine, un réservoir ou une chaudière. Si tu sais ce que c'est qu'un thermomètre, tu peux commencer.",
"objectifs": "A la fin de ce chapitre, tu sauras : 1) Expliquer ce qu'est l'instrumentation en 1 phrase, 2) Citer les 4 grandeurs mesurées (Température, Pression, Débit, Niveau), 3) Expliquer la boucle Mesurer -> Réfléchir -> Agir, 4) Donner 3 exemples concrets à Douala.",
"cours": """**1. C'est quoi l'instrumentation ?**
L'instrumentation, c'est l'ensemble des appareils qui permettent de MESURER, de CONTROLER et de SECURISER une usine sans être à côté de la machine.
Sans instrumentation, il faudrait un homme devant chaque cuve, avec un thermomètre à la main, 24h/24. Impossible.
Avec l'instrumentation, un seul opérateur dans une salle de contrôle voit 200 cuves sur des écrans.

**2. Les 4 Grandeurs de Base - Tu dois les connaître par coeur :**
- TEMPERATURE : On la mesure en °C. Ex : Four à 600°C, Cuve d'eau à 80°C.
- PRESSION : En bar, mbar, psi. Ex : Tuyauterie à 10 bar, Réservoir à 2 bar.
- DEBIT : En m3/h, L/s. Ex : Pompe qui envoie 100 m3/h d'eau.
- NIVEAU : En m, %, mm. Ex : Bac rempli à 3.5 m, soit 70%.

Si tu ne sais pas laquelle tu mesures, tu ne peux rien calibrer. C'est la base.

**3. La Boucle - Le Coeur du Métier :**
Toute usine fonctionne sur la même boucle, toujours dans cet ordre :
1. MESURER : Le transmetteur mesure. Ex : LT mesure le niveau = 2.5 m.
2. REFLECHIR : Le régulateur / automate compare à la consigne. Ex : Consigne = 3.0 m, il manque 0.5 m.
3. AGIR : La vanne agit. Ex : Elle s'ouvre pour remplir jusqu'à 3.0 m.
Si un des 3 est en panne, toute la boucle est en panne. Ton travail, c'est de trouver lequel des 3 est en panne.

**4. 3 Exemples Concrets à Douala :**
- Brasserie : On mesure la température de la cuve de fermentation (TT). Si trop chaud, on refroidit.
- Station d'eau : On mesure le niveau du réservoir (LT). Si bas, on démarre la pompe.
- Cimenterie : On mesure la pression du four (PT). Si trop haute, on ouvre une vanne de sécurité.

**5. Pourquoi c'est un beau métier ?**
Parce que sans toi, l'usine s'arrête. Un transmetteur mal calibré = produit raté, cuve qui déborde, accident. Tu es le médecin des machines.

**6. Vocabulaire à retenir :**
- Capteur = celui qui sent
- Transmetteur = celui qui convertit en 4-20 mA et envoie
- Régulateur = celui qui réfléchit
- Actionneur / Vanne = celui qui agit
- Salle de contrôle = là où on voit tout""",
"qcm": [
{"q": "Q1 - L'instrumentation sert à :", "options": ["A) Réparer les moteurs", "B) Mesurer, contrôler et sécuriser une usine", "C) Nettoyer les cuves", "D) Faire du café"], "rep": "B) Mesurer, contrôler et sécuriser une usine", "expl": "C'est la définition de base. Mesurer -> Contrôler -> Sécuriser."},
{"q": "Q2 - Les 4 grandeurs de base sont :", "options": ["A) Température, Pression, Débit, Niveau", "B) Vitesse, Poids, Couleur, Odeur", "C) Tension, Courant, Puissance, Résistance", "D) Longueur, Largeur, Hauteur, Poids"], "rep": "A) Température, Pression, Débit, Niveau", "expl": "TPDN : Température, Pression, Débit, Niveau. Retiens TPDN."},
{"q": "Q3 - Dans la boucle, qui AGIT ?", "options": ["A) Le transmetteur", "B) Le régulateur", "C) La vanne", "D) Le capteur"], "rep": "C) La vanne", "expl": "Transmetteur = Mesure, Régulateur = Réfléchit, Vanne = Agit."},
{"q": "Q4 - Une cuve doit être à 3.0 m, elle est à 2.5 m. Que fait le régulateur ?", "options": ["A) Il ferme la vanne", "B) Il ouvre la vanne pour remplir", "C) Il arrête le transmetteur", "D) Il ne fait rien"], "rep": "B) Il ouvre la vanne pour remplir", "expl": "Il manque 0.5 m, donc il faut remplir. Il ouvre la vanne d'entrée."}
]},
"CH2": {"titre": "Chapitre 2 : Le Signal 4-20 mA - Le Langage des Transmetteurs",
"prerequis": "Chapitre 1 validé. Tu dois savoir : les 4 grandeurs (TPDN) et la boucle Mesurer -> Réfléchir -> Agir. Tu dois aussi savoir faire : (5 x 16) / 10 = 8. C'est tout le calcul qu'il faut.",
"objectifs": "A la fin, tu sauras : 1) Expliquer pourquoi 4-20 mA et pas 0-20 mA, 2) Convertir % en mA et mA en % sans calculatrice pour 0-25-50-75-100%, 3) Utiliser la formule mA = 4 + (PV-Min)/(Max-Min) x 16, 4) Diagnostiquer 0 mA et 24 mA.",
"cours": """**1. Pourquoi on ne dit jamais 0-20 mA ?**
Imagine : Tu lis 0 mA. Est-ce que ça veut dire 'pression à 0%' ou 'fil coupé' ? Tu ne sais pas. C'est dangereux.
Avec 4-20 mA, c'est clair :
- 0 mA = PANNE. Fil coupé, fusible grillé, pas de 24V. Jamais une mesure.
- 4 mA = 0% = mesure basse.
- 20 mA = 100% = mesure haute.
- Les 4 mA servent aussi à ALIMENTER le transmetteur en 2 fils. C'est son courant de vie.

**2. Le Tableau Magique - A apprendre par coeur :**
0% = 4 mA
25% = 8 mA
50% = 12 mA
75% = 16 mA
100% = 20 mA
Astuce : Chaque 25% = +4 mA. Tu peux vérifier un transmetteur en 10 secondes sans calculatrice.

**3. La Formule - La Plus Importante du Métier :**
mA = 4 + (PV - Min) / (Max - Min) x 16
Et dans l'autre sens :
PV = Min + (mA - 4) / 16 x (Max - Min)

**Exemple 1 - De PV vers mA :**
Transmetteur 0-10 bar. Tu appliques 5 bar.
mA = 4 + (5-0)/(10-0) x 16 = 4 + 0.5 x 16 = 4 + 8 = 12.00 mA. Si tu lis 12.00, c'est PARFAIT.

**Exemple 2 - De mA vers PV :**
Transmetteur 0-200°C. Tu lis 8 mA. Quelle température croit le transmetteur ?
PV = 0 + (8-4)/16 x 200 = 0.25 x 200 = 50°C. Le transmetteur croit qu'il fait 50°C.

**Exemple 3 - Cas réel :**
Transmetteur 0-10 bar. Tu appliques 5 bar (théorique 12 mA) mais tu lis 12.50 mA.
Erreur = (12.50 - 12.00) / 16 x 100 = 3.12%. C'est > 1%, donc A RE-ETALONNER.

**4. Les Valeurs Bizarres à Connaître :**
- 3.80 mA = en dessous de 0%, capteur en défaut bas.
- 21.50 mA = au-dessus de 100%, capteur en défaut haut.
- 0.00 mA = fil coupé.
- 24.00 mA = court-circuit ou transmetteur grillé.
Si tu vois 3.8 ou 21.5, ne fais pas de Zéro, cherche la panne capteur.

**5. Exercice à faire sur l'app :**
Va dans Calibration, mets PV Min 0, PV Max 10 bar, PV 7.5 bar. Calcule à la main : mA = 4 + 0.75 x 16 = 16.00 mA. Vérifie sur l'app. Si tu trouves 16.00, tu as compris.""",
"qcm": [
{"q": "Q1 - Pourquoi 4-20 mA et pas 0-20 mA ?", "options": ["A) C'est plus joli", "B) Pour détecter fil coupé (0 mA = panne) et alimenter le transmetteur", "C) C'est moins cher", "D) Pour aller plus vite"], "rep": "B) Pour détecter fil coupé (0 mA = panne) et alimenter le transmetteur", "expl": "0 mA = panne, pas une mesure. Et 4 mA = alimentation en 2 fils."},
{"q": "Q2 - 75% correspond à combien de mA ?", "options": ["A) 4 mA", "B) 8 mA", "C) 12 mA", "D) 16 mA"], "rep": "D) 16 mA", "expl": "0%=4, 25%=8, 50%=12, 75%=16, 100%=20. Chaque 25% = +4 mA."},
{"q": "Q3 - Transmetteur 0-10 bar, PV = 2.5 bar. mA théorique ?", "options": ["A) 4 mA", "B) 8 mA", "C) 12 mA", "D) 20 mA"], "rep": "B) 8 mA", "expl": "2.5 bar = 25% de 10 bar. 25% = 8 mA."},
{"q": "Q4 - Tu lis 0.00 mA. Tu fais quoi ?", "options": ["A) Tu dis pression à 0", "B) Tu vérifies 24V, fusible, câble - c'est une panne", "C) Tu fais le Zéro", "D) Tu changes le Range"], "rep": "B) Tu vérifies 24V, fusible, câble - c'est une panne", "expl": "0 mA n'est jamais une mesure. C'est fil coupé ou pas de 24V."}
]},
"CH3": {"titre": "Chapitre 3 : TT - PT - FT - LT - Savoir Lire un TAG",
"prerequis": "Chapitres 1 et 2. Tu dois savoir : les 4 grandeurs et le 4-20 mA (0%=4, 50%=12, 100%=20). Si tu ne sais pas ça, retourne au Chapitre 2.",
"objectifs": "A la fin, tu sauras : 1) Décoder n'importe quel TAG en 5 secondes, 2) Expliquer les 3 parties d'un transmetteur (Capteur, Electronique, Sortie), 3) Ne plus confondre FT et TT, 4) Trouver le bon transmetteur sur un plan.",
"cours": """**1. Le TAG - La Carte d'Identité :**
Ex : PT-1001. On le lit en 2 parties :
- 1ère lettre = CE QU'IL MESURE. P = Pression, T = Température, F = Flow (Débit), L = Level (Niveau).
- 2ème lettre = T = Transmetteur. Toujours T.
- Chiffres = Numéro de boucle. Ex : 1001 = Zone 10, Boucle 01.
Donc PT-1001 = Transmetteur de Pression, boucle 1001. TT-2005 = Transmetteur de Température, boucle 2005.

**2. Tableau Complet :**
TT = Temperature Transmitter = Température, en °C
PT = Pressure Transmitter = Pression, en bar / mbar
FT = Flow Transmitter = Débit, en m3/h
LT = Level Transmitter = Niveau, en m / %
Il y a aussi : AT = Analyseur, ST = Vitesse, mais 90% du temps, c'est TT PT FT LT.

**3. Les 3 Parties d'un Transmetteur - L'Image à Retenir :**
- CAPTEUR = le NEZ. Il sent. Ex : Membrane pour pression, Pt100 pour température.
- ELECTRONIQUE = le CERVEAU. Il convertit ce que sent le nez en 4-20 mA.
- SORTIE = la BOUCHE. Elle parle à l'automate en 4-20 mA.
Si le nez est bouché, le cerveau dit n'importe quoi, même s'il est bon. C'est pour ça qu'on purge.

**4. Exemple de Douala :**
Tu arrives sur un bac. Sur le plan, tu vois LT-3002. Sans ouvrir la doc, tu sais déjà : c'est un Niveau, boucle 3002. Tu prends ton échelle, ta clé, tu vas au bon endroit. C'est ça être pro. Le débutant, lui, cherche pendant 30 minutes.

**5. Erreur à ne jamais faire :**
Remplacer un PT par un TT 'parce que ça ressemble'. Physiquement, ils se ressemblent. Mais l'automate attend une pression et reçoit une température. Tout est faux. Toujours vérifier le TAG sur la PLAQUE avant de démonter. Photo de plaque = obligatoire.

**6. Exercice :**
Sur une tuyauterie d'eau, tu vois FT-101. C'est quoi ? Réponse : Transmetteur de Débit, boucle 101. Il mesure le débit d'eau en m3/h. Si tu lis 12 mA, et que son Range est 0-100 m3/h, le débit est 50 m3/h.""",
"qcm": [
{"q": "Q1 - Que veut dire PT-1001 ?", "options": ["A) Transmetteur de Température", "B) Transmetteur de Pression, boucle 1001", "C) Transmetteur de Débit", "D) Transmetteur de Niveau"], "rep": "B) Transmetteur de Pression, boucle 1001", "expl": "P = Pression, T = Transmetteur, 1001 = numéro de boucle."},
{"q": "Q2 - Quelle partie convertit en 4-20 mA ?", "options": ["A) Le capteur", "B) Le câble", "C) L'électronique", "D) La vanne"], "rep": "C) L'électronique", "expl": "Capteur = sent, Electronique = convertit, Sortie = envoie."},
{"q": "Q3 - FT-2005 mesure :", "options": ["A) Une température", "B) Une pression", "C) Un débit", "D) Un niveau"], "rep": "C) Un débit", "expl": "F = Flow = Débit."},
{"q": "Q4 - Avant de démonter un transmetteur, tu dois vérifier :", "options": ["A) La couleur", "B) Le TAG sur la plaque + photo", "C) Le prix", "D) La date"], "rep": "B) Le TAG sur la plaque + photo", "expl": "Ne jamais démonter sans vérifier le TAG. Sinon tu montes le mauvais."}
]},
"CH4": {"titre": "Chapitre 4 : PV - LRV - URV - SPAN - Le Range",
"prerequis": "Chapitres 2 et 3. Tu dois savoir : le 4-20 mA et décoder un TAG. Tu dois aussi savoir : SPAN = URV - LRV, c'est une soustraction simple.",
"objectifs": "A la fin, tu sauras : 1) Définir PV, LRV, URV, SPAN sans hésiter, 2) Calculer le SPAN, 3) Expliquer pourquoi transmetteur et automate doivent avoir le même Range, 4) Détecter un mauvais Range sur le terrain.",
"cours": """**1. Les 4 Mots - A ne plus jamais confondre :**
- PV = Process Value = la VRAIE valeur en ce moment. Ex : la pression réelle dans la tuyauterie = 5.2 bar.
- LRV = Lower Range Value = valeur pour 4 mA. C'est le bas. Ex : 0 bar.
- URV = Upper Range Value = valeur pour 20 mA. C'est le haut. Ex : 10 bar.
- SPAN = URV - LRV = l'étendue. Ex : 10 - 0 = 10 bar. C'est la distance entre le bas et le haut.

**2. Exemple Complet :**
Transmetteur PT 0-10 bar. LRV = 0, URV = 10, SPAN = 10.
- Si PV = 0 bar, mA = 4.00
- Si PV = 5 bar, mA = 12.00
- Si PV = 10 bar, mA = 20.00
Si tu changes LRV à 2 bar, alors 2 bar = 4 mA, 10 bar = 20 mA, SPAN = 8 bar. Tout change.

**3. Pourquoi c'est CRITIQUE ?**
Le transmetteur et l'automate doivent avoir EXACTEMENT le même Range. Sinon, c'est la catastrophe.
Exemple : Transmetteur réglé 0-10 bar, mais automate croit 0-16 bar.
Tu appliques 5 bar. Transmetteur envoie 12 mA (50%). Automate croit : 50% de 16 bar = 8 bar. Il affiche 8 bar au lieu de 5 bar. Erreur de 3 bar ! L'opérateur ouvre la mauvaise vanne.

**4. Cas de Douala - Le Piège Classique :**
On n'a pas de 0-10 bar en stock, on monte un 0-16 bar 'en attendant'. Sans re-ranger l'automate, la mesure est fausse de 60%. Le chef dit 'le transmetteur est nul'. Non, c'est le Range qui est faux. Toujours vérifier LRV/URV sur la plaque ET dans l'automate. Les deux doivent être identiques.

**5. Comment vérifier le Range ?**
1. Lis la plaque : RANGE 0-10 bar.
2. Demande à l'opérateur ou regarde dans l'automate : RANGE 0-10 bar ?
3. Si différent, tu as trouvé la panne. Tu corriges, tu ne changes pas le transmetteur.

**6. Exercice :**
LT 0-5 m. LRV = 0, URV = 5, SPAN = 5 m. PV = 2.5 m. C'est 50%, donc 12 mA. Si tu lis 12 mA, c'est bon. Si tu lis 8 mA, le transmetteur croit que le niveau est 1.25 m. Il y a un problème.""",
"qcm": [
{"q": "Q1 - SPAN = ?", "options": ["A) LRV + URV", "B) URV - LRV", "C) PV + LRV", "D) 20 - 4"], "rep": "B) URV - LRV", "expl": "SPAN = Haut - Bas = URV - LRV."},
{"q": "Q2 - LRV 0 bar, URV 10 bar. SPAN = ?", "options": ["A) 0 bar", "B) 5 bar", "C) 10 bar", "D) 20 bar"], "rep": "C) 10 bar", "expl": "10 - 0 = 10 bar."},
{"q": "Q3 - Transmetteur 0-10 bar, automate 0-16 bar. PV 5 bar, l'automate affiche :", "options": ["A) 5 bar", "B) 8 bar", "C) 10 bar", "D) 12 bar"], "rep": "B) 8 bar", "expl": "12 mA = 50%. 50% de 16 bar = 8 bar. C'est faux, le Range est différent."},
{"q": "Q4 - Pour vérifier un Range, tu regardes :", "options": ["A) Seulement la plaque", "B) Seulement l'automate", "C) Plaque + Automate, les deux doivent être identiques", "D) Ni l'un ni l'autre"], "rep": "C) Plaque + Automate, les deux doivent être identiques", "expl": "Les deux doivent être identiques, sinon mesure fausse."}
]},
"CH5": {"titre": "Chapitre 5 : Pt100 - Thermocouple - Cellule - Les Capteurs",
"prerequis": "Chapitres 2 à 4. Tu dois savoir : 4-20 mA, TAG, Range. Tu dois aussi savoir : Ohm = résistance, mV = millivolt. C'est tout.",
"objectifs": "A la fin, tu sauras : 1) Expliquer Pt100, Thermocouple K, Cellule, 2) Choisir le bon capteur selon la température, 3) Câbler un Pt100 3 fils, 4) Diagnostiquer une polarité inversée.",
"cours": """**1. Pt100 - Le Précis :**
C'est une résistance en Platine. A 0°C, elle fait 100 Ohms. D'où le nom : Pt (Platine) + 100 (Ohms).
Quand la température monte, la résistance monte. L'électronique mesure la résistance et la convertit en 4-20 mA.
- Plage : -50°C à +200°C. Très précis, +/- 0.5°C.
- Utilisé pour : Cuves, eau, produits alimentaires, climatisation, brasserie.
- En 3 fils : on compense la résistance du câble. C'est le plus courant.
- En 2 fils : petite erreur si câble long, car on mesure aussi la résistance du câble.
Exemple : Cuve d'eau à 80°C -> Pt100, parfait.

**2. Thermocouple Type K - Le Costaud :**
C'est 2 métaux différents soudés ensemble. Quand ça chauffe, ça crée des millivolts (mV). Plus c'est chaud, plus il y a de mV.
- Plage : -200°C à +1200°C. Moins précis (+/- 2°C), mais supporte le four.
- Utilisé pour : Four, chaudière, brûleur, échappement, cimenterie.
- Attention POLARITE : + / -. Si tu inverses, la température affichée BAISSE quand ça chauffe. C'est le piège classique. Fil rouge = -, fil jaune = + pour Type K.
Exemple : Four à 600°C -> Thermocouple K, JAMAIS Pt100, il fondrait.

**3. Cellule de Pression :**
Une membrane qui se déforme avec la pression. Plus de pression = plus de déformation. La déformation devient 4-20 mA.
- Si la membrane est bouchée par du produit (ciment, boue), la mesure est fausse. Il faut purger / nettoyer.
- Ne jamais appuyer sur la membrane avec un tournevis, tu la détruis.

**4. Comment Choisir ? - Le Tableau :**
Température douce (0-200°C) + Précise -> Pt100
Température très chaude (>400°C) -> Thermocouple K
Pression -> Cellule
Tu ne mets jamais un Pt100 dans un four à 600°C. Tu ne mets jamais un thermocouple pour mesurer de l'eau à 20°C avec précision.

**5. Dépannage Capteur :**
- Pt100 qui affiche -50°C tout le temps : Fil coupé, résistance infinie.
- Pt100 qui affiche 0°C tout le temps : Court-circuit, résistance 0.
- Thermocouple qui baisse quand ça chauffe : Polarité inversée, inverse les fils.
- Cellule qui ne bouge pas : Membrane bouchée, purge.""",
"qcm": [
{"q": "Q1 - A 0°C, un Pt100 fait :", "options": ["A) 0 Ohm", "B) 50 Ohms", "C) 100 Ohms", "D) 1000 Ohms"], "rep": "C) 100 Ohms", "expl": "Pt100 = Platine 100 Ohms à 0°C."},
{"q": "Q2 - Pour un four à 600°C, tu choisis :", "options": ["A) Pt100", "B) Thermocouple Type K", "C) Cellule de pression", "D) Rien"], "rep": "B) Thermocouple Type K", "expl": "600°C > 200°C, Pt100 ne supporte pas. Il faut Thermocouple K."},
{"q": "Q3 - Thermocouple qui baisse quand ça chauffe, c'est :", "options": ["A) Normal", "B) Polarité inversée", "C) Membrane bouchée", "D) Fusible grillé"], "rep": "B) Polarité inversée", "expl": "+ / - inversés = signal inversé."},
{"q": "Q4 - Pt100 qui affiche -50°C tout le temps, c'est :", "options": ["A) Normal", "B) Fil coupé", "C) Court-circuit", "D) Vanne fermée"], "rep": "B) Fil coupé", "expl": "Fil coupé = résistance infinie = température très basse affichée."}
]},
"CH6": {"titre": "Chapitre 6 : Calibrer avec le Druck - La Méthode Pro en 5 Étapes",
"prerequis": "Chapitres 2 à 5. Tu dois savoir : 4-20 mA, TAG, Range, Capteurs. Tu dois aussi savoir utiliser un multimètre en mA (en série).",
"objectifs": "A la fin, tu sauras : 1) Calibrer un transmetteur en 5 étapes sans oublier, 2) Faire un 5 points (0-25-50-75-100%), 3) Calculer l'erreur en %, 4) Décider BON / A SURVEILLER / A RE-ETALONNER.",
"cours": """**1. Le Matériel :**
- Calibrateur Druck (ou équivalent) : Il envoie une pression précise et lit le mA.
- Multimètre en série pour lire le mA si tu n'as pas de Druck.
- Clés, chiffons, fiche de calibration, stylo.
- Cette app : Elle calcule le mA théorique et l'erreur pour toi.

**2. Les 5 Étapes - Ne saute AUCUNE, dans cet ordre :**
ETAPE 1 - ISOLE : Ferme les vannes d'isolement, mets le process en MANUEL. Sinon tu perturbes l'usine. Tu envoies 10 bar dans le process, la vanne s'ouvre, le bac déborde.
ETAPE 2 - BRANCHE : Branche le Druck sur la prise de pression, et le mA en série. Vérifie que tu es bien en mA, pas en Volts.
ETAPE 3 - 0% : Applique LRV. Ex 0 bar. Tu dois lire 4.00 mA. Note ce que tu lis vraiment.
ETAPE 4 - 50% : Applique milieu. Ex 5 bar. Tu dois lire 12.00 mA.
ETAPE 5 - 100% : Applique URV. Ex 10 bar. Tu dois lire 20.00 mA.
Puis REDESCENDS : 75%, 25%, 0% pour vérifier que ça revient pareil (hystérésis).

**3. Le 5 Points - La Méthode Complète :**
Au lieu de 3 points, tu fais 5 points : 0%, 25%, 50%, 75%, 100%.
- 0% = 4 mA, 25% = 8 mA, 50% = 12 mA, 75% = 16 mA, 100% = 20 mA.
C'est plus précis, c'est ce que demande la qualité. Dans cette app, tu rentres juste les 5 mA lus, elle calcule tout.

**4. Calcul de l'Erreur :**
Erreur (mA) = mA Lu - mA Théorique
Erreur (%) = Erreur (mA) / 16 x 100
Exemple : Théorique 12.00 mA, Lu 12.30 mA. Erreur = 0.30 mA. Erreur % = 0.30 / 16 x 100 = 1.87%.

**5. Décision - Le Tableau :**
Erreur <= 0.5% = BON. Tu signes, tu remets en service.
Erreur 0.5% à 1% = A SURVEILLER. Tu notes, tu préviens le chef, tu re-vérifies dans 1 mois.
Erreur > 1% = A RE-ETALONNER. Tu fais Zéro puis Span (Chapitre 8).
Erreur > 5% = Transmetteur probablement mort, ne perds pas de temps.

**6. Après Calibration - N'oublie JAMAIS :**
1. Rouvrir les vannes d'isolement.
2. Remettre en AUTO.
3. Remplir la fiche + Photo plaque.
L'oubli N°1 à Douala : On laisse en MANUEL, l'usine appelle 10 minutes après.""",
"qcm": [
{"q": "Q1 - Avant de calibrer, la 1ère chose à faire ?", "options": ["A) Brancher le Druck", "B) Isoler + Mettre en MANUEL", "C) Faire le Zéro", "D) Appliquer 10 bar"], "rep": "B) Isoler + Mettre en MANUEL", "expl": "Sinon tu perturbes le process et tu peux créer un accident."},
{"q": "Q2 - Théorique 12.00 mA, Lu 12.30 mA. Erreur % = ?", "options": ["A) 0.30%", "B) 1.87%", "C) 12.30%", "D) 0%"], "rep": "B) 1.87%", "expl": "(12.30-12.00)/16 x 100 = 1.87%. Donc A RE-ETALONNER."},
{"q": "Q3 - Erreur 0.3%, tu décides :", "options": ["A) A RE-ETALONNER", "B) BON, tu signes", "C) A SURVEILLER", "D) Tu changes le transmetteur"], "rep": "B) BON, tu signes", "expl": "0.3% < 0.5% = BON."},
{"q": "Q4 - Après calibration, tu dois :", "options": ["A) Partir vite", "B) Rouvrir les vannes + Remettre en AUTO + Fiche", "C) Couper le 24V", "D) Laisser en MANUEL"], "rep": "B) Rouvrir les vannes + Remettre en AUTO + Fiche", "expl": "Oubli classique : on laisse en manuel, l'usine appelle."}
]},
"CH7": {"titre": "Chapitre 7 : Lire une Plaque - 2 Fils - Câblage",
"prerequis": "Chapitres 3 et 6. Tu dois savoir : TAG, Calibration 5 points. Tu dois aussi savoir : + = positif, - = négatif, série = en ligne, parallèle = à côté.",
"objectifs": "A la fin, tu sauras : 1) Lire une plaque complète en 30 secondes, 2) Expliquer le 2 fils, 3 fils, 4 fils, 3) Mesurer le mA en série sans faire de court-circuit, 4) Éviter les pièges d'alimentation.",
"cours": """**PARTIE A - Lire une Plaque :**
**1. Ce que tu DOIS lire sur chaque plaque :**
- TAG : Ex PT-1001
- RANGE : Ex 0-10 bar (LRV-URV)
- OUTPUT : 4-20 mA (ou 0-10V, attention !)
- SUPPLY : 24 VDC (alimentation)
- SERIAL : Numéro de série pour traçabilité
- MODEL : Ex Rosemount, Yokogawa, Endress...

**2. La Photo - Obligatoire :**
Toujours photo AVANT de démonter. Pourquoi ? Si la plaque est effacée après, tu as la preuve. Et dans le rapport, c'est pro. Dans cette app, tu fais la photo et elle part dans le rapport.

**3. Les Pièges de Plaque :**
- Plaque 0-16 bar montée sur process 0-10 bar : mesure fausse.
- Alimentation 24V mais tu donnes 12V : transmetteur qui sature à 15 mA, ne monte jamais à 20 mA.
- OUTPUT 0-10V confondu avec 4-20 mA : tu branches un milliampèremètre, tu lis n'importe quoi. Il faut un voltmètre.

**PARTIE B - Le Câblage :**
**4. 2 Fils - 90% des cas :**
Même paire de fils = Alimentation 24V + Signal 4-20 mA. C'est une BOUCLE.
Schéma : +24V -> Transmetteur -> Automate -> 0V. Le courant fait le tour.
Avantage : Simple, 2 fils seulement.

**5. 3 Fils :**
1 fil = Alim +, 1 fil = Alim -, 1 fil = Signal. Utilisé pour Pt100 3 fils pour compenser le câble.

**6. 4 Fils :**
2 fils = Alim 220V ou 24V séparée, 2 fils = Signal 4-20 mA. Pour gros transmetteurs qui consomment beaucoup.

**7. Comment Mesurer le mA ?**
Tu mets ton multimètre EN SERIE, en mode mA. Tu ouvres la boucle, tu mets le multimètre dans le circuit.
NE JAMAIS mettre le multimètre en parallèle en mode mA, tu fais un court-circuit, tu grilles le fusible du multimètre.
- Si tu lis 0 mA : Boucle ouverte, fil coupé.
- Si tu lis 24 mA : Court-circuit ou transmetteur en défaut.

**8. Exercice :**
Tu branches un transmetteur 24V avec une alim 12V. Il lit 4 mA à 0 bar (bon) mais 15 mA à 10 bar (au lieu de 20 mA). Pourquoi ? Parce que 12V ne suffit pas pour pousser jusqu'à 20 mA. Il faut 24V. Change l'alim, pas le transmetteur.""",
"qcm": [
{"q": "Q1 - Sur la plaque, SUPPLY 24 VDC veut dire :", "options": ["A) La sortie est 24V", "B) L'alimentation doit être 24V", "C) Le Range est 24 bar", "D) Le TAG est 24"], "rep": "B) L'alimentation doit être 24V", "expl": "SUPPLY = alimentation. 12V ne suffit pas."},
{"q": "Q2 - En 2 fils, les 2 fils servent à :", "options": ["A) Alim seulement", "B) Signal seulement", "C) Alim + Signal en même temps", "D) Rien"], "rep": "C) Alim + Signal en même temps", "expl": "C'est la boucle 4-20 mA."},
{"q": "Q3 - Pour mesurer le mA, tu mets le multimètre :", "options": ["A) En parallèle en Volts", "B) En série en mA", "C) En parallèle en mA", "D) N'importe où"], "rep": "B) En série en mA", "expl": "En parallèle en mA = court-circuit. Toujours en série."},
{"q": "Q4 - Transmetteur 24V alimenté en 12V, il sature à 15 mA. Tu fais quoi ?", "options": ["A) Tu changes le transmetteur", "B) Tu mets une alim 24V", "C) Tu fais le Zéro", "D) Tu changes le Range"], "rep": "B) Tu mets une alim 24V", "expl": "12V ne peut pas pousser jusqu'à 20 mA. C'est l'alim, pas le transmetteur."}
]},
"CH8": {"titre": "Chapitre 8 : Zéro - Span - Linéarité - Diagnostiquer",
"prerequis": "Chapitres 2, 4 et 6. Tu dois savoir : 4-20 mA, SPAN, Calibration 5 points. Si tu ne sais pas calculer une erreur en %, retourne au Chapitre 6.",
"objectifs": "A la fin, tu sauras : 1) Différencier Zéro, Span, Linéarité en 10 secondes, 2) Régler dans le bon ordre (Zéro puis Span), 3) Savoir quand changer le transmetteur, 4) Ne plus tourner en rond.",
"cours": """**1. Les 3 Types d'Erreurs - Avec des Exemples :**
- ERREUR DE ZERO : Tout est décalé pareil. Ex : à 0 bar tu lis 4.50 mA (au lieu de 4.00), à 10 bar tu lis 20.50 mA (au lieu de 20.00). Décalage = +0.50 mA partout, en bas et en haut. C'est comme si toute la courbe est montée de 0.50.
- ERREUR DE SPAN : Le bas est bon, le haut est faux. Ex : à 0 bar 4.00 mA (bon), à 10 bar 19.00 mA (au lieu de 20.00). L'étendue est trop petite. C'est comme si la courbe est écrasée.
- ERREUR DE LINEARITE : Le milieu est tordu. Ex : 0% bon (4.00), 100% bon (20.00), mais 50% = 11.00 mA au lieu de 12.00 mA. Le transmetteur est fatigué, le capteur est vieux. Souvent, il faut le changer.

**2. Comment Reconnaître en 10 Secondes ?**
Fais 3 points : 0%, 50%, 100%.
- Si 0% faux et 100% faux pareil -> ZERO.
- Si 0% bon et 100% faux -> SPAN.
- Si 0% bon, 100% bon, mais 50% faux -> LINEARITE.

**3. Ordre de Réglage - NE JAMAIS INVERSER :**
1. D'abord le ZERO (à 0%)
2. Puis le SPAN (à 100%)
3. Revérifie le ZERO, car le SPAN a pu le bouger un peu. Refais 2-3 fois.
Si tu fais SPAN avant ZERO, tu tournes en rond pendant 1 heure. Tous les débutants font cette erreur.

**4. Exemple Complet :**
Tu lis 4.50 mA à 0 bar et 20.50 mA à 10 bar. C'est quoi ? ZERO (+0.50 partout). Tu baisses le Zéro de 0.50 mA. Après, tu dois avoir 4.00 et 20.00. Tu vérifies 50% : tu dois avoir 12.00. Si oui, c'est fini.

**5. Quand Changer le Transmetteur ?**
Si après Zéro + Span, le milieu reste faux (linéarité), le capteur est mort. Ne perds pas 2 heures à tourner les vis. Change-le. Un bon technicien sait quand s'arrêter.

**6. Erreur à ne pas faire :**
Faire le Zéro avec de la pression dans la ligne. Pour faire le Zéro, il faut VRAIMENT 0 bar. Si la vanne fuit et qu'il y a 0.5 bar, ton Zéro sera faux. Vérifie que la pression est bien à 0, purge, attends.""",
"qcm": [
{"q": "Q1 - 4.50 mA à 0 bar et 20.50 mA à 10 bar. C'est :", "options": ["A) Span", "B) Zéro", "C) Linéarité", "D) Câble"], "rep": "B) Zéro", "expl": "Décalage de +0.50 partout = Zéro."},
{"q": "Q2 - 4.00 mA à 0 bar (bon) et 19.00 mA à 10 bar (faux). C'est :", "options": ["A) Zéro", "B) Span", "C) Linéarité", "D) Alimentation"], "rep": "B) Span", "expl": "Bas bon, haut faux = Span."},
{"q": "Q3 - 0% bon, 100% bon, 50% faux. C'est :", "options": ["A) Zéro", "B) Span", "C) Linéarité", "D) Polarité"], "rep": "C) Linéarité", "expl": "Milieu tordu = Linéarité. Souvent capteur mort."},
{"q": "Q4 - Dans quel ordre on règle ?", "options": ["A) Span puis Zéro", "B) Zéro puis Span, puis revérifie Zéro", "C) Milieu d'abord", "D) Au hasard"], "rep": "B) Zéro puis Span, puis revérifie Zéro", "expl": "Toujours Zéro d'abord, puis Span."}
]},
"CH9": {"titre": "Chapitre 9 : Débit par DP - La Racine Carrée",
"prerequis": "Chapitres 2, 4 et 6. Tu dois savoir : 4-20 mA, SPAN, Calibration. Tu dois aussi savoir : Racine(4) = 2, Racine(0.25) = 0.5. C'est tout.",
"objectifs": "A la fin, tu sauras : 1) Expliquer le diaphragme et la DP, 2) Utiliser Débit = K x Racine(DP), 3) Calculer K, 4) Ne plus dire 'DP 50% = Débit 50%' (c'est faux).",
"cours": """**1. Le Principe - Le Diaphragme :**
On met un diaphragme (une plaque avec un trou) dans la tuyauterie. Quand le fluide passe, ça crée une Différence de Pression (DP) entre avant et après le diaphragme.
Plus le débit est grand, plus la DP est grande. Mais pas en ligne droite : c'est une RACINE CARREE. C'est la physique, on ne peut pas changer.

**2. La Formule :**
Débit = K x Racine(DP)
K = Débit Max / Racine(DP Max)
Exemple complet : Débit Max = 100 m3/h pour DP Max = 500 mbar.
K = 100 / Racine(500) = 100 / 22.36 = 4.47.
Si DP = 125 mbar, Débit = 4.47 x Racine(125) = 4.47 x 11.18 = 50 m3/h.
Vérifie : 125 mbar = 25% de DP Max, mais Débit = 50% du Max. C'est la racine !

**3. La Règle Magique - A Retenir :**
DP x 4 = Débit x 2. Parce que Racine(4) = 2.
DP / 4 = Débit / 2.
Exemple : DP passe de 100 à 400 mbar (x4), Débit passe de 20 à 40 m3/h (x2). Pas x4 !
DP à 50% = Débit à 70.7% car Racine(0.5) = 0.707.

**4. Tableau à Retenir :**
DP 0% -> Débit 0%
DP 25% -> Débit 50%
DP 50% -> Débit 70.7%
DP 75% -> Débit 86.6%
DP 100% -> Débit 100%
Tu vois : la courbe est courbée, pas droite. C'est normal.

**5. Sur le Terrain :**
Tu calibres un FT. Tu appliques DP = 125 mbar sur un FT 0-500 mbar / 0-100 m3/h.
- DP = 25%, donc mA = 8.00 mA (car DP est linéaire en mA).
- Débit = 50 m3/h.
Ne confonds pas : le mA suit la DP (linéaire), pas le débit (racine). Le transmetteur envoie un mA qui correspond à la DP, et l'automate fait la racine pour afficher le débit.

**6. Erreur Classique :**
Un débutant voit DP à 50% et dit Débit à 50%. FAUX. DP à 50% = Débit à 70.7%. Si tu dis 50%, tu as 20% d'erreur. Sur le terrain, utilise cette app : tu rentres DP, elle te donne le Débit.""",
"qcm": [
{"q": "Q1 - DP x 4, le Débit fait ?", "options": ["A) x 4", "B) x 2", "C) x 8", "D) Ne change pas"], "rep": "B) x 2", "expl": "Racine(4) = 2. Donc Débit x2."},
{"q": "Q2 - Débit Max 100 m3/h pour DP Max 500 mbar. DP = 125 mbar, Débit = ?", "options": ["A) 25 m3/h", "B) 50 m3/h", "C) 75 m3/h", "D) 100 m3/h"], "rep": "B) 50 m3/h", "expl": "125 = 25% de DP, Racine(0.25)=0.5, donc 50% de Débit = 50 m3/h."},
{"q": "Q3 - DP à 50%, Débit à ?", "options": ["A) 50%", "B) 70.7%", "C) 25%", "D) 100%"], "rep": "B) 70.7%", "expl": "Racine(0.5) = 0.707 = 70.7%. Piège classique."},
{"q": "Q4 - Le mA du transmetteur FT suit :", "options": ["A) Le Débit (racine)", "B) La DP (linéaire)", "C) Ni l'un ni l'autre", "D) La température"], "rep": "B) La DP (linéaire)", "expl": "Le transmetteur envoie un mA pour la DP. C'est l'automate qui fait la racine pour le débit."}
]},
"CH10": {"titre": "Chapitre 10 : Vannes - PID - La Boucle Complète",
"prerequis": "Chapitres 1 à 4. Tu dois savoir : la boucle Mesurer -> Réfléchir -> Agir, et le 4-20 mA. Si tu ne sais pas ça, retourne au Chapitre 1.",
"objectifs": "A la fin, tu sauras : 1) Expliquer la boucle complète, 2) Expliquer P, I, D avec des mots simples, 3) Différencier vanne TOR et vanne de réglage, 4) Dépanner 'niveau ne monte pas'.",
"cours": """**1. La Boucle Complète - Le Film :**
Transmetteur MESURE -> Régulateur PID REFLECHIT -> Vanne AGIT.
Exemple : Cuve de niveau. LT mesure 2.5 m. Consigne = 3.0 m. Régulateur voit qu'il manque 0.5 m. Il demande à la vanne de s'ouvrir à 60%. La vanne s'ouvre, le niveau monte à 3.0 m. Le régulateur referme un peu. C'est un film en continu.

**2. PID - Expliqué Simplement :**
- P = Proportionnel : Plus l'erreur est grande, plus on agit fort. Ex : Erreur 1 m -> Vanne ouvre 50%. Erreur 0.1 m -> Vanne ouvre 5%. C'est la force.
- I = Intégral : Si l'erreur dure longtemps, on corrige petit à petit pour annuler l'erreur restante. Ex : Niveau reste à 2.9 m au lieu de 3.0 m depuis 10 minutes, l'Intégral ouvre un peu plus pour arriver à 3.0 m. C'est la patience.
- D = Dérivé : On anticipe. Si le niveau monte trop vite, on freine avant de dépasser. Ex : Niveau monte très vite, on referme un peu avant d'arriver à 3.0 m pour ne pas dépasser. C'est l'anticipation.
En simple : P = force, I = patience, D = anticipation.

**3. Les Vannes :**
- Vanne TOR : Tout Ouvert / Tout Fermé. Comme un interrupteur. Ex : Vanne d'arrêt, vanne de sécurité.
- Vanne de Réglage : Elle s'ouvre 0-100% progressivement. C'est elle qu'on utilise avec PID. Elle a un positionneur qui reçoit le 4-20 mA du régulateur.
- Vanne pneumatique : Elle a besoin d'air 4-6 bar pour bouger. Sans air, elle ne bouge pas, même si le régulateur demande 100%.

**4. Dépannage - Le Niveau ne Monte Pas :**
Le transmetteur est BON (tu l'as calibré). Le niveau ne monte pas. Tu vérifies dans cet ordre :
1. La vanne est-elle en AUTO ? Si elle est en MANUEL à 0%, elle ne bougera jamais.
2. Y a-t-il de l'air 4-6 bar pour la vanne ? Sans air, vanne bloquée.
3. La vanne est-elle bloquée manuellement ? Volant fermé ?
4. Le régulateur est-il en AUTO avec la bonne consigne ?
80% du temps, c'est une vanne en MANUEL ou pas d'air. Pas le transmetteur.

**5. Exercice :**
Cuve à 2.5 m, consigne 3.0 m, vanne à 0% en MANUEL. Que fais-tu ? Tu passes la vanne en AUTO, elle va s'ouvrir. Tu ne changes pas le transmetteur.""",
"qcm": [
{"q": "Q1 - Dans une boucle, qui REFLECHIT ?", "options": ["A) Le transmetteur", "B) Le régulateur PID", "C) La vanne", "D) Le capteur"], "rep": "B) Le régulateur PID", "expl": "Transmetteur = Mesure, Régulateur = Réfléchit, Vanne = Agit."},
{"q": "Q2 - Que fait le P dans PID ?", "options": ["A) Anticipe", "B) Agit proportionnellement à l'erreur", "C) Corrige lentement", "D) Rien"], "rep": "B) Agit proportionnellement à l'erreur", "expl": "P = Proportionnel. Grande erreur = grande action."},
{"q": "Q3 - Une vanne de réglage s'ouvre :", "options": ["A) Tout ou rien", "B) 0-100% progressivement", "C) Jamais", "D) Seulement à 50%"], "rep": "B) 0-100% progressivement", "expl": "Vanne TOR = tout ou rien. Vanne de réglage = 0-100%."},
{"q": "Q4 - Niveau ne monte pas, transmetteur BON. Tu vérifies d'abord :", "options": ["A) Tu changes le transmetteur", "B) Vanne en AUTO + Air + Blocage", "C) Tu changes le Druck", "D) Tu fais le Zéro"], "rep": "B) Vanne en AUTO + Air + Blocage", "expl": "Si transmetteur bon, problème après : vanne, air, manuel."}
]},
"CH11": {"titre": "Chapitre 11 : HART - Fieldbus - Le Transmetteur qui Parle",
"prerequis": "Chapitres 2 et 7. Tu dois savoir : 4-20 mA et câblage 2 fils. Si tu ne sais pas ça, retourne au Chapitre 2.",
"objectifs": "A la fin, tu sauras : 1) Expliquer HART en 1 phrase, 2) Citer 3 choses que HART permet, 3) Expliquer Fieldbus, 4) Choisir entre 4-20 mA, HART, Fieldbus.",
"cours": """**1. 4-20 mA Classique - Il ne dit qu'un chiffre :**
Il ne dit que : 12 mA = 5 bar. C'est tout. Il ne dit pas son TAG, son Range, s'il est malade, sa température électronique. C'est comme un homme qui ne dit qu'un nombre, sans parler.

**2. HART - Le Transmetteur qui Parle :**
HART = 4-20 mA + des phrases par-dessus. C'est comme si le transmetteur envoyait un SMS en plus du chiffre.
Avec un communicateur HART, tu peux :
- Lire le TAG, le Range, le diagnostic.
- Changer le Range SANS démonter le transmetteur. Tu restes au sol, tu changes 0-10 bar en 0-16 bar en 2 minutes.
- Voir : 'Capteur en défaut', 'Température électronique trop haute', 'Dérive'.
Attention : HART ne remplace PAS le 4-20 mA, il s'ajoute dessus. Le 4-20 mA reste pour l'automate.

**3. Fieldbus - Tout le Monde Parle sur le Même Câble :**
Foundation Fieldbus / Profibus : Plus de 4-20 mA. Tout le monde parle sur le même câble, comme un groupe WhatsApp.
Avantage : Beaucoup d'infos, câblage réduit (1 câble pour 10 appareils).
Inconvénient : Plus complexe, il faut être formé, et si le câble coupe, tout le segment tombe (10 appareils en panne d'un coup).
C'est pour les nouvelles usines.

**4. Sur le Terrain à Douala :**
90% c'est encore 4-20 mA + HART. Fieldbus, c'est pour les nouvelles usines (cimenterie neuve, brasserie neuve). Apprends d'abord HART, c'est ce qui te fera gagner du temps et de l'argent.
Exemple : Tu dois changer le Range d'un PT en haut d'un bac à 10 m de haut. Sans HART, tu montes, tu démontes, tu branches, tu descends. Avec HART, tu branches ton communicateur en bas, dans la salle, tu changes le Range en 2 minutes. Tu gagnes 1 heure.

**5. Vocabulaire :**
- Communicateur HART : Petite boîte qui parle au transmetteur.
- DD : Device Description = le dictionnaire pour que le communicateur comprenne le transmetteur.
- Segment Fieldbus : Le câble qui relie plusieurs appareils.""",
"qcm": [
{"q": "Q1 - Avec HART, tu peux :", "options": ["A) Changer le Range sans démonter", "B) Supprimer le 4-20 mA", "C) Faire le café", "D) Rien de plus"], "rep": "A) Changer le Range sans démonter", "expl": "HART = 4-20 mA + communication. Tu changes Range, TAG, diagnostics."},
{"q": "Q2 - Fieldbus, c'est :", "options": ["A) Un seul câble pour plusieurs appareils qui parlent", "B) Un 4-20 mA classique", "C) Un thermocouple", "D) Une vanne"], "rep": "A) Un seul câble pour plusieurs appareils qui parlent", "expl": "Comme un groupe WhatsApp, tout le monde sur le même câble."},
{"q": "Q3 - Le 4-20 mA classique ne dit que :", "options": ["A) Le TAG", "B) Un chiffre (le mA)", "C) Le diagnostic", "D) Le Range"], "rep": "B) Un chiffre (le mA)", "expl": "4-20 mA = juste un chiffre. HART ajoute les phrases."},
{"q": "Q4 - HART remplace-t-il le 4-20 mA ?", "options": ["A) Oui, il le remplace", "B) Non, il s'ajoute dessus", "C) Oui, il le supprime", "D) Non, il ne sert à rien"], "rep": "B) Non, il s'ajoute dessus", "expl": "HART = 4-20 mA + communication. Le 4-20 mA reste."}
]},
"CH12": {"titre": "Chapitre 12 : Les 10 Pannes de Douala - Dépannage Rapide + Examen Final",
"prerequis": "Tous les chapitres 1 à 11. Tu dois savoir : 4-20 mA, TAG, Range, Capteurs, Calibration, Zéro/Span, Débit DP, Vannes PID, HART. Si tu as sauté un chapitre, retourne le faire.",
"objectifs": "A la fin, tu sauras : 1) Dépanner en 10 minutes au lieu de 2 heures, 2) Appliquer la méthode ALIM -> CABLE -> VANNES -> PURGE, 3) Citer les 10 pannes et leurs symptômes, 4) Réussir l'examen final pour le Diplôme.",
"cours": """**1. La Méthode - A Appliquer TOUJOURS, dans cet ordre :**
Avant de dire 'transmetteur mort', vérifie TOUJOURS :
1. ALIM : Y a-t-il du 24V ? Fusible bon ?
2. CABLE : Fil coupé ? Humidité ? Polarité ?
3. VANNES : Vannes d'isolement ouvertes ? Vanne en AUTO ?
4. PURGE : Ligne bouchée ? Air dans la ligne ? Membrane bouchée ?
Si tu suis cet ordre, tu trouves 80% des pannes en 10 minutes.

**2. Les 10 Pannes de Douala - Avec Symptômes et Solutions :**
1. FIL COUPE - Symptôme : 0 mA. Solution : Vérifie câble, boîte de jonction, humidité.
2. 24V MANQUANT - Symptôme : 0 mA. Solution : Vérifie fusible, alimentation, disjoncteur.
3. VANNE FERMEE - Symptôme : Transmetteur lit 0 alors que process tourne. Solution : Ouvre les vannes d'isolement.
4. IMPULSION BOUCHEE - Symptôme : Mesure bloquée, ne bouge pas. Solution : Purge la ligne.
5. HUMIDITE - Symptôme : mA qui saute, qui danse. Douala = pluie + humidité. Solution : Sèche la boîte, mets du silicone, serre les presse-étoupes.
6. MAUVAIS RANGE - Symptôme : Mesure fausse de 60%, mais mA 'bon'. Solution : Vérifie Range plaque + automate.
7. POLARITE INVERSEE - Symptôme : Transmetteur ne démarre pas ou mA inversé. Solution : Inverse + / -.
8. AIR DANS LA LIGNE - Symptôme : Pour liquides, mesure qui danse. Solution : Purge.
9. ZERO QUI BOUGE - Symptôme : Transmetteur qui dérive avec la chaleur. Solution : Refais Zéro, si ça recommence, change-le.
10. OUBLI REMISE EN SERVICE - Symptôme : Tout est bon, mais l'usine dit 'ça ne marche pas'. Solution : Tu as oublié de rouvrir les vannes et remettre en AUTO. Rouvre, remets en AUTO.

**3. Cas Pratique - Tu es appelé :**
'Le niveau ne monte pas sur le bac 1'. Tu arrives. Tu fais :
- ALIM : 24V OK, mA = 12 mA (50%). Transmetteur bon.
- CABLE : OK.
- VANNES : Vanne d'entrée en MANUEL à 0%. Voilà la panne ! Tu passes en AUTO, le niveau monte. Tu n'as pas changé le transmetteur, tu as gagné 1 heure.

**4. Règle d'Or :**
Un bon dépanneur ne change JAMAIS un transmetteur avant d'avoir vérifié Alim, Câble, Vannes, Purge. 80% des 'transmetteurs morts' ne sont pas morts, c'est juste une vanne fermée ou un fusible.
Changer un transmetteur pour rien, c'est perdre 200.000 FCFA et 2 heures.

**5. Examen Final - Pour le Diplôme :**
Tu dois avoir au moins 30/48 aux QCM (tous les chapitres) + savoir faire un 5 points sur l'app (PV Min 0, PV Max 10 bar, PV 5 bar = 12.00 mA). Si tu as ça, tu es diplômé, Mention TRÈS BIEN. Tu peux travailler.""",
"qcm": [
{"q": "Q1 - Tu lis 0 mA. Tu vérifies en 1er :", "options": ["A) Tu changes le transmetteur", "B) Alim 24V + Fusible + Câble", "C) Tu fais le Span", "D) Tu changes la vanne"], "rep": "B) Alim 24V + Fusible + Câble", "expl": "0 mA = panne alim/câble dans 80% des cas. Jamais changer d'abord."},
{"q": "Q2 - La mesure danse, saute tout le temps à Douala. C'est souvent :", "options": ["A) Le Range", "B) Humidité / Eau dans la boîte", "C) Le thermocouple", "D) Le PID"], "rep": "B) Humidité / Eau dans la boîte", "expl": "Douala = humidité. Eau = faux contacts = mA qui saute."},
{"q": "Q3 - Après calibration, tu dois TOUJOURS :", "options": ["A) Partir vite", "B) Rouvrir les vannes + Remettre en AUTO", "C) Couper le 24V", "D) Fermer les vannes"], "rep": "B) Rouvrir les vannes + Remettre en AUTO", "expl": "Oubli classique : on laisse en manuel, l'usine appelle."},
{"q": "Q4 - Ordre de dépannage :", "options": ["A) Change transmetteur d'abord", "B) ALIM -> CABLE -> VANNES -> PURGE", "C) PURGE -> ALIM -> CABLE -> VANNES", "D) Au hasard"], "rep": "B) ALIM -> CABLE -> VANNES -> PURGE", "expl": "C'est la méthode. Toujours dans cet ordre."}
]},
}

st.title(f"🛠️ {L['titre']}")
st.caption("André Mavil Njikeu - Calibrateur + Vraie Ecole | Température - Pression - Débit DP - Niveau")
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
    st.session_state.photo_plaque = photo.getvalue(); st.image(photo, caption=f"Plaque - {tag}", width=300); st.success(L['photo_ok'])
elif st.session_state.photo_plaque is not None:
    st.image(st.session_state.photo_plaque, caption=f"Plaque - {tag}", width=300)
    if st.button(f"🗑️ {L['photo_del']}"): st.session_state.photo_plaque = None; st.rerun()
tab1, tab2, tab3, tab4 = st.tabs(["📊 Calibration", "🔄 Convertisseur", "📈 Courbe & Historique", "🎓 Ecole - Chapitre par Chapitre"])
def generer_excel():
    df_h = pd.DataFrame(st.session_state.historique); buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df_h.to_excel(writer, index=False, sheet_name="Calibration")
        infos = pd.DataFrame({"Info": ["Technicien", "TAG", "Type", "PV Min", "PV Max", "Date"], "Valeur": [technicien, tag, type_clean, pv_min, pv_max, datetime.now().strftime("%d/%m/%Y %H:%M")]})
        infos.to_excel(writer, index=False, sheet_name="Infos")
    buffer.seek(0); return buffer.getvalue()
def generer_diplome(nom, score):
    from fpdf import FPDF
    pdf = FPDF(orientation="L", unit="mm", format="A4"); pdf.add_page()
    pdf.set_fill_color(108, 92, 231); pdf.rect(0, 0, 297, 210, "F")
    pdf.set_fill_color(255, 255, 255); pdf.rect(8, 8, 281, 194, "F")
    pdf.set_text_color(108, 92, 231); pdf.set_font("Arial", "B", 32); pdf.cell(0, 25, clean_txt("DIPLOME"), ln=1, align="C")
    pdf.set_font("Arial", "", 16); pdf.cell(0, 10, clean_txt("ECOLE D'INSTRUMENTATION DE DOUALA - CHAPITRE PAR CHAPITRE"), ln=1, align="C")
    pdf.set_font("Arial", "", 13); pdf.cell(0, 10, clean_txt("Decerne a :"), ln=1, align="C")
    pdf.set_text_color(0, 0, 0); pdf.set_font("Arial", "B", 28); pdf.cell(0, 18, clean_txt(nom.upper()), ln=1, align="C")
    pdf.set_font("Arial", "", 14); pdf.cell(0, 10, clean_txt("Pour avoir reussi les 12 Chapitres avec Prerequis + QCM :"), ln=1, align="C")
    pdf.set_font("Arial", "", 11); pdf.cell(0, 7, clean_txt("4-20 mA | TT PT FT LT | PV LRV URV SPAN | Pt100 Thermocouple"), ln=1, align="C")
    pdf.cell(0, 7, clean_txt("Calibration Druck 5 Points | Plaque 2 Fils | Zero Span Linearite | Debit DP"), ln=1, align="C")
    pdf.cell(0, 7, clean_txt("Vannes PID | HART Fieldbus | 10 Pannes de Douala"), ln=1, align="C")
    pdf.ln(5); pdf.set_font("Arial", "B", 16); pdf.set_text_color(0, 184, 148)
    mention = "TRES BIEN" if score >= 38 else ("BIEN" if score >= 28 else "PASSABLE")
    pdf.cell(0, 10, clean_txt(f"MENTION : {mention} - Score QCM : {score} / 48"), ln=1, align="C")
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
        debit_max = st.number_input(f"{L['debitmax']} (m³/h)", value=2683.28, key="dmax"); k = debit_max / math.sqrt(pv_max) if pv_max > 0 else 0; st.info(f"{L['kfact']} : {k:.2f} | {L['form_dp']}")
    else: debit_max = 0; k = 0; st.info(L['form_lin'])
    st.markdown("---"); st.subheader(f"⚡ {L['cinq']}"); st.info(L['cinq_info'])
    pourcents = [0, 25, 50, 75, 100]; lignes_5 = []
    for i, pct in enumerate(pourcents):
        if is_dp: pv_point = (pct / 100) * pv_max; pv_theo_point = k * math.sqrt(pv_point) if pv_point >= 0 else 0; ma_theo_point = 4 + (pv_point / pv_max * 16) if pv_max > 0 else 4
        else: pv_point = pv_min + (pct / 100) * (pv_max - pv_min); pv_theo_point = pv_point; ma_theo_point = 4 + (pct / 100) * 16
        cA, cB, cC, cD = st.columns([1, 1, 1, 1])
        with cA: st.write(f"**{pct}%**")
        with cB: st.write(f"{pv_point:.1f} {unite_pv}")
        with cC: st.write(f"{ma_theo_point:.2f} mA")
        with cD: ma_lu_point = st.number_input(f"mA lu {pct}%", value=float(round(ma_theo_point, 2)), min_value=0.0, max_value=25.0, key=f"ma5_{pct}", label_visibility="collapsed")
        err_pct = (ma_lu_point - ma_theo_point) / 16 * 100; stat = L['bon'] if abs(err_pct) <= 0.5 else (L['surv'] if abs(err_pct) <= 1.0 else L['retal'])
        lignes_5.append({"Heure": datetime.now().strftime("%H:%M:%S"), "Type": type_clean, "TAG": tag, "PV": round(pv_point, 2), "PV Theo": round(pv_theo_point, 2), "mA Theo": round(ma_theo_point, 2), "mA Lu": ma_lu_point, "Erreur %": round(err_pct, 2), "Statut": stat, "Point": f"{pct}%"})
    if lignes_5:
        df5 = pd.DataFrame(lignes_5); st.dataframe(df5[["Point", "PV", "mA Theo", "mA Lu", "Erreur %", "Statut"]], use_container_width=True, hide_index=True)
        max_err = max([abs(x["Erreur %"]) for x in lignes_5])
        if max_err <= 0.5: st.success(f"✅ {L['bon']} - Erreur Max : {max_err:.2f}%")
        elif max_err <= 1.0: st.warning(f"⚠️ {L['surv']} - Erreur Max : {max_err:.2f}%")
        else: st.error(f"❌ {L['retal']} - Erreur Max : {max_err:.2f}%")
        if st.button(f"➕ {L['cinq_btn']}", use_container_width=True):
            for lig in lignes_5: st.session_state.historique.append(lig)
            st.success(f"✅ 5 points ajoutés ! Total : {len(st.session_state.historique)} tests")
    st.markdown("---"); st.subheader(f"3️⃣ {L['test']} - 1 Point")
    a, b = st.columns(2)
    with a: pv_mesure = st.number_input(f"{label_pv} ({unite_pv})", value=pv_app_def, key="pv1pt")
    with b: ma_lu = st.number_input(L['lu'], value=12.00, min_value=0.0, max_value=25.0, key="malu1pt")
    if is_dp: pv_theo = k * math.sqrt(pv_mesure) if pv_mesure >= 0 else 0; label_theo = "DÉBIT THÉORIQUE"; unite_theo = unite_debit; ma_theo = 4 + (pv_mesure / pv_max * 16) if pv_max > 0 else 4; dp_est = ((ma_lu - 4) / 16 * pv_max) if ma_lu >= 4 else 0; pv_estime = k * math.sqrt(dp_est) if dp_est >= 0 else 0
    else: span = pv_max - pv_min; ma_theo = 4 + ((pv_mesure - pv_min) / span * 16) if span != 0 else 4; pv_theo = pv_mesure; label_theo = L['applique']; unite_theo = unite_pv; pv_estime = pv_min + ((ma_lu - 4) / 16 * span) if ma_lu >= 4 else pv_min
    erreur = ma_lu - ma_theo; erreur_pct = erreur / 16 * 100; statut = L['bon'] if abs(erreur_pct) <= 0.5 else (L['surv'] if abs(erreur_pct) <= 1.0 else L['retal'])
    m1, m2, m3 = st.columns(3); m1.metric(label_theo, f"{pv_theo:.2f} {unite_theo}"); m2.metric(L['theo'], f"{ma_theo:.2f} mA"); m3.metric(L['lu2'], f"{ma_lu:.2f} mA")
    prog = pv_mesure / pv_max if is_dp and pv_max > 0 else ((pv_mesure - pv_min) / (pv_max - pv_min) if (pv_max - pv_min) != 0 else 0); st.progress(min(max(prog, 0.0), 1.0))
    st.info(f"{L['croit']} {ma_lu:.2f} mA {L['croit2']} : {pv_estime:.2f} {unite_theo} ({L['au_lieu']} {pv_theo:.2f})")
    if abs(erreur_pct) <= 0.5: st.success(f"✅ {L['bon']} - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA)")
    elif abs(erreur_pct) <= 1.0: st.warning(f"⚠️ {L['surv']} - Erreur : {erreur_pct:+.2f}%")
    else: st.error(f"❌ {L['retal']} - Erreur : {erreur_pct:+.2f}%")
    if st.button(f"➕ {L['ajouter']}", use_container_width=True):
        st.session_state.historique.append({"Heure": datetime.now().strftime("%H:%M:%S"), "Type": type_clean, "TAG": tag, "PV": pv_mesure, "PV Theo": round(pv_theo, 2), "mA Theo": round(ma_theo, 2), "mA Lu": ma_lu, "Erreur %": round(erreur_pct, 2), "Statut": statut, "Point": "1pt"}); st.success("✅ Test ajouté !")
    st.markdown("---"); st.subheader(f"📄 {L['rapport']}")
    if st.session_state.historique:
        try:
            from fpdf import FPDF
            pdf = FPDF(); pdf.add_page(); pdf.set_font("Arial", "B", 16); pdf.cell(0, 10, clean_txt("RAPPORT DE CALIBRATION - UNIVERSEL"), ln=1, align="C"); pdf.set_font("Arial", "", 11); pdf.cell(0, 8, clean_txt(f"Technicien : {technicien}"), ln=1); pdf.cell(0, 8, clean_txt(f"TAG : {tag} | Type : {type_clean}"), ln=1); pdf.cell(0, 8, clean_txt(f"Date : {datetime.now().strftime('%d/%m/%Y %H:%M')}"), ln=1); pdf.cell(0, 8, clean_txt(f"PV Min {pv_min} {unite_pv} | PV Max {pv_max} {unite_pv}"), ln=1)
            if st.session_state.photo_plaque is not None: pdf.cell(0, 8, clean_txt("Photo de la plaque : voir fichier image joint"), ln=1)
            pdf.ln(5); pdf.set_font("Arial", "B", 9); pdf.cell(22, 8, "Point", border=1); pdf.cell(22, 8, "PV", border=1); pdf.cell(22, 8, "PV Theo", border=1); pdf.cell(25, 8, "mA Theo", border=1); pdf.cell(25, 8, "mA Lu", border=1); pdf.cell(25, 8, "Erreur %", border=1); pdf.cell(49, 8, "Statut", border=1, ln=1); pdf.set_font("Arial", "", 9)
            for r in st.session_state.historique:
                pdf.cell(22, 8, clean_txt(str(r.get("Point", ""))), border=1); pdf.cell(22, 8, clean_txt(str(r["PV"])), border=1); pdf.cell(22, 8, clean_txt(str(r["PV Theo"])), border=1); pdf.cell(25, 8, clean_txt(str(r["mA Theo"])), border=1); pdf.cell(25, 8, clean_txt(str(r["mA Lu"])), border=1); pdf.cell(25, 8, clean_txt(str(r["Erreur %"])), border=1); pdf.cell(49, 8, clean_txt(str(r["Statut"])), border=1, ln=1)
            pdf.ln(10); pdf.cell(0, 8, clean_txt(f"Conclusion : {len(st.session_state.historique)} points testes."), ln=1); pdf.cell(0, 8, clean_txt(f"Signe : {technicien}"), ln=1)
            pdf_bytes = bytes(pdf.output()); st.download_button(f"📥 {L['pdf']}", data=pdf_bytes, file_name=f"Rapport_{tag}.pdf", mime="application/pdf", use_container_width=True)
            if st.session_state.photo_plaque is not None: st.download_button("📸 Télécharger la Photo de la Plaque (JPG)", data=st.session_state.photo_plaque, file_name=f"Plaque_{tag}.jpg", mime="image/jpeg", use_container_width=True)
        except Exception as e: st.warning(f"PDF en maintenance, utilise Excel. Erreur : {e}")
        excel_data = generer_excel(); st.download_button(f"📥 {L['excel']}", data=excel_data, file_name=f"Historique_{tag}.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
    else: st.info(L['ajoute_dabord'])
with tab2:
    st.subheader(f"🔄 {L['conv_p']}"); mbar = st.number_input(L['val_mbar'], value=500.0); c1, c2 = st.columns(2)
    with c1: st.metric("bar", f"{mbar/1000:.4f} bar"); st.metric("kPa", f"{mbar/10:.2f} kPa"); st.metric("Pa", f"{mbar*100:.0f} Pa")
    with c2: st.metric("psi", f"{mbar*0.0145038:.3f} psi"); st.metric("mmH2O", f"{mbar*10.1972:.1f} mmH2O"); st.metric("inH2O", f"{mbar*0.401463:.2f} inH2O")
    st.markdown("---"); st.subheader(f"🌡️ {L['conv_t']}"); tc = st.number_input(L['val_c'], value=100.0); st.metric("°F", f"{tc*9/5+32:.1f} °F"); st.metric("Kelvin", f"{tc+273.15:.2f} K")
with tab3:
    st.subheader(f"📈 {L['courbe']}")
    if is_dp: dps = np.linspace(0, pv_max, 11); debits = [k * math.sqrt(d) for d in dps]; df_courbe = pd.DataFrame({"DP (mbar)": dps.round(1), "Débit": np.round(debits, 2)}); st.line_chart(df_courbe.set_index("DP (mbar)")); st.dataframe(df_courbe, use_container_width=True)
    else: pvs = np.linspace(pv_min, pv_max, 11); mas = [4 + ((p - pv_min)/(pv_max-pv_min)*16) if pv_max!=pv_min else 4 for p in pvs]; df_courbe = pd.DataFrame({f"PV ({unite_pv})": np.round(pvs,2), "mA": np.round(mas,2)}); st.line_chart(df_courbe.set_index(f"PV ({unite_pv})")); st.dataframe(df_courbe, use_container_width=True)
    st.markdown("---"); st.subheader(f"📋 {L['hist']} ({len(st.session_state.historique)} tests)")
    if st.session_state.historique:
        st.dataframe(pd.DataFrame(st.session_state.historique), use_container_width=True)
        if st.button(f"🗑️ {L['effacer']}", use_container_width=True): st.session_state.historique = []; st.rerun()
    else: st.info(L['aucun'])
with tab4:
    st.markdown(f"""<div style="background: linear-gradient(90deg, #6C5CE7, #00B894); padding: 16px; border-radius: 12px; color: white; text-align: center;"><h2 style="margin:0;">🎓 {L['ecole']}</h2><p style="margin:5px 0 0 0;">12 Chapitres - Prérequis au Début - QCM à la Fin - Par André Mavil Njikeu - Douala</p></div>""", unsafe_allow_html=True)
    total_qcm = sum(st.session_state.scores_qcm.values()) if st.session_state.scores_qcm else 0
    st.markdown("---")
    col_s1, col_s2, col_s3 = st.columns(3)
    col_s1.metric("Score QCM Total", f"{total_qcm} / 48"); col_s2.metric("Chapitres Validés", f"{len([v for v in st.session_state.scores_qcm.values() if v>=3])} / 12"); col_s3.metric("Progression", f"{int(total_qcm/48*100)} %")
    st.progress(total_qcm/48 if total_qcm>0 else 0.0)
    st.info("📌 Comment ça marche : 1) Lis les PREREQUIS, 2) Lis les OBJECTIFS, 3) Lis le COURS en entier, 4) Fais les 4 QCM à la fin, 5) Valide ton score, 6) Passe au chapitre suivant.")
    if total_qcm >= 38:
        st.success(f"🏆 BRAVO {technicien} ! Tu as {total_qcm}/48. Diplôme Mention TRES BIEN débloqué !")
        try:
            diplome_bytes = generer_diplome(technicien, total_qcm); st.download_button(f"🏆 {L['diplome']}", data=diplome_bytes, file_name=f"Diplome_{technicien.replace(' ', '_')}.pdf", mime="application/pdf", use_container_width=True)
        except Exception as e: st.warning(f"Diplôme : {e}")
    elif total_qcm >= 28:
        st.warning(f"👏 Bien {technicien}, {total_qcm}/48. Encore un peu pour TRES BIEN (il faut 38/48).")
        try:
            diplome_bytes = generer_diplome(technicien, total_qcm); st.download_button(f"🏆 {L['diplome']} (Mention BIEN)", data=diplome_bytes, file_name=f"Diplome_{technicien.replace(' ', '_')}.pdf", mime="application/pdf", use_container_width=True)
        except: pass
    else:
        st.info(f"📚 {technicien}, fais les QCM chapitre par chapitre pour débloquer ton Diplôme. Il faut 28/48 pour BIEN, 38/48 pour TRES BIEN.")
    if st.button("🔄 Recommencer les QCM à zéro"): st.session_state.scores_qcm = {}; st.rerun()
    st.markdown("---")
    st.subheader("📚 Parcours - Chapitre par Chapitre")
    # Sommaire
    for key in list(CHAPITRES.keys()):
        coche = "✅" if st.session_state.scores_qcm.get(key, 0) >= 3 else ("📖" if key == "CH1" else "🔒")
        st.write(f"{coche} {CHAPITRES[key]['titre']} - Score : {st.session_state.scores_qcm.get(key, 0)} / 4")
    st.markdown("---")
    choix = st.selectbox("Choisis ton Chapitre :", list(CHAPITRES.keys()), format_func=lambda x: CHAPITRES[x]["titre"])
    data = CHAPITRES[choix]
    st.markdown(f"### {data['titre']}")
    st.markdown("#### 📌 1. PREREQUIS - Ce que tu dois déjà savoir AVANT de commencer")
    st.warning(f"📌 **PREREQUIS :** {data['prerequis']}")
    st.markdown("#### 🎯 2. OBJECTIFS - Ce que tu sauras faire APRES ce chapitre")
    st.success(f"🎯 **OBJECTIFS :** {data['objectifs']}")
    st.markdown("#### 📖 3. LE COURS - Lis tout, c'est bien garni et bien développé")
    st.markdown(data["cours"])
    st.markdown("---")
    st.markdown("#### ❓ 4. QCM DE FIN DE CHAPITRE - 4 Questions - Choisis la bonne réponse")
    st.write("La réponse est dans le cours au-dessus. Tu peux refaire autant de fois que tu veux. Il faut 3/4 pour valider le chapitre.")
    score_mod = 0
    for idx, q in enumerate(data["qcm"]):
        st.markdown(f"**{q['q']}**")
        rep_user = st.radio(f"Ta réponse Q{idx+1} - {choix}", q["options"], key=f"qcm_{choix}_{idx}", index=None)
        if rep_user is not None:
            if rep_user == q["rep"]: st.success(f"✅ BONNE REPONSE ! {q['expl']}"); score_mod += 1
            else: st.error(f"❌ Pas encore. La bonne réponse est : **{q['rep']}**. Explication : {q['expl']}")
    st.markdown("---")
    if st.button(f"✅ Valider mon score pour {data['titre']}", key=f"val_{choix}"):
        st.session_state.scores_qcm[choix] = score_mod
        if score_mod >= 3: st.success(f"🎉 CHAPITRE VALIDE ! Score : {score_mod} / 4. Tu peux passer au chapitre suivant. Score total : {sum(st.session_state.scores_qcm.values())} / 48")
        else: st.warning(f"Score : {score_mod} / 4. Il faut 3/4 pour valider. Relis le cours et refais le QCM, tu vas y arriver !")
        st.rerun()
    if choix in st.session_state.scores_qcm: st.info(f"Score déjà enregistré pour ce chapitre : {st.session_state.scores_qcm[choix]} / 4")
    st.markdown("---")
    st.write("**Exercice Terrain Final (Chapitre 12) :** Va dans Calibration, mets PV Min 0, PV Max 10 bar, PV 5 bar. Tu dois trouver 12.00 mA. Si tu trouves 12.00 + QCM 38/48, tu es vraiment diplômé !")
st.markdown("---")
st.caption("V7.5 V3 - André Mavil Njikeu | Photo + 5 Points + Vraie Ecole 12 Chapitres Prérequis + QCM + Diplôme | Sans Signature")
