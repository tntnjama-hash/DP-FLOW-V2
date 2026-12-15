import streamlit as st
import math
import pandas as pd
import numpy as np
from datetime import datetime
import io

st.set_page_config(page_title="ANDRE-MAVIL ACADEMY", page_icon="🎓", layout="centered")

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

langue = st.selectbox("🌍 Langue / Language / Idioma / Lingua", ["🇫🇷 Français", "🇬🇧 English", "🇪🇸 Español", "🇵🇹 Português"])

if "English" in langue:
    L = {"titre": "ANDRE-MAVIL ACADEMY - Calibrator + School", "choisis": "Choose your transmitter", "tech": "Technician", "tag": "TAG", "install": "Installation", "test": "Field Test", "applique": "Applied Value", "lu": "Current READ on Druck (mA)", "theo": "THEORETICAL mA", "lu2": "READ mA (Druck)", "ajouter": "Add this test to History", "rapport": "PDF + Excel Reports", "pdf": "Download PDF Report", "excel": "Download Excel File (.xlsx)", "hist": "History", "effacer": "Clear History", "aucun": "No test yet.", "ajoute_dabord": "Add 1 test first.", "form_lin": "Linear Formula : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Flow = K x sqrt(DP)", "croit": "With", "croit2": "mA read, transmitter thinks value is", "au_lieu": "instead of", "bon": "GOOD", "surv": "TO WATCH", "retal": "RE-CALIBRATE", "conv_p": "Pressure Converter", "conv_t": "Temperature Converter", "courbe": "Curve", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Max Flow", "val_mbar": "Value in mbar", "val_c": "Value in C", "kfact": "Auto K-Factor", "photo": "Photo of Transmitter Nameplate", "photo_btn": "Take / Choose a photo of the plate", "photo_ok": "Photo saved !", "photo_del": "Delete photo", "cinq": "5-Point Auto Calibration (0-25-50-75-100%)", "cinq_info": "Enter only the 5 mA READ.", "cinq_btn": "Add the 5 points to History", "point": "Point", "ecole": "ANDRE-MAVIL ACADEMY - Instrumentation - Chapter by Chapter", "diplome": "Download my Diploma (PDF)"}
    jours = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]; mois = ["January","February","March","April","May","June","July","August","September","October","November","December"]; type_temp, type_press, type_debit, type_niv = "Temperature", "Pressure", "Flow by DP (Square Root)", "Level"; unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
elif "Español" in langue:
    L = {"titre": "ANDRE-MAVIL ACADEMY - Calibrador + Escuela", "choisis": "Elige tu transmisor", "tech": "Técnico", "tag": "TAG", "install": "Instalación", "test": "Prueba en Campo", "applique": "Valor Aplicado", "lu": "Corriente LEIDA en Druck (mA)", "theo": "mA TEORICO", "lu2": "mA LEIDO (Druck)", "ajouter": "Añadir esta prueba al Historial", "rapport": "Informes PDF + Excel", "pdf": "Descargar Informe PDF", "excel": "Descargar Archivo Excel (.xlsx)", "hist": "Historial", "effacer": "Borrar Historial", "aucun": "Sin prueba.", "ajoute_dabord": "Añade primero 1 prueba.", "form_lin": "Formula Lineal : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Caudal = K x raiz(DP)", "croit": "Con", "croit2": "mA leido, el transmisor cree que el valor es", "au_lieu": "en vez de", "bon": "BUENO", "surv": "A VIGILAR", "retal": "RE-CALIBRAR", "conv_p": "Convertidor de Presion", "conv_t": "Convertidor de Temperatura", "courbe": "Curva", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Caudal Max", "val_mbar": "Valor en mbar", "val_c": "Valor en C", "kfact": "Factor K auto", "photo": "Foto de la Placa del Transmisor", "photo_btn": "Tomar / Elegir foto de la placa", "photo_ok": "Foto guardada !", "photo_del": "Borrar foto", "cinq": "Calibracion Auto 5 Puntos (0-25-50-75-100%)", "cinq_info": "Escribe solo los 5 mA LEIDOS.", "cinq_btn": "Añadir los 5 puntos al Historial", "point": "Punto", "ecole": "ANDRE-MAVIL ACADEMY - Instrumentacion - Capitulo por Capitulo", "diplome": "Descargar mi Diploma (PDF)"}
    jours = ["Lunes","Martes","Miércoles","Jueves","Viernes","Sábado","Domingo"]; mois = ["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]; type_temp, type_press, type_debit, type_niv = "Temperatura", "Presion", "Caudal por DP (Raiz Cuadrada)", "Nivel"; unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
elif "Português" in langue:
    L = {"titre": "ANDRE-MAVIL ACADEMY - Calibrador + Escola", "choisis": "Escolha seu transmissor", "tech": "Técnico", "tag": "TAG", "install": "Instalação", "test": "Teste em Campo", "applique": "Valor Aplicado", "lu": "Corrente LIDA no Druck (mA)", "theo": "mA TEORICO", "lu2": "mA LIDO (Druck)", "ajouter": "Adicionar este teste ao Histórico", "rapport": "Relatórios PDF + Excel", "pdf": "Baixar Relatório PDF", "excel": "Baixar Arquivo Excel (.xlsx)", "hist": "Histórico", "effacer": "Limpar Histórico", "aucun": "Nenhum teste.", "ajoute_dabord": "Adicione primeiro 1 teste.", "form_lin": "Formula Linear : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Vazao = K x raiz(DP)", "croit": "Com", "croit2": "mA lido, o transmissor pensa que o valor e", "au_lieu": "em vez de", "bon": "BOM", "surv": "A OBSERVAR", "retal": "RE-CALIBRAR", "conv_p": "Conversor de Pressao", "conv_t": "Conversor de Temperatura", "courbe": "Curva", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Vazao Max", "val_mbar": "Valor em mbar", "val_c": "Valor em C", "kfact": "Fator K auto", "photo": "Foto da Placa do Transmissor", "photo_btn": "Tirar / Escolher foto da placa", "photo_ok": "Foto salva !", "photo_del": "Apagar foto", "cinq": "Calibracao Auto 5 Pontos (0-25-50-75-100%)", "cinq_info": "Digite so os 5 mA LIDOS.", "cinq_btn": "Adicionar os 5 pontos ao Historico", "point": "Ponto", "ecole": "ANDRE-MAVIL ACADEMY - Instrumentacao - Capitulo por Capitulo", "diplome": "Baixar meu Diploma (PDF)"}
    jours = ["Segunda","Terça","Quarta","Quinta","Sexta","Sábado","Domingo"]; mois = ["Janeiro","Fevereiro","Marco","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"]; type_temp, type_press, type_debit, type_niv = "Temperatura", "Pressao", "Vazao por DP (Raiz Quadrada)", "Nivel"; unite_debit_list = ["m3/h", "L/s", "kg/h", "T/h"]
else:
    L = {"titre": "ANDRE-MAVIL ACADEMY - Calibrateur + Ecole", "choisis": "Choisis ton transmetteur", "tech": "Technicien", "tag": "TAG", "install": "Installation", "test": "Test Terrain", "applique": "Valeur Appliquée", "lu": "Courant LU sur Druck (mA)", "theo": "mA THÉORIQUE", "lu2": "mA LU (Druck)", "ajouter": "Ajouter ce test à l'Historique", "rapport": "Rapports PDF + Excel", "pdf": "Télécharger le Rapport PDF", "excel": "Télécharger le Fichier Excel (.xlsx)", "hist": "Historique", "effacer": "Effacer Historique", "aucun": "Aucun test.", "ajoute_dabord": "Ajoute d'abord 1 test à l'historique.", "form_lin": "Formule Linéaire : mA = 4 + (PV - Min) / (Max - Min) x 16", "form_dp": "Débit = K x racine(DP)", "croit": "Avec", "croit2": "mA lu, le transmetteur croit que la valeur est", "au_lieu": "au lieu de", "bon": "BON", "surv": "A SURVEILLER", "retal": "A RE-ETALONNER", "conv_p": "Convertisseur Pression", "conv_t": "Convertisseur Température", "courbe": "Courbe", "pvmin": "PV Min", "pvmax": "PV Max", "debitmax": "Débit Max", "val_mbar": "Valeur en mbar", "val_c": "Valeur en °C", "kfact": "K-Facteur auto", "photo": "Photo de la Plaque du Transmetteur", "photo_btn": "Prendre / Choisir une photo de la plaque", "photo_ok": "Photo enregistrée !", "photo_del": "Supprimer la photo", "cinq": "Calibration Auto 5 Points (0-25-50-75-100%)", "cinq_info": "Tu rentres SEULEMENT les 5 mA LUS.", "cinq_btn": "Ajouter les 5 points à l'Historique", "point": "Point", "ecole": "ANDRE-MAVIL ACADEMY - Instrumentation - Chapitre par Chapitre", "diplome": "Télécharger mon Diplôme (PDF)"}
    jours = ["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"]; mois = ["Janvier","Fevrier","Mars","Avril","Mai","Juin","Juillet","Aout","Septembre","Octobre","Novembre","Decembre"]; type_temp, type_press, type_debit, type_niv = "Température", "Pression", "Débit par DP (Racine Carrée)", "Niveau"; unite_debit_list = ["m³/h", "L/s", "kg/h", "T/h"]

# ==================== 📚 ANDRE-MAVIL ACADEMY - RELUE MOT A MOT ====================
CHAPITRES = {
"CH1": {"titre": "Chapitre 1 : Découvrir l'instrumentation - À quoi cela sert-il ?",
"prerequis": "Aucun prérequis. Il suffit de savoir lire et compter, et d'avoir déjà vu une usine, un réservoir ou une chaudière. Si tu sais ce qu'est un thermomètre, tu peux commencer.",
"objectifs": "À la fin de ce chapitre, tu sauras : 1) Expliquer ce qu'est l'instrumentation en une phrase. 2) Citer les quatre grandeurs mesurées : la température, la pression, le débit et le niveau. 3) Expliquer la boucle Mesurer, Réfléchir, Agir. 4) Donner trois exemples concrets à Douala.",
"cours": """**1. Qu'est-ce que l'instrumentation ?**
L'instrumentation est l'ensemble des appareils qui permettent de mesurer, de contrôler et de sécuriser une usine sans rester à côté de la machine.
Sans instrumentation, il faudrait un homme devant chaque cuve, avec un thermomètre à la main, 24 heures sur 24. Ce serait impossible.
Avec l'instrumentation, un seul opérateur, dans une salle de contrôle, voit 200 cuves sur des écrans.

**2. Les quatre grandeurs de base. À connaître par cœur.**
- LA TEMPÉRATURE : on la mesure en degrés Celsius. Exemple : un four à 600 degrés, une cuve d'eau à 80 degrés.
- LA PRESSION : on la mesure en bar, en mbar ou en psi. Exemple : une tuyauterie à 10 bar, un réservoir à 2 bar.
- LE DÉBIT : on le mesure en mètres cubes par heure ou en litres par seconde. Exemple : une pompe qui envoie 100 mètres cubes par heure d'eau.
- LE NIVEAU : on le mesure en mètres, en pourcentage ou en millimètres. Exemple : un bac rempli à 3,5 mètres, soit 70 pour cent.
Si tu ne sais pas laquelle tu mesures, tu ne peux rien calibrer. C'est la base du métier.

**3. La boucle. Le cœur du métier.**
Toute usine fonctionne sur la même boucle, toujours dans cet ordre :
1. MESURER : le transmetteur mesure. Exemple : le LT mesure le niveau. Le niveau est de 2,5 mètres.
2. RÉFLÉCHIR : le régulateur ou l'automate compare avec la consigne. Exemple : la consigne est de 3,0 mètres. Il manque 0,5 mètre.
3. AGIR : la vanne agit. Exemple : elle s'ouvre pour remplir jusqu'à 3,0 mètres.
Si l'un des trois est en panne, toute la boucle est en panne. Ton travail consiste à trouver lequel des trois est en panne.

**4. Trois exemples concrets à Douala.**
- Brasserie : on mesure la température de la cuve de fermentation, avec un TT. Si elle est trop élevée, on refroidit.
- Station d'eau : on mesure le niveau du réservoir, avec un LT. S'il est bas, on démarre la pompe.
- Cimenterie : on mesure la pression du four, avec un PT. Si elle est trop haute, on ouvre une vanne de sécurité.

**5. Pourquoi est-ce un beau métier ?**
Parce que sans toi, l'usine s'arrête. Un transmetteur mal calibré, c'est un produit raté, une cuve qui déborde, un accident. Tu es le médecin des machines.

**6. Vocabulaire à retenir.**
- Le capteur : celui qui sent.
- Le transmetteur : celui qui convertit en 4-20 mA et qui envoie.
- Le régulateur : celui qui réfléchit.
- L'actionneur, la vanne : celui qui agit.
- La salle de contrôle : l'endroit où l'on voit tout.

**7. C'est quoi, une cuve ?**
Une cuve est un grand réservoir, un grand contenant pour stocker un liquide. Exemple : une cuve d'eau, une cuve de gasoil, une cuve de fermentation.""",
"qcm": [
{"q": "Q1 - L'instrumentation sert à quoi ?", "options": ["A) À réparer les moteurs", "B) À mesurer, à contrôler et à sécuriser une usine", "C) À nettoyer les cuves", "D) À faire du café"], "rep": "B) À mesurer, à contrôler et à sécuriser une usine", "expl": "C'est la définition de base : mesurer, contrôler, sécuriser."},
{"q": "Q2 - Quelles sont les quatre grandeurs de base ?", "options": ["A) La température, la pression, le débit, le niveau", "B) La vitesse, le poids, la couleur, l'odeur", "C) La tension, le courant, la puissance, la résistance", "D) La longueur, la largeur, la hauteur, le poids"], "rep": "A) La température, la pression, le débit, le niveau", "expl": "Retiens TPDN : Température, Pression, Débit, Niveau."},
{"q": "Q3 - Dans la boucle, qui agit ?", "options": ["A) Le transmetteur", "B) Le régulateur", "C) La vanne", "D) Le capteur"], "rep": "C) La vanne", "expl": "Le transmetteur mesure, le régulateur réfléchit, la vanne agit."},
{"q": "Q4 - Une cuve doit être à 3,0 mètres. Elle est à 2,5 mètres. Que fait le régulateur ?", "options": ["A) Il ferme la vanne", "B) Il ouvre la vanne pour remplir la cuve", "C) Il arrête le transmetteur", "D) Il ne fait rien"], "rep": "B) Il ouvre la vanne pour remplir la cuve", "expl": "Il manque 0,5 mètre, donc il faut remplir. Il ouvre la vanne d'entrée."}
]},
"CH2": {"titre": "Chapitre 2 : Le signal 4-20 mA - Le langage des transmetteurs",
"prerequis": "Chapitre 1 validé. Tu dois connaître les quatre grandeurs, TPDN, et la boucle Mesurer, Réfléchir, Agir. Tu dois aussi savoir calculer : 5 fois 16 divisé par 10 égale 8. C'est le seul calcul nécessaire.",
"objectifs": "À la fin, tu sauras : 1) Expliquer pourquoi on utilise 4-20 mA et non 0-20 mA. 2) Convertir les pourcentages en mA et les mA en pourcentages pour 0, 25, 50, 75 et 100 pour cent. 3) Utiliser la formule mA égale 4 plus (PV moins Min) divisé par (Max moins Min) fois 16. 4) Interpréter 0 mA et 24 mA.",
"cours": """**1. Pourquoi ne dit-on jamais 0-20 mA ?**
Imagine : tu lis 0 mA. Est-ce que cela veut dire pression à 0 pour cent, ou fil coupé ? Tu ne sais pas. C'est dangereux.
Avec 4-20 mA, c'est clair :
- 0 mA veut dire PANNE. Fil coupé, fusible grillé, pas de 24 volts. Ce n'est jamais une mesure.
- 4 mA veut dire 0 pour cent. C'est la mesure basse.
- 20 mA veut dire 100 pour cent. C'est la mesure haute.
- Les 4 mA servent aussi à ALIMENTER le transmetteur en 2 fils. C'est son courant de vie.

**2. Le tableau magique. À apprendre par cœur.**
0 pour cent égale 4 mA.
25 pour cent égale 8 mA.
50 pour cent égale 12 mA.
75 pour cent égale 16 mA.
100 pour cent égale 20 mA.
Astuce : chaque 25 pour cent égale plus 4 mA. Tu peux vérifier un transmetteur en 10 secondes, sans calculatrice.

**3. La formule. La plus importante du métier.**
mA égale 4 plus (PV moins Min) divisé par (Max moins Min) fois 16.
Et dans l'autre sens :
PV égale Min plus (mA moins 4) divisé par 16 fois (Max moins Min).

**Exemple 1. De PV vers mA.**
Transmetteur 0-10 bar. Tu appliques 5 bar.
mA égale 4 plus (5 moins 0) divisé par (10 moins 0) fois 16. Cela fait 4 plus 0,5 fois 16. Cela fait 4 plus 8. Cela fait 12,00 mA. Si tu lis 12,00 mA, c'est PARFAIT.

**Exemple 2. De mA vers PV.**
Transmetteur 0-200 degrés. Tu lis 8 mA. Quelle température le transmetteur croit-il mesurer ?
PV égale 0 plus (8 moins 4) divisé par 16 fois 200. Cela fait 0,25 fois 200. Cela fait 50 degrés. Le transmetteur croit qu'il fait 50 degrés.

**Exemple 3. Cas réel.**
Transmetteur 0-10 bar. Tu appliques 5 bar. En théorie, tu dois lire 12 mA. Mais tu lis 12,50 mA.
Erreur égale (12,50 moins 12,00) divisé par 16 fois 100. Cela fait 3,12 pour cent. C'est supérieur à 1 pour cent, donc il est À RE-ÉTALONNER.

**4. Les valeurs anormales à connaître.**
- 3,80 mA veut dire en dessous de 0 pour cent. Le capteur est en défaut bas.
- 21,50 mA veut dire au-dessus de 100 pour cent. Le capteur est en défaut haut.
- 0,00 mA veut dire fil coupé.
- 24,00 mA veut dire court-circuit ou transmetteur en défaut.
Si tu vois 3,8 mA ou 21,5 mA, ne fais pas de zéro. Cherche la panne du capteur.

**5. Exercice à faire sur l'application.**
Va dans Calibration. Mets PV Min 0, PV Max 10 bar, PV 7,5 bar. Calcule à la main. mA égale 4 plus 0,75 fois 16. Cela fait 16,00 mA. Vérifie sur l'application. Si tu trouves 16,00, tu as compris.""",
"qcm": [
{"q": "Q1 - Pourquoi utilise-t-on 4-20 mA et non 0-20 mA ?", "options": ["A) Parce que c'est plus joli", "B) Pour détecter un fil coupé, 0 mA veut dire panne, et pour alimenter le transmetteur", "C) Parce que c'est moins cher", "D) Pour aller plus vite"], "rep": "B) Pour détecter un fil coupé, 0 mA veut dire panne, et pour alimenter le transmetteur", "expl": "0 mA veut dire panne, jamais une mesure. Et 4 mA veut dire alimentation en 2 fils."},
{"q": "Q2 - 75 pour cent correspondent à combien de mA ?", "options": ["A) 4 mA", "B) 8 mA", "C) 12 mA", "D) 16 mA"], "rep": "D) 16 mA", "expl": "0 pour cent égale 4, 25 pour cent égale 8, 50 pour cent égale 12, 75 pour cent égale 16, 100 pour cent égale 20."},
{"q": "Q3 - Transmetteur 0-10 bar, PV égale 2,5 bar. Quel est le mA théorique ?", "options": ["A) 4 mA", "B) 8 mA", "C) 12 mA", "D) 20 mA"], "rep": "B) 8 mA", "expl": "2,5 bar égale 25 pour cent de 10 bar. 25 pour cent égale 8 mA."},
{"q": "Q4 - Tu lis 0,00 mA. Que fais-tu ?", "options": ["A) Tu dis que la pression est à 0", "B) Tu vérifies le 24 volts, le fusible et le câble. C'est une panne.", "C) Tu fais le zéro", "D) Tu changes le range"], "rep": "B) Tu vérifies le 24 volts, le fusible et le câble. C'est une panne.", "expl": "0 mA n'est jamais une mesure. C'est un fil coupé ou une absence de 24 volts."}
]},
"CH3": {"titre": "Chapitre 3 : TT - PT - FT - LT - Savoir lire un TAG",
"prerequis": "Chapitres 1 et 2. Tu dois connaître les quatre grandeurs et le 4-20 mA. 0 pour cent égale 4, 50 pour cent égale 12, 100 pour cent égale 20. Si ce n'est pas le cas, retourne au chapitre 2.",
"objectifs": "À la fin, tu sauras : 1) Décoder n'importe quel TAG en 5 secondes. 2) Expliquer les trois parties d'un transmetteur : capteur, électronique, sortie. 3) Ne plus confondre FT et TT. 4) Trouver le bon transmetteur sur un plan.",
"cours": """**1. Le TAG. La carte d'identité.**
Exemple : PT-1001. On le lit en deux parties :
- Première lettre : CE QU'IL MESURE. P veut dire Pression, T veut dire Température, F veut dire Flow, débit, L veut dire Level, niveau.
- Deuxième lettre : T veut dire Transmetteur. Toujours T.
- Chiffres : numéro de boucle. Exemple : 1001 veut dire zone 10, boucle 01.
Donc PT-1001 veut dire transmetteur de pression, boucle 1001. TT-2005 veut dire transmetteur de température, boucle 2005.

**2. Tableau complet.**
TT veut dire Temperature Transmitter. Il mesure la température, en degrés.
PT veut dire Pressure Transmitter. Il mesure la pression, en bar ou en mbar.
FT veut dire Flow Transmitter. Il mesure le débit, en mètres cubes par heure.
LT veut dire Level Transmitter. Il mesure le niveau, en mètres ou en pourcent.
Il existe aussi AT, analyseur, et ST, vitesse. Mais dans 90 pour cent des cas, c'est TT, PT, FT, LT.

**3. Les trois parties d'un transmetteur. L'image à retenir.**
- LE CAPTEUR, c'est le NEZ. Il sent. Exemple : membrane pour la pression, Pt100 pour la température.
- L'ÉLECTRONIQUE, c'est le CERVEAU. Elle convertit ce que sent le nez en 4-20 mA.
- LA SORTIE, c'est la BOUCHE. Elle parle à l'automate en 4-20 mA.
Si le nez est bouché, le cerveau dit n'importe quoi, même s'il est bon. C'est pour cela qu'on purge.

**4. Exemple à Douala.**
Tu arrives sur un bac. Sur le plan, tu vois LT-3002. Sans ouvrir la documentation, tu sais déjà : c'est un niveau, boucle 3002. Tu prends ton échelle et ta clé, et tu vas au bon endroit. C'est cela, être professionnel. Le débutant, lui, cherche pendant 30 minutes.

**5. Erreur à ne jamais commettre.**
Remplacer un PT par un TT parce que cela ressemble. Physiquement, ils se ressemblent. Mais l'automate attend une pression et reçoit une température. Tout est faux. Vérifie toujours le TAG sur la PLAQUE avant de démonter. La photo de la plaque est obligatoire.

**6. Exercice.**
Sur une tuyauterie d'eau, tu vois FT-101. Qu'est-ce que c'est ? Réponse : un transmetteur de débit, boucle 101. Il mesure le débit d'eau en mètres cubes par heure. Si tu lis 12 mA et que son range est 0-100 mètres cubes par heure, le débit est de 50 mètres cubes par heure.""",
"qcm": [
{"q": "Q1 - Que veut dire PT-1001 ?", "options": ["A) Transmetteur de température", "B) Transmetteur de pression, boucle 1001", "C) Transmetteur de débit", "D) Transmetteur de niveau"], "rep": "B) Transmetteur de pression, boucle 1001", "expl": "P veut dire pression, T veut dire transmetteur, 1001 veut dire numéro de boucle."},
{"q": "Q2 - Quelle partie convertit en 4-20 mA ?", "options": ["A) Le capteur", "B) Le câble", "C) L'électronique", "D) La vanne"], "rep": "C) L'électronique", "expl": "Le capteur sent, l'électronique convertit, la sortie envoie."},
{"q": "Q3 - FT-2005 mesure quoi ?", "options": ["A) Une température", "B) Une pression", "C) Un débit", "D) Un niveau"], "rep": "C) Un débit", "expl": "F veut dire Flow, débit."},
{"q": "Q4 - Avant de démonter un transmetteur, que dois-tu vérifier ?", "options": ["A) La couleur", "B) Le TAG sur la plaque et faire une photo", "C) Le prix", "D) La date"], "rep": "B) Le TAG sur la plaque et faire une photo", "expl": "Ne jamais démonter sans vérifier le TAG. Sinon, tu montes le mauvais appareil."}
]},
"CH4": {"titre": "Chapitre 4 : PV - LRV - URV - SPAN - Le range",
"prerequis": "Chapitres 2 et 3. Tu dois connaître le 4-20 mA et décoder un TAG. Tu dois aussi savoir calculer : SPAN égale URV moins LRV. C'est une simple soustraction.",
"objectifs": "À la fin, tu sauras : 1) Définir PV, LRV, URV et SPAN sans hésiter. 2) Calculer le SPAN. 3) Expliquer pourquoi le transmetteur et l'automate doivent avoir le même range. 4) Détecter un mauvais range sur le terrain.",
"cours": """**1. Les quatre mots. À ne plus jamais confondre.**
- PV veut dire Process Value. C'est la VRAIE valeur en ce moment. Exemple : la pression réelle dans la tuyauterie est de 5,2 bar.
- LRV veut dire Lower Range Value. C'est la valeur pour 4 mA. C'est le bas. Exemple : 0 bar.
- URV veut dire Upper Range Value. C'est la valeur pour 20 mA. C'est le haut. Exemple : 10 bar.
- SPAN égale URV moins LRV. C'est l'étendue. Exemple : 10 moins 0 égale 10 bar. C'est la distance entre le bas et le haut.

**2. Exemple complet.**
Transmetteur PT 0-10 bar. LRV égale 0, URV égale 10, SPAN égale 10.
- Si PV égale 0 bar, mA égale 4,00.
- Si PV égale 5 bar, mA égale 12,00.
- Si PV égale 10 bar, mA égale 20,00.
Si tu changes le LRV à 2 bar, alors 2 bar égale 4 mA, 10 bar égale 20 mA, SPAN égale 8 bar. Tout change.

**3. Pourquoi est-ce CRITIQUE ?**
Le transmetteur et l'automate doivent avoir EXACTEMENT le même range. Sinon, c'est la catastrophe.
Exemple : transmetteur réglé 0-10 bar, mais automate réglé 0-16 bar.
Tu appliques 5 bar. Le transmetteur envoie 12 mA, soit 50 pour cent. L'automate croit : 50 pour cent de 16 bar égale 8 bar. Il affiche 8 bar au lieu de 5 bar. Erreur de 3 bar. L'opérateur ouvre la mauvaise vanne.

**4. Cas à Douala. Le piège classique.**
On n'a pas de 0-10 bar en stock, on monte un 0-16 bar en attendant. Sans modifier le range dans l'automate, la mesure est fausse. Le chef dit : Le transmetteur est nul. Non, c'est le range qui est faux. Vérifie toujours le LRV et l'URV sur la plaque ET dans l'automate. Les deux doivent être identiques.

**5. Comment vérifier le range ?**
1. Lis la plaque : RANGE 0-10 bar.
2. Demande à l'opérateur ou regarde dans l'automate : RANGE 0-10 bar ?
3. Si c'est différent, tu as trouvé la panne. Tu corriges le range, tu ne changes pas le transmetteur.

**6. Exercice.**
LT 0-5 mètres. LRV égale 0, URV égale 5, SPAN égale 5 mètres. PV égale 2,5 mètres. C'est 50 pour cent, donc 12 mA. Si tu lis 12 mA, c'est bon. Si tu lis 8 mA, le transmetteur croit que le niveau est de 1,25 mètre. Il y a un problème.""",
"qcm": [
{"q": "Q1 - SPAN égale quoi ?", "options": ["A) LRV plus URV", "B) URV moins LRV", "C) PV plus LRV", "D) 20 moins 4"], "rep": "B) URV moins LRV", "expl": "SPAN égale haut moins bas, donc URV moins LRV."},
{"q": "Q2 - LRV 0 bar, URV 10 bar. SPAN égale quoi ?", "options": ["A) 0 bar", "B) 5 bar", "C) 10 bar", "D) 20 bar"], "rep": "C) 10 bar", "expl": "10 moins 0 égale 10 bar."},
{"q": "Q3 - Transmetteur 0-10 bar, automate 0-16 bar. PV 5 bar, l'automate affiche quoi ?", "options": ["A) 5 bar", "B) 8 bar", "C) 10 bar", "D) 12 bar"], "rep": "B) 8 bar", "expl": "12 mA égale 50 pour cent. 50 pour cent de 16 bar égale 8 bar. C'est faux, le range est différent."},
{"q": "Q4 - Pour vérifier un range, tu regardes quoi ?", "options": ["A) Seulement la plaque", "B) Seulement l'automate", "C) La plaque et l'automate, les deux doivent être identiques", "D) Ni l'un ni l'autre"], "rep": "C) La plaque et l'automate, les deux doivent être identiques", "expl": "Les deux doivent être identiques, sinon la mesure est fausse."}
]},
"CH5": {"titre": "Chapitre 5 : Pt100 - Thermocouple - Cellule - Les capteurs",
"prerequis": "Chapitres 2 à 4. Tu dois connaître : le 4-20 mA, le TAG et le range. Tu dois aussi savoir : ohm veut dire résistance, mV veut dire millivolt. C'est tout.",
"objectifs": "À la fin, tu sauras : 1) Expliquer Pt100, thermocouple type K et cellule. 2) Choisir le bon capteur selon la température. 3) Câbler un Pt100 3 fils. 4) Diagnostiquer une polarité inversée.",
"cours": """**1. Pt100. Le précis.**
C'est une résistance en platine. À 0 degré, elle fait 100 ohms. D'où le nom : Pt, platine, plus 100, ohms.
Quand la température monte, la résistance monte. L'électronique mesure la résistance et la convertit en 4-20 mA.
- Plage : de moins 50 degrés à plus 200 degrés. Très précis, plus ou moins 0,5 degré.
- Utilisé pour : les cuves, l'eau, les produits alimentaires, la climatisation, la brasserie.
- En 3 fils : on compense la résistance du câble. C'est le plus courant.
- En 2 fils : petite erreur si le câble est long, car on mesure aussi la résistance du câble.
Exemple : une cuve d'eau à 80 degrés. Pt100, parfait.

**2. Thermocouple type K. Le costaud.**
Ce sont deux métaux différents soudés ensemble. Quand cela chauffe, cela crée des millivolts, mV. Plus c'est chaud, plus il y a de mV.
- Plage : de moins 200 degrés à plus 1 200 degrés. Moins précis, plus ou moins 2 degrés, mais il supporte le four.
- Utilisé pour : le four, la chaudière, le brûleur, l'échappement, la cimenterie.
- Attention à la POLARITÉ : plus, moins. Si tu inverses, la température affichée BAISSE quand cela chauffe. C'est le piège classique. Pour le type K : fil jaune égale plus, fil rouge égale moins.
Exemple : un four à 600 degrés. Thermocouple K, JAMAIS Pt100, il serait détruit.

**3. Cellule de pression.**
Une membrane qui se déforme avec la pression. Plus il y a de pression, plus elle se déforme. La déformation devient 4-20 mA.
- Si la membrane est bouchée par du produit, ciment ou boue, la mesure est fausse. Il faut purger ou nettoyer.
- Ne jamais appuyer sur la membrane avec un tournevis, tu la détruis.

**4. Comment choisir ? Le tableau.**
Température douce, de 0 à 200 degrés, et précise. Choisis Pt100.
Température très chaude, plus de 400 degrés. Choisis thermocouple K.
Pression. Choisis cellule.
Tu ne mets jamais un Pt100 dans un four à 600 degrés. Tu ne mets jamais un thermocouple pour mesurer de l'eau à 20 degrés avec précision.

**5. Dépannage capteur.**
- Pt100 qui affiche moins 50 degrés tout le temps : fil coupé, résistance infinie.
- Pt100 qui affiche une valeur très basse et fixe : court-circuit, résistance proche de 0.
- Thermocouple qui baisse quand cela chauffe : polarité inversée, inverse les fils.
- Cellule qui ne bouge pas : membrane bouchée, purge.""",
"qcm": [
{"q": "Q1 - À 0 degré, un Pt100 fait combien ?", "options": ["A) 0 ohm", "B) 50 ohms", "C) 100 ohms", "D) 1 000 ohms"], "rep": "C) 100 ohms", "expl": "Pt100 veut dire platine, 100 ohms à 0 degré."},
{"q": "Q2 - Pour un four à 600 degrés, tu choisis quoi ?", "options": ["A) Pt100", "B) Thermocouple type K", "C) Cellule de pression", "D) Rien"], "rep": "B) Thermocouple type K", "expl": "600 degrés est supérieur à 200 degrés, le Pt100 ne supporte pas. Il faut un thermocouple K."},
{"q": "Q3 - Un thermocouple qui baisse quand cela chauffe, c'est quoi ?", "options": ["A) Normal", "B) Une polarité inversée", "C) Une membrane bouchée", "D) Un fusible grillé"], "rep": "B) Une polarité inversée", "expl": "Plus et moins inversés égale signal inversé."},
{"q": "Q4 - Un Pt100 qui affiche moins 50 degrés tout le temps, c'est quoi ?", "options": ["A) Normal", "B) Un fil coupé", "C) Un court-circuit", "D) Une vanne fermée"], "rep": "B) Un fil coupé", "expl": "Fil coupé égale résistance infinie égale température très basse affichée."}
]},
"CH6": {"titre": "Chapitre 6 : Calibrer avec le Druck - La méthode professionnelle en 5 étapes",
"prerequis": "Chapitres 2 à 5. Tu dois connaître : le 4-20 mA, le TAG, le range et les capteurs. Tu dois aussi savoir utiliser un multimètre en mA, en série.",
"objectifs": "À la fin, tu sauras : 1) Calibrer un transmetteur en 5 étapes sans rien oublier. 2) Faire un 5 points, 0, 25, 50, 75, 100 pour cent. 3) Calculer l'erreur en pour cent. 4) Décider BON, À SURVEILLER, À RE-ÉTALONNER.",
"cours": """**1. Le matériel.**
- Calibrateur Druck, ou équivalent : il envoie une pression précise et lit le mA.
- Multimètre en série pour lire le mA si tu n'as pas de Druck.
- Clés, chiffons, fiche de calibration, stylo.
- Cette application : elle calcule le mA théorique et l'erreur pour toi.

**2. Les 5 étapes. Ne saute AUCUNE étape, dans cet ordre.**
ÉTAPE 1. ISOLE : ferme les vannes d'isolement, mets le process en MANUEL. Sinon, tu perturbes l'usine. Tu envoies 10 bar dans le process, la vanne s'ouvre, le bac déborde.
ÉTAPE 2. BRANCHE : branche le Druck sur la prise de pression, et le mA en série. Vérifie que tu es bien en mA, et non en volts.
ÉTAPE 3. 0 pour cent : applique le LRV. Exemple : 0 bar. Tu dois lire 4,00 mA. Note ce que tu lis vraiment.
ÉTAPE 4. 50 pour cent : applique le milieu. Exemple : 5 bar. Tu dois lire 12,00 mA.
ÉTAPE 5. 100 pour cent : applique l'URV. Exemple : 10 bar. Tu dois lire 20,00 mA.
Puis REDESCENDS : 75 pour cent, 25 pour cent, 0 pour cent, pour vérifier que cela revient pareil. C'est l'hystérésis.

**3. Le 5 points. La méthode complète.**
Au lieu de 3 points, tu fais 5 points : 0 pour cent, 25 pour cent, 50 pour cent, 75 pour cent, 100 pour cent.
- 0 pour cent égale 4 mA, 25 pour cent égale 8 mA, 50 pour cent égale 12 mA, 75 pour cent égale 16 mA, 100 pour cent égale 20 mA.
C'est plus précis, c'est ce que demande la qualité. Dans cette application, tu rentres seulement les 5 mA lus, elle calcule tout.

**4. Calcul de l'erreur.**
Erreur en mA égale mA lu moins mA théorique.
Erreur en pour cent égale erreur en mA divisé par 16 fois 100.
Exemple : théorique 12,00 mA, lu 12,30 mA. Erreur égale 0,30 mA. Erreur en pour cent égale 0,30 divisé par 16 fois 100. Cela fait 1,87 pour cent.

**5. Décision. Le tableau.**
Erreur inférieure ou égale à 0,5 pour cent égale BON. Tu signes, tu remets en service.
Erreur de 0,5 pour cent à 1 pour cent égale À SURVEILLER. Tu notes, tu préviens le chef, tu revérifies dans 1 mois.
Erreur supérieure à 1 pour cent égale À RE-ÉTALONNER. Tu fais zéro puis span, chapitre 8.
Erreur supérieure à 5 pour cent égale transmetteur probablement hors service, ne perds pas de temps.

**6. Après la calibration. N'oublie JAMAIS.**
1. Rouvrir les vannes d'isolement.
2. Remettre en AUTO.
3. Remplir la fiche et joindre la photo de la plaque.
L'oubli numéro 1 à Douala : on laisse en MANUEL, l'usine appelle 10 minutes après.""",
"qcm": [
{"q": "Q1 - Avant de calibrer, quelle est la première chose à faire ?", "options": ["A) Brancher le Druck", "B) Isoler et mettre en MANUEL", "C) Faire le zéro", "D) Appliquer 10 bar"], "rep": "B) Isoler et mettre en MANUEL", "expl": "Sinon, tu perturbes le process et tu peux créer un accident."},
{"q": "Q2 - Théorique 12,00 mA, lu 12,30 mA. Quelle est l'erreur en pour cent ?", "options": ["A) 0,30 pour cent", "B) 1,87 pour cent", "C) 12,30 pour cent", "D) 0 pour cent"], "rep": "B) 1,87 pour cent", "expl": "12,30 moins 12,00 divisé par 16 fois 100 égale 1,87 pour cent. Donc À RE-ÉTALONNER."},
{"q": "Q3 - Erreur de 0,3 pour cent, que décides-tu ?", "options": ["A) À RE-ÉTALONNER", "B) BON, tu signes", "C) À SURVEILLER", "D) Tu changes le transmetteur"], "rep": "B) BON, tu signes", "expl": "0,3 pour cent est inférieur à 0,5 pour cent, donc BON."},
{"q": "Q4 - Après la calibration, que dois-tu faire ?", "options": ["A) Partir vite", "B) Rouvrir les vannes, remettre en AUTO et remplir la fiche", "C) Couper le 24 volts", "D) Laisser en MANUEL"], "rep": "B) Rouvrir les vannes, remettre en AUTO et remplir la fiche", "expl": "Oubli classique : on laisse en manuel, l'usine appelle."}
]},
"CH7": {"titre": "Chapitre 7 : Lire une plaque - 2 fils - Câblage",
"prerequis": "Chapitres 3 et 6. Tu dois connaître : le TAG et la calibration 5 points. Tu dois aussi savoir : plus veut dire positif, moins veut dire négatif, série veut dire en ligne, parallèle veut dire à côté.",
"objectifs": "À la fin, tu sauras : 1) Lire une plaque complète en 30 secondes. 2) Expliquer le 2 fils, le 3 fils et le 4 fils. 3) Mesurer le mA en série sans faire de court-circuit. 4) Éviter les pièges d'alimentation.",
"cours": """**PARTIE A. Lire une plaque.**
**1. Ce que tu DOIS lire sur chaque plaque.**
- TAG : exemple PT-1001.
- RANGE : exemple 0-10 bar, LRV-URV.
- OUTPUT : 4-20 mA, ou 0-10 volts, attention.
- SUPPLY : 24 VDC, alimentation.
- SERIAL : numéro de série pour la traçabilité.
- MODEL : exemple Rosemount, Yokogawa, Endress.

**2. La photo. Obligatoire.**
Prends toujours une photo AVANT de démonter. Pourquoi ? Si la plaque est effacée après, tu as la preuve. Et dans le rapport, c'est professionnel. Dans cette application, tu fais la photo et elle part dans le rapport.

**3. Les pièges de plaque.**
- Plaque 0-16 bar montée sur un process 0-10 bar : mesure fausse.
- Alimentation 24 volts, mais tu donnes 12 volts : le transmetteur sature vers 15 mA, il ne monte jamais à 20 mA.
- OUTPUT 0-10 volts confondu avec 4-20 mA : tu branches un milliampèremètre, tu lis n'importe quoi. Il faut un voltmètre.

**PARTIE B. Le câblage.**
**4. 2 fils. 90 pour cent des cas.**
La même paire de fils sert pour l'alimentation 24 volts et pour le signal 4-20 mA. C'est une BOUCLE.
Schéma : plus 24 volts, vers transmetteur, vers automate, vers 0 volt. Le courant fait le tour.
Avantage : simple, 2 fils seulement.

**5. 3 fils.**
1 fil égale alim plus, 1 fil égale alim moins, 1 fil égale signal. Utilisé pour le Pt100 3 fils, pour compenser la résistance du câble.

**6. 4 fils.**
2 fils égale alim 220 volts ou 24 volts séparée, 2 fils égale signal 4-20 mA. Pour les gros transmetteurs qui consomment beaucoup.

**7. Comment mesurer le mA ?**
Tu mets ton multimètre EN SÉRIE, en mode mA. Tu ouvres la boucle, tu mets le multimètre dans le circuit.
Ne JAMAIS mettre le multimètre en parallèle en mode mA : tu fais un court-circuit, tu grilles le fusible du multimètre.
- Si tu lis 0 mA : boucle ouverte, fil coupé.
- Si tu lis 24 mA : court-circuit ou transmetteur en défaut.

**8. Exercice.**
Tu alimentes un transmetteur 24 volts avec une alimentation 12 volts. Il lit 4 mA à 0 bar, bon, mais 15 mA à 10 bar, au lieu de 20 mA. Pourquoi ? Parce que 12 volts ne suffisent pas pour pousser jusqu'à 20 mA. Il faut 24 volts. Change l'alimentation, et non le transmetteur.""",
"qcm": [
{"q": "Q1 - Sur la plaque, SUPPLY 24 VDC veut dire quoi ?", "options": ["A) La sortie est de 24 volts", "B) L'alimentation doit être de 24 volts", "C) Le range est de 24 bar", "D) Le TAG est 24"], "rep": "B) L'alimentation doit être de 24 volts", "expl": "SUPPLY veut dire alimentation. 12 volts ne suffisent pas."},
{"q": "Q2 - En 2 fils, les 2 fils servent à quoi ?", "options": ["A) À l'alimentation seulement", "B) Au signal seulement", "C) À l'alimentation et au signal en même temps", "D) À rien"], "rep": "C) À l'alimentation et au signal en même temps", "expl": "C'est la boucle 4-20 mA."},
{"q": "Q3 - Pour mesurer le mA, tu mets le multimètre comment ?", "options": ["A) En parallèle en volts", "B) En série en mA", "C) En parallèle en mA", "D) N'importe où"], "rep": "B) En série en mA", "expl": "En parallèle en mA égale court-circuit. Toujours en série."},
{"q": "Q4 - Transmetteur 24 volts alimenté en 12 volts, il sature à 15 mA. Que fais-tu ?", "options": ["A) Tu changes le transmetteur", "B) Tu mets une alimentation 24 volts", "C) Tu fais le zéro", "D) Tu changes le range"], "rep": "B) Tu mets une alimentation 24 volts", "expl": "12 volts ne peuvent pas pousser jusqu'à 20 mA. C'est l'alimentation, et non le transmetteur."}
]},
"CH8": {"titre": "Chapitre 8 : Zéro - Span - Linéarité - Diagnostiquer",
"prerequis": "Chapitres 2, 4 et 6. Tu dois connaître : le 4-20 mA, le SPAN et la calibration 5 points. Si tu ne sais pas calculer une erreur en pour cent, retourne au chapitre 6.",
"objectifs": "À la fin, tu sauras : 1) Différencier zéro, span et linéarité en 10 secondes. 2) Régler dans le bon ordre, zéro puis span. 3) Savoir quand changer le transmetteur. 4) Ne plus tourner en rond.",
"cours": """**1. Les trois types d'erreurs. Avec des exemples.**
- ERREUR DE ZÉRO : tout est décalé de la même valeur. Exemple : à 0 bar, tu lis 4,50 mA au lieu de 4,00. À 10 bar, tu lis 20,50 mA au lieu de 20,00. Décalage égale plus 0,50 mA partout, en bas et en haut. C'est comme si toute la courbe était montée de 0,50.
- ERREUR DE SPAN : le bas est bon, le haut est faux. Exemple : à 0 bar, 4,00 mA, bon. À 10 bar, 19,00 mA au lieu de 20,00. L'étendue est trop petite. C'est comme si la courbe était écrasée.
- ERREUR DE LINÉARITÉ : le milieu est tordu. Exemple : 0 pour cent bon, 4,00. 100 pour cent bon, 20,00. Mais 50 pour cent égale 11,00 mA au lieu de 12,00 mA. Le transmetteur est fatigué, le capteur est vieux. Souvent, il faut le changer.

**2. Comment reconnaître en 10 secondes ?**
Fais trois points : 0 pour cent, 50 pour cent, 100 pour cent.
- Si 0 pour cent faux et 100 pour cent faux de la même valeur, c'est ZÉRO.
- Si 0 pour cent bon et 100 pour cent faux, c'est SPAN.
- Si 0 pour cent bon, 100 pour cent bon, mais 50 pour cent faux, c'est LINÉARITÉ.

**3. Ordre de réglage. NE JAMAIS INVERSER.**
1. D'abord le ZÉRO, à 0 pour cent.
2. Puis le SPAN, à 100 pour cent.
3. Revérifie le ZÉRO, car le SPAN a pu le déplacer un peu. Refais deux à trois fois.
Si tu fais le SPAN avant le ZÉRO, tu tournes en rond pendant une heure. Tous les débutants commettent cette erreur.

**4. Exemple complet.**
Tu lis 4,50 mA à 0 bar et 20,50 mA à 10 bar. C'est quoi ? ZÉRO, plus 0,50 partout. Tu baisses le zéro de 0,50 mA. Après, tu dois avoir 4,00 et 20,00. Tu vérifies 50 pour cent : tu dois avoir 12,00. Si oui, c'est fini.

**5. Quand changer le transmetteur ?**
Si, après zéro plus span, le milieu reste faux, linéarité, le capteur est mort. Ne perds pas deux heures à tourner les vis. Change-le. Un bon technicien sait quand s'arrêter.

**6. Erreur à ne pas commettre.**
Faire le zéro avec de la pression dans la ligne. Pour faire le zéro, il faut VRAIMENT 0 bar. Si la vanne fuit et qu'il reste 0,5 bar, ton zéro sera faux. Vérifie que la pression est bien à 0, purge, attends.""",
"qcm": [
{"q": "Q1 - 4,50 mA à 0 bar et 20,50 mA à 10 bar. C'est quoi ?", "options": ["A) Span", "B) Zéro", "C) Linéarité", "D) Câble"], "rep": "B) Zéro", "expl": "Décalage de plus 0,50 partout égale zéro."},
{"q": "Q2 - 4,00 mA à 0 bar, bon, et 19,00 mA à 10 bar, faux. C'est quoi ?", "options": ["A) Zéro", "B) Span", "C) Linéarité", "D) Alimentation"], "rep": "B) Span", "expl": "Bas bon, haut faux égale span."},
{"q": "Q3 - 0 pour cent bon, 100 pour cent bon, 50 pour cent faux. C'est quoi ?", "options": ["A) Zéro", "B) Span", "C) Linéarité", "D) Polarité"], "rep": "C) Linéarité", "expl": "Milieu tordu égale linéarité. Souvent, capteur hors service."},
{"q": "Q4 - Dans quel ordre règle-t-on ?", "options": ["A) Span puis zéro", "B) Zéro puis span, puis revérifie le zéro", "C) Milieu d'abord", "D) Au hasard"], "rep": "B) Zéro puis span, puis revérifie le zéro", "expl": "Toujours zéro d'abord, puis span."}
]},
"CH9": {"titre": "Chapitre 9 : Débit par DP - La racine carrée",
"prerequis": "Chapitres 2, 4 et 6. Tu dois connaître : le 4-20 mA, le SPAN et la calibration. Tu dois aussi savoir : racine de 4 égale 2, racine de 0,25 égale 0,5. C'est tout.",
"objectifs": "À la fin, tu sauras : 1) Expliquer le diaphragme et la DP. 2) Utiliser Débit égale K fois racine de DP. 3) Calculer K. 4) Ne plus dire DP 50 pour cent égale débit 50 pour cent. C'est faux.",
"cours": """**1. Le principe. Le diaphragme.**
On met un diaphragme, une plaque avec un trou, dans la tuyauterie. Quand le fluide passe, cela crée une différence de pression, DP, entre l'avant et l'après du diaphragme.
Plus le débit est grand, plus la DP est grande. Mais pas en ligne droite : c'est une RACINE CARRÉE. C'est la physique, on ne peut pas changer cela.

**2. La formule.**
Débit égale K fois racine de DP.
K égale Débit Max divisé par racine de DP Max.
Exemple complet : débit max égale 100 mètres cubes par heure pour DP max égale 500 mbar.
K égale 100 divisé par racine de 500. Cela fait 100 divisé par 22,36. Cela fait 4,47.
Si DP égale 125 mbar, débit égale 4,47 fois racine de 125. Cela fait 4,47 fois 11,18. Cela fait 50 mètres cubes par heure.
Vérifie : 125 mbar égale 25 pour cent de la DP max, mais débit égale 50 pour cent du max. C'est la racine.

**3. La règle magique. À retenir.**
DP fois 4 égale débit fois 2. Parce que racine de 4 égale 2.
DP divisé par 4 égale débit divisé par 2.
Exemple : DP passe de 100 à 400 mbar, fois 4. Débit passe de 20 à 40 mètres cubes par heure, fois 2. Pas fois 4.
DP à 50 pour cent égale débit à 70,7 pour cent, car racine de 0,5 égale 0,707.

**4. Tableau à retenir.**
DP 0 pour cent, débit 0 pour cent.
DP 25 pour cent, débit 50 pour cent.
DP 50 pour cent, débit 70,7 pour cent.
DP 75 pour cent, débit 86,6 pour cent.
DP 100 pour cent, débit 100 pour cent.
Tu vois : la courbe est courbée, et non droite. C'est normal.

**5. Sur le terrain.**
Tu calibres un FT. Tu appliques DP égale 125 mbar sur un FT 0-500 mbar, 0-100 mètres cubes par heure.
- DP égale 25 pour cent, donc mA égale 8,00 mA, car la DP est linéaire en mA.
- Débit égale 50 mètres cubes par heure.
Ne confonds pas : le mA suit la DP, linéaire, et non le débit, racine. Le transmetteur envoie un mA qui correspond à la DP, et l'automate fait la racine pour afficher le débit.

**6. Erreur classique.**
Un débutant voit DP à 50 pour cent et dit débit à 50 pour cent. FAUX. DP à 50 pour cent égale débit à 70,7 pour cent. Si tu dis 50 pour cent, tu as environ 20 pour cent d'erreur. Sur le terrain, utilise cette application : tu rentres la DP, elle te donne le débit.""",
"qcm": [
{"q": "Q1 - DP fois 4, le débit fait quoi ?", "options": ["A) Fois 4", "B) Fois 2", "C) Fois 8", "D) Ne change pas"], "rep": "B) Fois 2", "expl": "Racine de 4 égale 2. Donc débit fois 2."},
{"q": "Q2 - Débit max 100 mètres cubes par heure pour DP max 500 mbar. DP égale 125 mbar, débit égale quoi ?", "options": ["A) 25 mètres cubes par heure", "B) 50 mètres cubes par heure", "C) 75 mètres cubes par heure", "D) 100 mètres cubes par heure"], "rep": "B) 50 mètres cubes par heure", "expl": "125 égale 25 pour cent de DP, racine de 0,25 égale 0,5, donc 50 pour cent de débit égale 50."},
{"q": "Q3 - DP à 50 pour cent, débit à combien ?", "options": ["A) 50 pour cent", "B) 70,7 pour cent", "C) 25 pour cent", "D) 100 pour cent"], "rep": "B) 70,7 pour cent", "expl": "Racine de 0,5 égale 0,707, donc 70,7 pour cent. Piège classique."},
{"q": "Q4 - Le mA du transmetteur FT suit quoi ?", "options": ["A) Le débit, racine", "B) La DP, linéaire", "C) Ni l'un ni l'autre", "D) La température"], "rep": "B) La DP, linéaire", "expl": "Le transmetteur envoie un mA pour la DP. C'est l'automate qui fait la racine pour le débit."}
]},
"CH10": {"titre": "Chapitre 10 : Vannes - PID - La boucle complète",
"prerequis": "Chapitres 1 à 4. Tu dois connaître : la boucle Mesurer, Réfléchir, Agir, et le 4-20 mA. Si tu ne sais pas cela, retourne au chapitre 1.",
"objectifs": "À la fin, tu sauras : 1) Expliquer la boucle complète. 2) Expliquer P, I et D avec des mots simples. 3) Différencier vanne TOR et vanne de réglage. 4) Dépanner niveau qui ne monte pas.",
"cours": """**1. La boucle complète. Le film.**
Transmetteur MESURE, régulateur PID RÉFLÉCHIT, vanne AGIT.
Exemple : cuve de niveau. Le LT mesure 2,5 mètres. La consigne est de 3,0 mètres. Le régulateur voit qu'il manque 0,5 mètre. Il demande à la vanne de s'ouvrir à 60 pour cent. La vanne s'ouvre, le niveau monte à 3,0 mètres. Le régulateur referme un peu. C'est un film en continu.

**2. PID. Expliqué simplement.**
- P veut dire Proportionnel : plus l'erreur est grande, plus on agit fort. Exemple : erreur 1 mètre, vanne ouvre 50 pour cent. Erreur 0,1 mètre, vanne ouvre 5 pour cent. C'est la force.
- I veut dire Intégral : si l'erreur dure longtemps, on corrige petit à petit pour annuler l'erreur restante. Exemple : niveau bloqué à 2,9 mètres au lieu de 3,0 mètres depuis 10 minutes, l'intégral ouvre un peu plus pour arriver à 3,0 mètres. C'est la patience.
- D veut dire Dérivé : on anticipe. Si le niveau monte trop vite, on freine avant de dépasser. Exemple : niveau qui monte très vite, on referme un peu avant d'arriver à 3,0 mètres pour ne pas dépasser. C'est l'anticipation.
En simple : P égale force, I égale patience, D égale anticipation.

**3. Les vannes.**
- Vanne TOR : Tout Ouvert, Tout Fermé. Comme un interrupteur. Exemple : vanne d'arrêt, vanne de sécurité.
- Vanne de réglage : elle s'ouvre de 0 à 100 pour cent progressivement. C'est elle qu'on utilise avec le PID. Elle a un positionneur qui reçoit le 4-20 mA du régulateur.
- Vanne pneumatique : elle a besoin d'air 4-6 bar pour bouger. Sans air, elle ne bouge pas, même si le régulateur demande 100 pour cent.

**4. Dépannage. Le niveau ne monte pas.**
Le transmetteur est BON, tu l'as calibré. Le niveau ne monte pas. Tu vérifies dans cet ordre :
1. La vanne est-elle en AUTO ? Si elle est en MANUEL à 0 pour cent, elle ne bougera jamais.
2. Y a-t-il de l'air 4-6 bar pour la vanne ? Sans air, vanne bloquée.
3. La vanne est-elle bloquée manuellement ? Volant fermé ?
4. Le régulateur est-il en AUTO avec la bonne consigne ?
Dans 80 pour cent des cas, c'est une vanne en MANUEL ou un manque d'air. Ce n'est pas le transmetteur.

**5. Exercice.**
Cuve à 2,5 mètres, consigne 3,0 mètres, vanne à 0 pour cent en MANUEL. Que fais-tu ? Tu passes la vanne en AUTO, elle va s'ouvrir. Tu ne changes pas le transmetteur.""",
"qcm": [
{"q": "Q1 - Dans une boucle, qui RÉFLÉCHIT ?", "options": ["A) Le transmetteur", "B) Le régulateur PID", "C) La vanne", "D) Le capteur"], "rep": "B) Le régulateur PID", "expl": "Le transmetteur mesure, le régulateur réfléchit, la vanne agit."},
{"q": "Q2 - Que fait le P dans PID ?", "options": ["A) Il anticipe", "B) Il agit proportionnellement à l'erreur", "C) Il corrige lentement", "D) Il ne fait rien"], "rep": "B) Il agit proportionnellement à l'erreur", "expl": "P veut dire Proportionnel. Grande erreur égale grande action."},
{"q": "Q3 - Une vanne de réglage s'ouvre comment ?", "options": ["A) Tout ou rien", "B) De 0 à 100 pour cent progressivement", "C) Jamais", "D) Seulement à 50 pour cent"], "rep": "B) De 0 à 100 pour cent progressivement", "expl": "Vanne TOR égale tout ou rien. Vanne de réglage égale 0 à 100 pour cent."},
{"q": "Q4 - Niveau qui ne monte pas, transmetteur BON. Que vérifies-tu d'abord ?", "options": ["A) Tu changes le transmetteur", "B) Vanne en AUTO, air et blocage", "C) Tu changes le Druck", "D) Tu fais le zéro"], "rep": "B) Vanne en AUTO, air et blocage", "expl": "Si le transmetteur est bon, le problème est après : vanne, air, manuel."}
]},
"CH11": {"titre": "Chapitre 11 : HART - Fieldbus - Le transmetteur qui parle",
"prerequis": "Chapitres 2 et 7. Tu dois connaître : le 4-20 mA et le câblage 2 fils. Si tu ne sais pas cela, retourne au chapitre 2.",
"objectifs": "À la fin, tu sauras : 1) Expliquer HART en une phrase. 2) Citer trois choses que HART permet. 3) Expliquer Fieldbus. 4) Choisir entre 4-20 mA, HART et Fieldbus.",
"cours": """**1. 4-20 mA classique. Il ne dit qu'un chiffre.**
Il ne dit que : 12 mA égale 5 bar. C'est tout. Il ne dit pas son TAG, son range, s'il est malade, ni sa température électronique. C'est comme un homme qui ne dit qu'un nombre, sans parler.

**2. HART. Le transmetteur qui parle.**
HART égale 4-20 mA plus des informations en plus, par-dessus. C'est comme si le transmetteur envoyait un SMS en plus du chiffre.
Avec un communicateur HART, tu peux :
- Lire le TAG, le range et le diagnostic.
- Changer le range SANS démonter le transmetteur. Tu restes au sol, tu changes 0-10 bar en 0-16 bar en 2 minutes.
- Voir : Capteur en défaut, Température électronique trop haute, Dérive.
Attention : HART ne remplace PAS le 4-20 mA, il s'ajoute dessus. Le 4-20 mA reste pour l'automate.

**3. Fieldbus. Tout le monde parle sur le même câble.**
Foundation Fieldbus, Profibus : plus de 4-20 mA. Tout le monde parle sur le même câble, comme un groupe WhatsApp.
Avantage : beaucoup d'informations, câblage réduit, 1 câble pour 10 appareils.
Inconvénient : plus complexe, il faut être formé, et si le câble coupe, tout le segment tombe, 10 appareils en panne d'un coup.
C'est pour les nouvelles usines.

**4. Sur le terrain à Douala.**
Dans 90 pour cent des cas, c'est encore 4-20 mA plus HART. Fieldbus, c'est pour les nouvelles usines, cimenterie neuve, brasserie neuve. Apprends d'abord HART, c'est ce qui te fera gagner du temps et de l'argent.
Exemple : tu dois changer le range d'un PT en haut d'un bac à 10 mètres de haut. Sans HART, tu montes, tu démontes, tu branches, tu descends. Avec HART, tu branches ton communicateur en bas, dans la salle, tu changes le range en 2 minutes. Tu gagnes une heure.

**5. Vocabulaire.**
- Communicateur HART : petite boîte qui parle au transmetteur.
- DD : Device Description. C'est le dictionnaire pour que le communicateur comprenne le transmetteur.
- Segment Fieldbus : le câble qui relie plusieurs appareils.""",
"qcm": [
{"q": "Q1 - Avec HART, tu peux faire quoi ?", "options": ["A) Changer le range sans démonter", "B) Supprimer le 4-20 mA", "C) Faire le café", "D) Rien de plus"], "rep": "A) Changer le range sans démonter", "expl": "HART égale 4-20 mA plus communication. Tu changes le range, le TAG et les diagnostics."},
{"q": "Q2 - Fieldbus, c'est quoi ?", "options": ["A) Un seul câble pour plusieurs appareils qui parlent", "B) Un 4-20 mA classique", "C) Un thermocouple", "D) Une vanne"], "rep": "A) Un seul câble pour plusieurs appareils qui parlent", "expl": "Comme un groupe WhatsApp, tout le monde sur le même câble."},
{"q": "Q3 - Le 4-20 mA classique ne dit que quoi ?", "options": ["A) Le TAG", "B) Un chiffre, le mA", "C) Le diagnostic", "D) Le range"], "rep": "B) Un chiffre, le mA", "expl": "4-20 mA égale juste un chiffre. HART ajoute les informations."},
{"q": "Q4 - HART remplace-t-il le 4-20 mA ?", "options": ["A) Oui, il le remplace", "B) Non, il s'ajoute dessus", "C) Oui, il le supprime", "D) Non, il ne sert à rien"], "rep": "B) Non, il s'ajoute dessus", "expl": "HART égale 4-20 mA plus communication. Le 4-20 mA reste."}
]},
"CH12": {"titre": "Chapitre 12 : Les 10 pannes de Douala - Dépannage rapide et examen final",
"prerequis": "Tous les chapitres 1 à 11. Tu dois connaître : le 4-20 mA, le TAG, le range, les capteurs, la calibration, le zéro, span, le débit DP, les vannes PID et HART. Si tu as sauté un chapitre, retourne le faire.",
"objectifs": "À la fin, tu sauras : 1) Dépanner en 10 minutes au lieu de 2 heures. 2) Appliquer la méthode ALIM, CÂBLE, VANNES, PURGE. 3) Citer les 10 pannes et leurs symptômes. 4) Réussir l'examen final pour le diplôme.",
"cours": """**1. La méthode. À appliquer TOUJOURS, dans cet ordre.**
Avant de dire transmetteur mort, vérifie TOUJOURS :
1. ALIM : y a-t-il du 24 volts ? Le fusible est-il bon ?
2. CÂBLE : fil coupé ? Humidité ? Polarité ?
3. VANNES : vannes d'isolement ouvertes ? Vanne en AUTO ?
4. PURGE : ligne bouchée ? Air dans la ligne ? Membrane bouchée ?
Si tu suis cet ordre, tu trouves 80 pour cent des pannes en 10 minutes.

**2. Les 10 pannes de Douala. Avec symptômes et solutions.**
1. FIL COUPÉ. Symptôme : 0 mA. Solution : vérifie le câble, la boîte de jonction et l'humidité.
2. 24 VOLTS MANQUANT. Symptôme : 0 mA. Solution : vérifie le fusible, l'alimentation et le disjoncteur.
3. VANNE FERMÉE. Symptôme : le transmetteur lit 0 alors que le process tourne. Solution : ouvre les vannes d'isolement.
4. IMPULSION BOUCHÉE. Symptôme : mesure bloquée, elle ne bouge pas. Solution : purge la ligne.
5. HUMIDITÉ. Symptôme : mA qui saute, qui danse. Douala égale pluie plus humidité. Solution : sèche la boîte, mets du silicone, serre les presse-étoupes.
6. MAUVAIS RANGE. Symptôme : mesure fausse, mais mA bon. Solution : vérifie le range plaque plus automate.
7. POLARITÉ INVERSÉE. Symptôme : le transmetteur ne démarre pas ou le mA est inversé. Solution : inverse plus et moins.
8. AIR DANS LA LIGNE. Symptôme : pour les liquides, mesure qui danse. Solution : purge.
9. ZÉRO QUI BOUGE. Symptôme : transmetteur qui dérive avec la chaleur. Solution : refais le zéro, si cela recommence, change-le.
10. OUBLI DE REMISE EN SERVICE. Symptôme : tout est bon, mais l'usine dit cela ne marche pas. Solution : tu as oublié de rouvrir les vannes et de remettre en AUTO. Rouvre, remets en AUTO.

**3. Cas pratique. On t'appelle.**
Le niveau ne monte pas sur le bac 1. Tu arrives. Tu fais :
- ALIM : 24 volts OK, mA égale 12 mA, 50 pour cent. Transmetteur bon.
- CÂBLE : OK.
- VANNES : vanne d'entrée en MANUEL à 0 pour cent. Voilà la panne. Tu passes en AUTO, le niveau monte. Tu n'as pas changé le transmetteur, tu as gagné une heure.

**4. Règle d'or.**
Un bon dépanneur ne change JAMAIS un transmetteur avant d'avoir vérifié l'alimentation, le câble, les vannes et la purge. 80 pour cent des transmetteurs morts ne sont pas morts, c'est juste une vanne fermée ou un fusible.
Changer un transmetteur pour rien, c'est perdre 200 000 FCFA et 2 heures.

**5. Examen final. Pour le diplôme.**
Tu dois avoir au moins 38 sur 48 aux QCM, tous les chapitres, et savoir faire un 5 points sur l'application. PV Min 0, PV Max 10 bar, PV 5 bar égale 12,00 mA. Si tu as cela, tu es diplômé, mention TRÈS BIEN. Tu peux travailler.""",
"qcm": [
{"q": "Q1 - Tu lis 0 mA. Que vérifies-tu en premier ?", "options": ["A) Tu changes le transmetteur", "B) Alim 24 volts, fusible et câble", "C) Tu fais le span", "D) Tu changes la vanne"], "rep": "B) Alim 24 volts, fusible et câble", "expl": "0 mA égale panne alim, câble dans 80 pour cent des cas. Ne jamais changer d'abord."},
{"q": "Q2 - La mesure danse, saute tout le temps à Douala. C'est souvent quoi ?", "options": ["A) Le range", "B) L'humidité, l'eau dans la boîte", "C) Le thermocouple", "D) Le PID"], "rep": "B) L'humidité, l'eau dans la boîte", "expl": "Douala égale humidité. Eau égale faux contacts égale mA qui saute."},
{"q": "Q3 - Après la calibration, tu dois TOUJOURS faire quoi ?", "options": ["A) Partir vite", "B) Rouvrir les vannes et remettre en AUTO", "C) Couper le 24 volts", "D) Fermer les vannes"], "rep": "B) Rouvrir les vannes et remettre en AUTO", "expl": "Oubli classique : on laisse en manuel, l'usine appelle."},
{"q": "Q4 - Quel est l'ordre de dépannage ?", "options": ["A) Changer le transmetteur d'abord", "B) ALIM, CÂBLE, VANNES, PURGE", "C) PURGE, ALIM, CÂBLE, VANNES", "D) Au hasard"], "rep": "B) ALIM, CÂBLE, VANNES, PURGE", "expl": "C'est la méthode. Toujours dans cet ordre."}
]},
}

st.title(f"🎓 {L['titre']}")
st.caption("ANDRE-MAVIL ACADEMY | Mesure juste. Calibre comme un pro. | Douala - Cameroun | Fondateur : André Mavil Njikeu")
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
st.markdown(f"""<div style="background: linear-gradient(90deg, {couleur1}, {couleur2}); padding: 14px 18px; border-radius: 12px; color: white; text-align: center; font-size: 17px; font-weight: bold; margin-bottom: 5px;">📅 {date_texte} &nbsp; | &nbsp; 🕐 {heure_texte} &nbsp; | &nbsp; 📍 Douala</div><div style="text-align:center; font-size:13px; color:{couleur1}; font-weight:bold; margin-bottom:10px;">{emoji} {type_tx} | ANDRE-MAVIL ACADEMY</div>""", unsafe_allow_html=True)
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
tab1, tab2, tab3, tab4 = st.tabs(["📊 Calibration", "🔄 Convertisseur", "📈 Courbe & Historique", "🎓 ANDRE-MAVIL ACADEMY"])
def generer_excel():
    df_h = pd.DataFrame(st.session_state.historique); buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df_h.to_excel(writer, index=False, sheet_name="Calibration")
        infos = pd.DataFrame({"Info": ["Ecole", "Technicien", "TAG", "Type", "PV Min", "PV Max", "Date"], "Valeur": ["ANDRE-MAVIL ACADEMY", technicien, tag, type_clean, pv_min, pv_max, datetime.now().strftime("%d/%m/%Y %H:%M")]})
        infos.to_excel(writer, index=False, sheet_name="Infos")
    buffer.seek(0); return buffer.getvalue()
def generer_diplome(nom, score):
    from fpdf import FPDF
    pdf = FPDF(orientation="L", unit="mm", format="A4"); pdf.add_page()
    pdf.set_fill_color(108, 92, 231); pdf.rect(0, 0, 297, 210, "F")
    pdf.set_fill_color(255, 255, 255); pdf.rect(8, 8, 281, 194, "F")
    pdf.set_text_color(108, 92, 231); pdf.set_font("Arial", "B", 32); pdf.cell(0, 22, clean_txt("ANDRE-MAVIL ACADEMY"), ln=1, align="C")
    pdf.set_font("Arial", "B", 28); pdf.cell(0, 18, clean_txt("DIPLOME"), ln=1, align="C")
    pdf.set_font("Arial", "", 14); pdf.cell(0, 10, clean_txt("Ecole de l'Instrumentation et de la Calibration - Douala"), ln=1, align="C")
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
    pdf.cell(0, 8, clean_txt(f"Fondateur : Andre Mavil Njikeu - ANDRE-MAVIL ACADEMY"), ln=1, align="C")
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
            pdf = FPDF(); pdf.add_page(); pdf.set_font("Arial", "B", 16); pdf.cell(0, 10, clean_txt("ANDRE-MAVIL ACADEMY - RAPPORT DE CALIBRATION"), ln=1, align="C"); pdf.set_font("Arial", "", 11); pdf.cell(0, 8, clean_txt(f"Technicien : {technicien}"), ln=1); pdf.cell(0, 8, clean_txt(f"TAG : {tag} | Type : {type_clean}"), ln=1); pdf.cell(0, 8, clean_txt(f"Date : {datetime.now().strftime('%d/%m/%Y %H:%M')}"), ln=1); pdf.cell(0, 8, clean_txt(f"PV Min {pv_min} {unite_pv} | PV Max {pv_max} {unite_pv}"), ln=1)
            if st.session_state.photo_plaque is not None: pdf.cell(0, 8, clean_txt("Photo de la plaque : voir fichier image joint"), ln=1)
            pdf.ln(5); pdf.set_font("Arial", "B", 9); pdf.cell(22, 8, "Point", border=1); pdf.cell(22, 8, "PV", border=1); pdf.cell(22, 8, "PV Theo", border=1); pdf.cell(25, 8, "mA Theo", border=1); pdf.cell(25, 8, "mA Lu", border=1); pdf.cell(25, 8, "Erreur %", border=1); pdf.cell(49, 8, "Statut", border=1, ln=1); pdf.set_font("Arial", "", 9)
            for r in st.session_state.historique:
                pdf.cell(22, 8, clean_txt(str(r.get("Point", ""))), border=1); pdf.cell(22, 8, clean_txt(str(r["PV"])), border=1); pdf.cell(22, 8, clean_txt(str(r["PV Theo"])), border=1); pdf.cell(25, 8, clean_txt(str(r["mA Theo"])), border=1); pdf.cell(25, 8, clean_txt(str(r["mA Lu"])), border=1); pdf.cell(25, 8, clean_txt(str(r["Erreur %"])), border=1); pdf.cell(49, 8, clean_txt(str(r["Statut"])), border=1, ln=1)
            pdf.ln(10); pdf.cell(0, 8, clean_txt(f"Conclusion : {len(st.session_state.historique)} points testes."), ln=1); pdf.cell(0, 8, clean_txt(f"Signe : {technicien} - ANDRE-MAVIL ACADEMY"), ln=1)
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
    st.markdown(f"""<div style="background: linear-gradient(90deg, #6C5CE7, #00B894); padding: 16px; border-radius: 12px; color: white; text-align: center;"><h2 style="margin:0;">🎓 ANDRE-MAVIL ACADEMY</h2><p style="margin:5px 0 0 0;">L'Ecole de l'Instrumentation et de la Calibration - Douala | Mesure juste. Calibre comme un pro.</p><p style="margin:5px 0 0 0;">Fondateur : André Mavil Njikeu | 12 Chapitres - Prérequis au Début - QCM à la Fin</p></div>""", unsafe_allow_html=True)
    total_qcm = sum(st.session_state.scores_qcm.values()) if st.session_state.scores_qcm else 0
    st.markdown("---")
    col_s1, col_s2, col_s3 = st.columns(3)
    col_s1.metric("Score QCM Total", f"{total_qcm} / 48"); col_s2.metric("Chapitres Validés", f"{len([v for v in st.session_state.scores_qcm.values() if v>=3])} / 12"); col_s3.metric("Progression", f"{int(total_qcm/48*100)} %")
    st.progress(total_qcm/48 if total_qcm>0 else 0.0)
    st.info("📌 Comment cela fonctionne : 1) Lis les PRÉREQUIS, 2) Lis les OBJECTIFS, 3) Lis le COURS en entier, 4) Fais les 4 QCM à la fin, 5) Valide ton score, 6) Passe au chapitre suivant.")
    if total_qcm >= 38:
        st.success(f"🏆 BRAVO {technicien} ! Tu as {total_qcm}/48. Diplôme ANDRE-MAVIL ACADEMY Mention TRÈS BIEN débloqué !")
        try:
            diplome_bytes = generer_diplome(technicien, total_qcm); st.download_button(f"🏆 {L['diplome']}", data=diplome_bytes, file_name=f"Diplome_ANDRE-MAVIL-ACADEMY_{technicien.replace(' ', '_')}.pdf", mime="application/pdf", use_container_width=True)
        except Exception as e: st.warning(f"Diplôme : {e}")
    elif total_qcm >= 28:
        st.warning(f"👏 Bien {technicien}, {total_qcm}/48. Encore un peu pour TRÈS BIEN (il faut 38/48).")
        try:
            diplome_bytes = generer_diplome(technicien, total_qcm); st.download_button(f"🏆 {L['diplome']} (Mention BIEN)", data=diplome_bytes, file_name=f"Diplome_ANDRE-MAVIL-ACADEMY_{technicien.replace(' ', '_')}.pdf", mime="application/pdf", use_container_width=True)
        except: pass
    else:
        st.info(f"📚 {technicien}, fais les QCM chapitre par chapitre pour débloquer ton Diplôme ANDRE-MAVIL ACADEMY. Il faut 28/48 pour BIEN, 38/48 pour TRÈS BIEN.")
    if st.button("🔄 Recommencer les QCM à zéro"): st.session_state.scores_qcm = {}; st.rerun()
    st.markdown("---")
    st.subheader("📚 Parcours - Chapitre par Chapitre - ANDRE-MAVIL ACADEMY")
    for key in list(CHAPITRES.keys()):
        coche = "✅" if st.session_state.scores_qcm.get(key, 0) >= 3 else ("📖" if key == "CH1" else "🔒")
        st.write(f"{coche} {CHAPITRES[key]['titre']} - Score : {st.session_state.scores_qcm.get(key, 0)} / 4")
    st.markdown("---")
    choix = st.selectbox("Choisis ton Chapitre :", list(CHAPITRES.keys()), format_func=lambda x: CHAPITRES[x]["titre"])
    data = CHAPITRES[choix]
    st.markdown(f"### {data['titre']}")
    st.markdown("#### 📌 1. PRÉREQUIS - Ce que tu dois déjà savoir AVANT de commencer")
    st.warning(f"📌 **PRÉREQUIS :** {data['prerequis']}")
    st.markdown("#### 🎯 2. OBJECTIFS - Ce que tu sauras faire APRÈS ce chapitre")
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
            if rep_user == q["rep"]: st.success(f"✅ BONNE RÉPONSE ! {q['expl']}"); score_mod += 1
            else: st.error(f"❌ Pas encore. La bonne réponse est : **{q['rep']}**. Explication : {q['expl']}")
    st.markdown("---")
    if st.button(f"✅ Valider mon score pour {data['titre']}", key=f"val_{choix}"):
        st.session_state.scores_qcm[choix] = score_mod
        if score_mod >= 3: st.success(f"🎉 CHAPITRE VALIDÉ ! Score : {score_mod} / 4. Tu peux passer au chapitre suivant. Score total : {sum(st.session_state.scores_qcm.values())} / 48")
        else: st.warning(f"Score : {score_mod} / 4. Il faut 3/4 pour valider. Relis le cours et refais le QCM, tu vas y arriver !")
        st.rerun()
    if choix in st.session_state.scores_qcm: st.info(f"Score déjà enregistré pour ce chapitre : {st.session_state.scores_qcm[choix]} / 4")
    st.markdown("---")
    st.write("**Exercice Terrain Final (Chapitre 12) :** Va dans Calibration, mets PV Min 0, PV Max 10 bar, PV 5 bar. Tu dois trouver 12,00 mA. Si tu trouves 12,00 et QCM 38/48, tu es vraiment diplômé ANDRE-MAVIL ACADEMY !")
st.markdown("---")
st.caption("ANDRE-MAVIL ACADEMY - André Mavil Njikeu | Mesure juste. Calibre comme un pro. | Douala - Cameroun | Photo + 5 Points + 12 Chapitres Prérequis + QCM + Diplôme")
