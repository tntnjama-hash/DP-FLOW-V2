import streamlit as st
import math
import pandas as pd
import numpy as np
from datetime import datetime
import io
import glob
import re
st.set_page_config(page_title="ANDRE-MAVIL ACADEMY", page_icon="🎓", layout="centered")
def clean_txt(t):
    t=str(t)
    for e in ["🌡️","🔵","💧","📏","📊","🔄","📈","🛠️","✅","❌","⚠️","ℹ️","🔍","📅","🕐","📍","➕","📄","📥","🗑️","🇫🇷","🇬🇧","📸","⚡","🎓","🏫","📚","🏆","❓","🎯","📌","📖","🏠"]:
        t=t.replace(e,"")
    t=t.replace("°","deg ").replace("³","3").replace("²","2").replace("√","sqrt ")
    return t.encode("latin-1",errors="ignore").decode("latin-1").strip()
def formater_cours(texte):
    t = str(texte)
    t = re.sub(r'\s(\d+)\.\s', r'\n\n**\1. ** ', t)
    t = t.replace("**1. ** 1.", "**1.**")
    return t
def formater_liste(texte):
    t = str(texte)
    t = re.sub(r'\s(\d+)\)\s', r'\n- **\1)** ', t)
    return t
if "historique" not in st.session_state: st.session_state.historique=[]
if "photo_plaque" not in st.session_state: st.session_state.photo_plaque=None
if "scores_qcm" not in st.session_state: st.session_state.scores_qcm={}
langue=st.selectbox("🌍 Langue / Language", ["🇫🇷 Français","🇬🇧 English"])
if "English" in langue:
    LANG="EN"; L={"titre":"ANDRE-MAVIL ACADEMY - Calibrator + School","choisis":"Choose your transmitter","tech":"Technician","tag":"TAG","install":"Installation","test":"Field Test","applique":"Applied Value","lu":"Current READ on Druck (mA)","theo":"THEORETICAL mA","lu2":"READ mA (Druck)","ajouter":"Add this test to History","rapport":"PDF + Excel Reports","pdf":"Download PDF Report","excel":"Download Excel File (.xlsx)","hist":"History","effacer":"Clear History","aucun":"No test yet.","ajoute_dabord":"Add 1 test first.","form_lin":"Linear Formula : mA = 4 + (PV - Min) / (Max - Min) x 16","form_dp":"Flow = K x sqrt(DP)","croit":"With","croit2":"mA read, transmitter thinks value is","au_lieu":"instead of","bon":"GOOD","surv":"TO WATCH","retal":"RE-CALIBRATE","conv_p":"Pressure Converter","conv_t":"Temperature Converter","courbe":"Curve","pvmin":"PV Min","pvmax":"PV Max","debitmax":"Max Flow","val_mbar":"Value in mbar","val_c":"Value in C","kfact":"Auto K-Factor","photo":"Photo of Transmitter Nameplate","photo_btn":"Take / Choose a photo of the plate","photo_ok":"Photo saved !","photo_del":"Delete photo","cinq":"5-Point Auto Calibration (0-25-50-75-100%)","cinq_info":"Enter only the 5 mA READ.","cinq_btn":"Add the 5 points to History","point":"Point","ecole":"ANDRE-MAVIL ACADEMY - Instrumentation - Chapter by Chapter","diplome":"Download my Diploma (PDF)","acc_titre":"Welcome to ANDRE-MAVIL ACADEMY","acc_sous":"The school that teaches you to measure right and calibrate like a pro.","acc_p1":"You are a technician in Douala, in a plant, in a factory. You want to understand transmitters, not just change them. This school is made for you.","acc_p2":"How does it work? 1) Choose your language at the top. 2) Go to Calibration to test a transmitter. 3) Go to ANDRE-MAVIL ACADEMY to learn chapter by chapter. 4) Answer the QCM. 5) Get your Diploma at 38/48.","acc_p3":"What will you learn? 4-20 mA, TAG, Range, Pt100, Calibration with Druck, Zero / Span, Flow by DP, PID, HART, and the 10 faults of Douala.","acc_fondateur":"Founder : Andre Mavil Njikeu | Douala - Cameroon"}
    jours=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]; mois=["January","February","March","April","May","June","July","August","September","October","November","December"]; type_temp,type_press,type_debit,type_niv="Temperature","Pressure","Flow by DP (Square Root)","Level"; unite_debit_list=["m3/h","L/s","kg/h","T/h"]
else:
    LANG="FR"; L={"titre":"ANDRE-MAVIL ACADEMY - Calibrateur + Ecole","choisis":"Choisis ton transmetteur","tech":"Technicien","tag":"TAG","install":"Installation","test":"Test Terrain","applique":"Valeur Appliquée","lu":"Courant LU sur Druck (mA)","theo":"mA THEORIQUE","lu2":"mA LU (Druck)","ajouter":"Ajouter ce test à l'Historique","rapport":"Rapports PDF + Excel","pdf":"Télécharger le Rapport PDF","excel":"Télécharger le Fichier Excel (.xlsx)","hist":"Historique","effacer":"Effacer Historique","aucun":"Aucun test.","ajoute_dabord":"Ajoute d'abord 1 test à l'historique.","form_lin":"Formule Linéaire : mA = 4 + (PV - Min) / (Max - Min) x 16","form_dp":"Débit = K x racine(DP)","croit":"Avec","croit2":"mA lu, le transmetteur croit que la valeur est","au_lieu":"au lieu de","bon":"BON","surv":"A SURVEILLER","retal":"A RE-ETALONNER","conv_p":"Convertisseur Pression","conv_t":"Convertisseur Température","courbe":"Courbe","pvmin":"PV Min","pvmax":"PV Max","debitmax":"Débit Max","val_mbar":"Valeur en mbar","val_c":"Valeur en °C","kfact":"K-Facteur auto","photo":"Photo de la Plaque du Transmetteur","photo_btn":"Prendre / Choisir une photo de la plaque","photo_ok":"Photo enregistrée !","photo_del":"Supprimer la photo","cinq":"Calibration Auto 5 Points (0-25-50-75-100%)","cinq_info":"Tu rentres SEULEMENT les 5 mA LUS.","cinq_btn":"Ajouter les 5 points à l'Historique","point":"Point","ecole":"ANDRE-MAVIL ACADEMY - Instrumentation - Chapitre par Chapitre","diplome":"Télécharger mon Diplôme (PDF)","acc_titre":"Bienvenue à ANDRE-MAVIL ACADEMY","acc_sous":"L'école qui t'apprend à mesurer juste et à calibrer comme un pro.","acc_p1":"Tu es technicien à Douala, en usine, en centrale. Tu veux COMPRENDRE les transmetteurs, pas seulement les changer. Cette école est faite pour toi.","acc_p2":"Comment ça marche ? 1) Choisis ta langue en haut. 2) Va dans Calibration pour tester un transmetteur. 3) Va dans ANDRE-MAVIL ACADEMY pour apprendre chapitre par chapitre. 4) Réponds aux QCM. 5) Télécharge ton Diplôme à 38/48.","acc_p3":"Qu'est-ce que tu vas apprendre ? 4-20 mA, TAG, Range, Pt100, Calibration avec Druck, Zéro / Span, Débit par DP, PID, HART, et les 10 pannes de Douala.","acc_fondateur":"Fondateur : André Mavil Njikeu | Douala - Cameroun"}
    jours=["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"]; mois=["Janvier","Fevrier","Mars","Avril","Mai","Juin","Juillet","Aout","Septembre","Octobre","Novembre","Decembre"]; type_temp,type_press,type_debit,type_niv="Température","Pression","Débit par DP (Racine Carrée)","Niveau"; unite_debit_list=["m³/h","L/s","kg/h","T/h"]
def C(t,p,o,c,q):
    return {"titre":t,"prerequis":p,"objectifs":o,"cours":c,"qcm":q}
def Q(q,opts,rep,expl):
    return {"q":q,"options":opts,"rep":rep,"expl":expl}
def get_chapitres(lang):
    if lang=="EN":
        return {
        "CH1": C("Chapter 1 : Discover Instrumentation","No prerequisite. You only need to read and count, and to have seen a plant.","At the end, you will know : instrumentation, the four values, the loop Measure Think Act.","1. What is instrumentation? It is all devices to measure, control and secure a plant without staying next to the machine. Without it, you would need one man per tank, 24h a day. 2. Four values : Temperature in degrees, Pressure in bar, Flow in m3/h, Level in metres. 3. Loop : MEASURE transmitter measures, THINK controller compares with setpoint, ACT valve opens. Example : LT measures 2.5 m, setpoint 3.0 m, valve opens to fill. 4. What is a tank? A large container to store a liquid.",[Q("Q1 - Instrumentation is used to :", ["A) Repair motors","B) Measure, control and secure a plant","C) Clean tanks","D) Make coffee"],"B) Measure, control and secure a plant","Basic definition."),Q("Q2 - Four basic values ?", ["A) Temperature, pressure, flow, level","B) Speed, weight, colour, smell","C) Voltage, current, power, resistance","D) Length, width, height, weight"],"A) Temperature, pressure, flow, level","TPFL."),Q("Q3 - In the loop, who acts ?", ["A) The transmitter","B) The controller","C) The valve","D) The sensor"],"C) The valve","Transmitter measures, controller thinks, valve acts."),Q("Q4 - Tank must be at 3.0 m. It is at 2.5 m. What does controller do ?", ["A) It closes the valve","B) It opens the valve to fill the tank","C) It stops the transmitter","D) It does nothing"],"B) It opens the valve to fill the tank","0.5 m missing, must fill.")]),
        "CH2": C("Chapter 2 : The 4-20 mA signal","Chapter 1 validated. Know four values and loop.","At the end, you will know : why 4-20 mA, convert percent to mA, use formula mA = 4 + (PV-Min)/(Max-Min) x 16, interpret 0 mA and 24 mA.","1. Why never 0-20 mA? 0 mA = broken wire or fault, you cannot know. With 4-20 mA : 0 mA = FAULT, 4 mA = 0 percent, 20 mA = 100 percent. 4 mA also powers transmitter in 2 wires. 2. Table : 0% = 4, 25% = 8, 50% = 12, 75% = 16, 100% = 20 mA. 3. Formula : mA = 4 + (PV-Min)/(Max-Min) x 16. Example : 0-10 bar, apply 5 bar, mA = 4 + 0.5 x 16 = 12.00 mA. Perfect. Example : 0-200 deg, read 8 mA, PV = 50 deg. Example : theory 12 mA, read 12.50 mA, error = 3.12 percent, TO RE-CALIBRATE.",[Q("Q1 - Why 4-20 mA ?", ["A) Prettier","B) To detect broken wire, 0 mA means fault, and to power transmitter","C) Cheaper","D) Faster"],"B) To detect broken wire, 0 mA means fault, and to power transmitter","0 mA = fault."),Q("Q2 - 75% = ?", ["A) 4 mA","B) 8 mA","C) 12 mA","D) 16 mA"],"D) 16 mA","0%=4, 25%=8, 50%=12, 75%=16."),Q("Q3 - Transmitter 0-10 bar, PV = 2.5 bar. mA ?", ["A) 4 mA","B) 8 mA","C) 12 mA","D) 20 mA"],"B) 8 mA","2.5 bar = 25% = 8 mA."),Q("Q4 - You read 0.00 mA. What do you do ?", ["A) Say pressure is 0","B) Check 24V, fuse and cable. It is a fault.","C) Do zero","D) Change range"],"B) Check 24V, fuse and cable. It is a fault.","0 mA is never a measurement.")]),
        "CH3": C("Chapter 3 : TT - PT - FT - LT - Read a TAG","Chapters 1 and 2. Know four values and 4-20 mA.","At the end, you will decode any TAG in 5 seconds, explain three parts of transmitter.","1. TAG : PT-1001. First letter = WHAT IT MEASURES. P = Pressure, T = Temperature, F = Flow, L = Level. Second letter = T = Transmitter. Numbers = loop. 2. Table : TT = Temperature, PT = Pressure, FT = Flow, LT = Level. 3. Three parts : SENSOR = nose, ELECTRONICS = brain converts to 4-20 mA, OUTPUT = mouth talks to PLC.",[Q("Q1 - PT-1001 means ?", ["A) Temperature transmitter","B) Pressure transmitter, loop 1001","C) Flow transmitter","D) Level transmitter"],"B) Pressure transmitter, loop 1001","P = pressure."),Q("Q2 - Which part converts to 4-20 mA ?", ["A) Sensor","B) Cable","C) Electronics","D) Valve"],"C) Electronics","Sensor senses, electronics converts."),Q("Q3 - FT-2005 measures :", ["A) Temperature","B) Pressure","C) Flow","D) Level"],"C) Flow","F = Flow."),Q("Q4 - Before removing, check :", ["A) Colour","B) TAG on plate and take photo","C) Price","D) Date"],"B) TAG on plate and take photo","Never remove without checking TAG.")]),
        "CH4": C("Chapter 4 : PV - LRV - URV - SPAN - Range","Chapters 2 and 3. Know 4-20 mA and TAG. SPAN = URV - LRV.","At the end, you will define PV, LRV, URV, SPAN, calculate SPAN, explain why transmitter and PLC must have same range.","1. PV = Process Value, real value now, e.g. 5.2 bar. LRV = value for 4 mA, low, e.g. 0 bar. URV = value for 20 mA, high, e.g. 10 bar. SPAN = URV - LRV = 10 bar. 2. CRITICAL : transmitter and PLC must have EXACTLY same range. Example : transmitter 0-10 bar, PLC 0-16 bar, apply 5 bar, transmitter sends 12 mA 50%, PLC thinks 50% of 16 = 8 bar, shows 8 bar instead of 5 bar.",[Q("Q1 - SPAN = ?", ["A) LRV + URV","B) URV - LRV","C) PV + LRV","D) 20 - 4"],"B) URV - LRV","SPAN = high - low."),Q("Q2 - LRV 0, URV 10. SPAN = ?", ["A) 0 bar","B) 5 bar","C) 10 bar","D) 20 bar"],"C) 10 bar","10 - 0 = 10."),Q("Q3 - Transmitter 0-10, PLC 0-16. PV 5 bar, PLC shows :", ["A) 5 bar","B) 8 bar","C) 10 bar","D) 12 bar"],"B) 8 bar","12 mA = 50% of 16 = 8."),Q("Q4 - To check range, look at :", ["A) Only plate","B) Only PLC","C) Plate and PLC, both identical","D) Neither"],"C) Plate and PLC, both identical","Both must be identical.")]),
        "CH5": C("Chapter 5 : Pt100 - Thermocouple - Cell - Sensors","Chapters 2 to 4. Know 4-20 mA, TAG, range.","At the end, you will explain Pt100, thermocouple K, cell, choose sensor, wire Pt100 3 wires.","1. Pt100 : platinum resistance, at 0 deg = 100 ohms, range -50 to +200 deg, very precise, for tanks, water, food. 2. Thermocouple K : two metals, creates millivolts, range -200 to +1200 deg, for oven. K : yellow = +, red = -. If reversed, temperature goes DOWN when it heats. 3. Pressure cell : membrane bends with pressure, if blocked, wrong measurement.",[Q("Q1 - At 0 deg, Pt100 =", ["A) 0 ohm","B) 50 ohms","C) 100 ohms","D) 1000 ohms"],"C) 100 ohms","Pt100 = 100 ohms at 0 deg."),Q("Q2 - For oven 600 deg, choose :", ["A) Pt100","B) Thermocouple K","C) Pressure cell","D) Nothing"],"B) Thermocouple K","600 > 200, Pt100 fails."),Q("Q3 - Thermocouple goes down when it heats :", ["A) Normal","B) Reversed polarity","C) Blocked membrane","D) Blown fuse"],"B) Reversed polarity","Plus minus reversed."),Q("Q4 - Pt100 shows -50 deg always :", ["A) Normal","B) Broken wire","C) Short-circuit","D) Closed valve"],"B) Broken wire","Broken wire = infinite resistance.")]),
        "CH6": C("Chapter 6 : Calibrate with Druck - 5 steps","Chapters 2 to 5. Know 4-20 mA, TAG, range, sensors.","At the end, you will calibrate in 5 steps, do 5 points, calculate error, decide GOOD / TO WATCH / RE-CALIBRATE.","1. 5 steps : 1 ISOLATE close valves, MANUAL. 2 CONNECT Druck, mA in series. 3 0% apply LRV, must read 4.00 mA. 4 50% apply middle, must read 12.00 mA. 5 100% apply URV, must read 20.00 mA. Then go DOWN 75, 25, 0%. 2. Error = read - theory. Error % = error / 16 x 100. Example theory 12.00, read 12.30, error 1.87%. 3. Decision : <=0.5% GOOD, 0.5-1% TO WATCH, >1% RE-CALIBRATE. 4. After : reopen valves, AUTO, fill sheet + photo.",[Q("Q1 - Before calibrating, first ?", ["A) Connect Druck","B) Isolate and put in MANUAL","C) Do zero","D) Apply 10 bar"],"B) Isolate and put in MANUAL","Otherwise disturb process."),Q("Q2 - Theory 12.00, read 12.30. Error % ?", ["A) 0.30%","B) 1.87%","C) 12.30%","D) 0%"],"B) 1.87%","(12.30-12)/16 x 100."),Q("Q3 - Error 0.3%, decide :", ["A) RE-CALIBRATE","B) GOOD, you sign","C) TO WATCH","D) Change transmitter"],"B) GOOD, you sign","0.3 < 0.5 = GOOD."),Q("Q4 - After calibration, must :", ["A) Leave quickly","B) Reopen valves, put in AUTO and fill sheet","C) Cut 24V","D) Leave in MANUAL"],"B) Reopen valves, put in AUTO and fill sheet","Classic mistake.")]),
        "CH7": C("Chapter 7 : Read a plate - 2 wires - Wiring","Chapters 3 and 6. Know TAG and 5-point calibration.","At the end, you will read a plate in 30 sec, explain 2, 3, 4 wires, measure mA in series.","PART A Plate : TAG PT-1001, RANGE 0-10 bar, OUTPUT 4-20 mA, SUPPLY 24 VDC, SERIAL, MODEL. Always photo BEFORE removing. PART B Wiring : 2 wires 90% cases, same pair = 24V + 4-20 mA, LOOP. 3 wires : power +, power -, signal. 4 wires : separate power + signal. Measure mA IN SERIES, never in parallel in mA mode : short-circuit.",[Q("Q1 - SUPPLY 24 VDC means :", ["A) Output 24V","B) Power must be 24V","C) Range 24 bar","D) TAG 24"],"B) Power must be 24V","SUPPLY = power."),Q("Q2 - In 2 wires, 2 wires for :", ["A) Power only","B) Signal only","C) Power + signal at same time","D) Nothing"],"C) Power + signal at same time","It is loop."),Q("Q3 - To measure mA, put multimeter :", ["A) Parallel volts","B) Series mA","C) Parallel mA","D) Anywhere"],"B) Series mA","Parallel mA = short-circuit."),Q("Q4 - Transmitter 24V powered with 12V, saturates 15 mA. Do :", ["A) Change transmitter","B) Put 24V power","C) Do zero","D) Change range"],"B) Put 24V power","12V cannot push to 20 mA.")]),
        "CH8": C("Chapter 8 : Zero - Span - Linearity","Chapters 2, 4, 6. Know 4-20 mA, SPAN, 5 points.","At the end, you will tell zero, span, linearity in 10 sec, adjust zero then span.","1. ZERO error : all shifted same, e.g. 4.50 at 0 bar instead of 4.00, 20.50 at 10 bar instead of 20.00, shift +0.50. SPAN error : low good, high wrong, e.g. 4.00 at 0 bar, 19.00 at 10 bar instead of 20.00. LINEARITY : middle bent, e.g. 0% good, 100% good, 50% = 11.00 instead of 12.00. 2. Order : FIRST ZERO at 0%, THEN SPAN at 100%, check ZERO again.",[Q("Q1 - 4.50 at 0 bar and 20.50 at 10 bar. It is :", ["A) Span","B) Zero","C) Linearity","D) Cable"],"B) Zero","Shift +0.50 = zero."),Q("Q2 - 4.00 at 0 bar good, 19.00 at 10 bar wrong. It is :", ["A) Zero","B) Span","C) Linearity","D) Power"],"B) Span","Low good, high wrong = span."),Q("Q3 - 0% good, 100% good, 50% wrong. It is :", ["A) Zero","B) Span","C) Linearity","D) Polarity"],"C) Linearity","Middle bent."),Q("Q4 - Order ?", ["A) Span then zero","B) Zero then span, then check zero","C) Middle first","D) Random"],"B) Zero then span, then check zero","Always zero first.")]),
        "CH9": C("Chapter 9 : Flow by DP - Square Root","Chapters 2, 4, 6. Know 4-20 mA, SPAN. Root(4)=2.","At the end, you will explain orifice and DP, use Flow = K x root(DP), calculate K.","1. Orifice plate in pipe creates DP. More flow = more DP, but SQUARE ROOT. 2. Flow = K x root(DP). K = Max Flow / root(Max DP). Example Max 100 m3/h for Max DP 500 mbar, K = 4.47, DP 125 mbar, Flow = 50 m3/h. 3. Rule : DP x 4 = Flow x 2. DP 50% = Flow 70.7%. Table : DP 0% Flow 0%, DP 25% Flow 50%, DP 50% Flow 70.7%, DP 100% Flow 100%. mA follows DP linear, PLC does root.",[Q("Q1 - DP x 4, flow ?", ["A) x 4","B) x 2","C) x 8","D) No change"],"B) x 2","Root(4)=2."),Q("Q2 - Max 100 m3/h for Max DP 500 mbar. DP 125, flow ?", ["A) 25","B) 50","C) 75","D) 100"],"B) 50","125 = 25% DP, root 0.25 = 0.5."),Q("Q3 - DP 50%, flow ?", ["A) 50%","B) 70.7%","C) 25%","D) 100%"],"B) 70.7%","Root(0.5)=0.707."),Q("Q4 - mA of FT follows :", ["A) Flow, root","B) DP, linear","C) Neither","D) Temperature"],"B) DP, linear","Transmitter sends mA for DP.")]),
        "CH10": C("Chapter 10 : Valves - PID - Full Loop","Chapters 1 to 4. Know loop Measure Think Act, 4-20 mA.","At the end, you will explain full loop, P I D, ON-OFF vs control valve.","1. Loop : Transmitter MEASURES, PID THINKS, valve ACTS. Example LT 2.5 m, setpoint 3.0 m, valve opens 60%, level goes to 3.0 m. 2. PID : P = Proportional, bigger error = stronger action. I = Integral, patience, corrects slowly. D = Derivative, anticipation, brakes before overshoot. P = force, I = patience, D = anticipation. 3. Valves : ON-OFF = all or nothing. Control = 0-100% gradually. Pneumatic needs air 4-6 bar.",[Q("Q1 - In loop, who THINKS ?", ["A) Transmitter","B) PID controller","C) Valve","D) Sensor"],"B) PID controller","Transmitter measures, controller thinks."),Q("Q2 - What does P do ?", ["A) Anticipates","B) Acts proportionally to error","C) Corrects slowly","D) Nothing"],"B) Acts proportionally to error","P = Proportional."),Q("Q3 - Control valve opens :", ["A) All or nothing","B) 0 to 100% gradually","C) Never","D) Only 50%"],"B) 0 to 100% gradually","ON-OFF = all or nothing."),Q("Q4 - Level not rising, transmitter GOOD. Check :", ["A) Change transmitter","B) Valve in AUTO, air, blockage","C) Change Druck","D) Do zero"],"B) Valve in AUTO, air, blockage","Problem after transmitter.")]),
        "CH11": C("Chapter 11 : HART - Fieldbus","Chapters 2 and 7. Know 4-20 mA and 2-wire.","At the end, you will explain HART, Fieldbus, choose between 4-20 mA, HART, Fieldbus.","1. Classic 4-20 mA says only a number : 12 mA = 5 bar. No TAG, no range, no diagnostic. 2. HART = 4-20 mA + info on top, like SMS. With HART communicator : read TAG, range, diagnostic, change range WITHOUT removing. HART does NOT replace 4-20 mA, adds on top. 3. Fieldbus : everybody talks on same cable, like WhatsApp group.",[Q("Q1 - With HART, you can :", ["A) Change range without removing","B) Delete 4-20 mA","C) Make coffee","D) Nothing more"],"A) Change range without removing","HART = 4-20 + comm."),Q("Q2 - Fieldbus is :", ["A) One cable for many devices","B) Classic 4-20 mA","C) Thermocouple","D) Valve"],"A) One cable for many devices","Like WhatsApp group."),Q("Q3 - Classic 4-20 mA says only :", ["A) TAG","B) A number, the mA","C) Diagnostic","D) Range"],"B) A number, the mA","Just a number."),Q("Q4 - Does HART replace 4-20 mA ?", ["A) Yes","B) No, adds on top","C) Yes, deletes","D) No, useless"],"B) No, adds on top","4-20 stays.")]),
        "CH12": C("Chapter 12 : 10 faults of Douala + Final exam","All chapters 1 to 11. Know 4-20 mA, TAG, range, sensors, calibration, zero span, DP, PID, HART.","At the end, you will troubleshoot in 10 min, apply POWER CABLE VALVES PURGE, name 10 faults.","1. Method ALWAYS : 1 POWER 24V? Fuse? 2 CABLE broken? Humidity? Polarity? 3 VALVES open? AUTO? 4 PURGE blocked? Air? Membrane? 2. 10 faults : 1 Broken wire 0 mA. 2 No 24V 0 mA. 3 Closed valve. 4 Blocked impulse. 5 Humidity jumping mA. 6 Wrong range. 7 Reversed polarity. 8 Air in line. 9 Moving zero. 10 Forgot to put back in service. 3. Golden rule : NEVER change transmitter before checking power, cable, valves, purge.",[Q("Q1 - You read 0 mA. Check first :", ["A) Change transmitter","B) Power 24V, fuse, cable","C) Do span","D) Change valve"],"B) Power 24V, fuse, cable","0 mA = power/cable 80%."),Q("Q2 - Measurement dancing in Douala, often :", ["A) Range","B) Humidity, water in box","C) Thermocouple","D) PID"],"B) Humidity, water in box","Douala = humidity."),Q("Q3 - After calibration, ALWAYS :", ["A) Leave quickly","B) Reopen valves and put in AUTO","C) Cut 24V","D) Close valves"],"B) Reopen valves and put in AUTO","Classic mistake."),Q("Q4 - Order ?", ["A) Change transmitter first","B) POWER, CABLE, VALVES, PURGE","C) PURGE, POWER, CABLE, VALVES","D) Random"],"B) POWER, CABLE, VALVES, PURGE","Method.")])
        }
    return {
    "CH1": C("Chapitre 1 : Découvrir l'instrumentation","Aucun prérequis. Il suffit de savoir lire et compter, et d'avoir déjà vu une usine, un réservoir ou une chaudière.","À la fin, tu sauras : 1) Expliquer l'instrumentation en une phrase. 2) Citer les quatre grandeurs : température, pression, débit, niveau. 3) Expliquer la boucle Mesurer, Réfléchir, Agir. 4) Donner trois exemples à Douala.","1. Qu'est-ce que l'instrumentation ? C'est l'ensemble des appareils qui permettent de mesurer, de contrôler et de sécuriser une usine sans rester à côté de la machine. Sans elle, il faudrait un homme devant chaque cuve, 24h sur 24. 2. Quatre grandeurs : TEMPÉRATURE en degrés, PRESSION en bar, DÉBIT en m3/h, NIVEAU en mètres. 3. Boucle : MESURER le transmetteur mesure, RÉFLÉCHIR le régulateur compare avec la consigne, AGIR la vanne s'ouvre. Exemple : LT mesure 2,5 m, consigne 3,0 m, vanne ouvre pour remplir. 4. C'est quoi, une cuve ? Une cuve est un grand réservoir pour stocker un liquide. Exemple : cuve d'eau, cuve de gasoil.",[Q("Q1 - L'instrumentation sert à quoi ?", ["A) À réparer les moteurs","B) À mesurer, à contrôler et à sécuriser une usine","C) À nettoyer les cuves","D) À faire du café"],"B) À mesurer, à contrôler et à sécuriser une usine","Définition de base."),Q("Q2 - Quatre grandeurs ?", ["A) La température, la pression, le débit, le niveau","B) La vitesse, le poids, la couleur, l'odeur","C) La tension, le courant, la puissance, la résistance","D) La longueur, la largeur, la hauteur, le poids"],"A) La température, la pression, le débit, le niveau","TPDN."),Q("Q3 - Dans la boucle, qui agit ?", ["A) Le transmetteur","B) Le régulateur","C) La vanne","D) Le capteur"],"C) La vanne","Transmetteur mesure, régulateur réfléchit, vanne agit."),Q("Q4 - Une cuve doit être à 3,0 mètres. Elle est à 2,5 mètres. Que fait le régulateur ?", ["A) Il ferme la vanne","B) Il ouvre la vanne pour remplir la cuve","C) Il arrête le transmetteur","D) Il ne fait rien"],"B) Il ouvre la vanne pour remplir la cuve","Il manque 0,5 m.")]),
    "CH2": C("Chapitre 2 : Le signal 4-20 mA","Chapitre 1 validé. Tu dois connaître les quatre grandeurs et la boucle Mesurer, Réfléchir, Agir.","À la fin, tu sauras : 1) Expliquer pourquoi 4-20 mA et non 0-20 mA. 2) Convertir % en mA et mA en % pour 0, 25, 50, 75, 100%. 3) Utiliser la formule mA = 4 + (PV - Min) / (Max - Min) x 16. 4) Interpréter 0 mA et 24 mA.","1. Pourquoi jamais 0-20 mA ? Tu lis 0 mA. Est-ce pression à 0% ou fil coupé ? Tu ne sais pas. Avec 4-20 mA : 0 mA = PANNE, fil coupé, fusible grillé, pas de 24 volts. 4 mA = 0%. 20 mA = 100%. Les 4 mA servent aussi à ALIMENTER le transmetteur en 2 fils. 2. Tableau : 0% = 4, 25% = 8, 50% = 12, 75% = 16, 100% = 20 mA. 3. Formule : mA = 4 + (PV - Min) / (Max - Min) x 16. Exemple 0-10 bar, tu appliques 5 bar, mA = 4 + 0,5 x 16 = 12,00 mA. Parfait. Exemple 0-200 degrés, tu lis 8 mA, PV = 50 degrés.",[Q("Q1 - Pourquoi 4-20 mA et non 0-20 mA ?", ["A) C'est plus joli","B) Pour détecter un fil coupé, 0 mA = panne, et pour alimenter le transmetteur","C) C'est moins cher","D) Pour aller plus vite"],"B) Pour détecter un fil coupé, 0 mA = panne, et pour alimenter le transmetteur","0 mA = panne."),Q("Q2 - 75% = combien de mA ?", ["A) 4 mA","B) 8 mA","C) 12 mA","D) 16 mA"],"D) 16 mA","0%=4, 75%=16."),Q("Q3 - Transmetteur 0-10 bar, PV = 2,5 bar. mA théorique ?", ["A) 4 mA","B) 8 mA","C) 12 mA","D) 20 mA"],"B) 8 mA","2,5 = 25% = 8 mA."),Q("Q4 - Tu lis 0,00 mA. Que fais-tu ?", ["A) Tu dis pression à 0","B) Tu vérifies 24V, fusible et câble. C'est une panne.","C) Tu fais le zéro","D) Tu changes le range"],"B) Tu vérifies 24V, fusible et câble. C'est une panne.","0 mA n'est jamais une mesure.")]),
    "CH3": C("Chapitre 3 : TT - PT - FT - LT - Savoir lire un TAG","Chapitres 1 et 2. Tu dois connaître les quatre grandeurs et le 4-20 mA.","À la fin, tu sauras : 1) Décoder n'importe quel TAG en 5 secondes. 2) Expliquer les trois parties d'un transmetteur. 3) Ne plus confondre FT et TT. 4) Trouver le bon transmetteur sur un plan.","1. Le TAG : PT-1001. Première lettre = CE QU'IL MESURE. P = Pression, T = Température, F = Flow, débit, L = Level, niveau. Deuxième lettre = T = Transmetteur. Chiffres = numéro de boucle. 2. Tableau : TT = Température, PT = Pression, FT = Débit, LT = Niveau. 3. Trois parties : CAPTEUR = le NEZ, ÉLECTRONIQUE = le CERVEAU, SORTIE = la BOUCHE.",[Q("Q1 - Que veut dire PT-1001 ?", ["A) Transmetteur de température","B) Transmetteur de pression, boucle 1001","C) Transmetteur de débit","D) Transmetteur de niveau"],"B) Transmetteur de pression, boucle 1001","P = pression."),Q("Q2 - Quelle partie convertit en 4-20 mA ?", ["A) Le capteur","B) Le câble","C) L'électronique","D) La vanne"],"C) L'électronique","Capteur sent, électronique convertit."),Q("Q3 - FT-2005 mesure quoi ?", ["A) Une température","B) Une pression","C) Un débit","D) Un niveau"],"C) Un débit","F = Flow."),Q("Q4 - Avant de démonter, que vérifies-tu ?", ["A) La couleur","B) Le TAG sur la plaque et faire une photo","C) Le prix","D) La date"],"B) Le TAG sur la plaque et faire une photo","Ne jamais démonter sans vérifier TAG.")]),
    "CH4": C("Chapitre 4 : PV - LRV - URV - SPAN - Le range","Chapitres 2 et 3. Tu dois connaître 4-20 mA et TAG. SPAN = URV - LRV.","À la fin, tu sauras : 1) Définir PV, LRV, URV, SPAN. 2) Calculer SPAN. 3) Expliquer pourquoi transmetteur et automate doivent avoir le même range. 4) Détecter un mauvais range.","1. PV = Process Value, vraie valeur, exemple 5,2 bar. LRV = valeur pour 4 mA, bas, exemple 0 bar. URV = valeur pour 20 mA, haut, exemple 10 bar. SPAN = URV - LRV = 10 bar. 2. CRITIQUE : transmetteur et automate doivent avoir EXACTEMENT le même range. Exemple transmetteur 0-10, automate 0-16, tu appliques 5 bar, transmetteur envoie 12 mA 50%, automate croit 50% de 16 = 8 bar, il affiche 8 au lieu de 5.",[Q("Q1 - SPAN = ?", ["A) LRV + URV","B) URV - LRV","C) PV + LRV","D) 20 - 4"],"B) URV - LRV","Haut - bas."),Q("Q2 - LRV 0 bar, URV 10 bar. SPAN = ?", ["A) 0 bar","B) 5 bar","C) 10 bar","D) 20 bar"],"C) 10 bar","10 - 0 = 10."),Q("Q3 - Transmetteur 0-10 bar, automate 0-16 bar. PV 5 bar, automate affiche ?", ["A) 5 bar","B) 8 bar","C) 10 bar","D) 12 bar"],"B) 8 bar","12 mA = 50% de 16 = 8."),Q("Q4 - Pour vérifier un range, tu regardes ?", ["A) Seulement la plaque","B) Seulement l'automate","C) Plaque et automate, les deux identiques","D) Ni l'un ni l'autre"],"C) Plaque et automate, les deux identiques","Les deux identiques.")]),
    "CH5": C("Chapitre 5 : Pt100 - Thermocouple - Cellule","Chapitres 2 à 4. Tu dois connaître 4-20 mA, TAG, range.","À la fin, tu sauras : 1) Expliquer Pt100, thermocouple K et cellule. 2) Choisir le bon capteur. 3) Câbler Pt100 3 fils. 4) Diagnostiquer polarité inversée.","1. Pt100 : résistance en platine, à 0 degré = 100 ohms, plage -50 à +200 degrés, très précis, pour cuves, eau. 2. Thermocouple K : deux métaux soudés, crée des millivolts, plage -200 à +1200 degrés, pour four. K : fil jaune = +, fil rouge = -. Si tu inverses, température BAISSE quand ça chauffe. 3. Cellule : membrane se déforme avec pression, si bouchée, mesure fausse.",[Q("Q1 - À 0 degré, un Pt100 fait ?", ["A) 0 ohm","B) 50 ohms","C) 100 ohms","D) 1000 ohms"],"C) 100 ohms","Pt100 = 100 ohms."),Q("Q2 - Pour un four à 600 degrés, tu choisis ?", ["A) Pt100","B) Thermocouple type K","C) Cellule de pression","D) Rien"],"B) Thermocouple type K","600 > 200."),Q("Q3 - Thermocouple qui baisse quand ça chauffe, c'est ?", ["A) Normal","B) Polarité inversée","C) Membrane bouchée","D) Fusible grillé"],"B) Polarité inversée","Inversé."),Q("Q4 - Pt100 qui affiche -50 degrés tout le temps, c'est ?", ["A) Normal","B) Fil coupé","C) Court-circuit","D) Vanne fermée"],"B) Fil coupé","Fil coupé = infini.")]),
    "CH6": C("Chapitre 6 : Calibrer avec le Druck","Chapitres 2 à 5. Tu dois connaître 4-20 mA, TAG, range, capteurs.","À la fin, tu sauras : 1) Calibrer en 5 étapes. 2) Faire 5 points. 3) Calculer erreur en %. 4) Décider BON / À SURVEILLER / À RE-ÉTALONNER.","1. 5 étapes : 1 ISOLE ferme vannes, mets en MANUEL. 2 BRANCHE Druck, mA en série. 3 0% applique LRV, dois lire 4,00 mA. 4 50% applique milieu, dois lire 12,00 mA. 5 100% applique URV, dois lire 20,00 mA. Puis REDESCENDS 75, 25, 0%. 2. Erreur = lu - théorique. Erreur % = erreur / 16 x 100. Exemple théorique 12,00, lu 12,30, erreur 1,87%. 3. Décision : <=0,5% BON, 0,5-1% À SURVEILLER, >1% À RE-ÉTALONNER. 4. Après : rouvrir vannes, AUTO, fiche + photo.",[Q("Q1 - Avant de calibrer, première chose ?", ["A) Brancher le Druck","B) Isoler et mettre en MANUEL","C) Faire le zéro","D) Appliquer 10 bar"],"B) Isoler et mettre en MANUEL","Sinon tu perturbes."),Q("Q2 - Théorique 12,00 mA, lu 12,30 mA. Erreur % ?", ["A) 0,30%","B) 1,87%","C) 12,30%","D) 0%"],"B) 1,87%","(12,30-12)/16 x 100."),Q("Q3 - Erreur 0,3%, tu décides ?", ["A) À RE-ÉTALONNER","B) BON, tu signes","C) À SURVEILLER","D) Tu changes transmetteur"],"B) BON, tu signes","0,3 < 0,5."),Q("Q4 - Après calibration, tu dois ?", ["A) Partir vite","B) Rouvrir vannes, remettre en AUTO et remplir fiche","C) Couper 24V","D) Laisser en MANUEL"],"B) Rouvrir vannes, remettre en AUTO et remplir fiche","Oubli classique.")]),
    "CH7": C("Chapitre 7 : Lire une plaque - 2 fils - Câblage","Chapitres 3 et 6. Tu dois connaître TAG et calibration 5 points.","À la fin, tu sauras : 1) Lire une plaque en 30 secondes. 2) Expliquer 2, 3 et 4 fils. 3) Mesurer mA en série. 4) Éviter pièges d'alimentation.","PARTIE A Plaque : TAG PT-1001, RANGE 0-10 bar, OUTPUT 4-20 mA, SUPPLY 24 VDC, SERIAL, MODEL. Toujours photo AVANT de démonter. PARTIE B Câblage : 2 fils 90% des cas, même paire = alim 24V + signal 4-20 mA, BOUCLE. 3 fils : alim +, alim -, signal. 4 fils : alim séparée + signal. Mesurer mA EN SÉRIE, jamais en parallèle en mode mA : court-circuit.",[Q("Q1 - Sur plaque, SUPPLY 24 VDC veut dire ?", ["A) Sortie 24V","B) Alimentation doit être 24V","C) Range 24 bar","D) TAG 24"],"B) Alimentation doit être 24V","SUPPLY = alimentation."),Q("Q2 - En 2 fils, les 2 fils servent à ?", ["A) Alim seulement","B) Signal seulement","C) Alim + signal en même temps","D) Rien"],"C) Alim + signal en même temps","C'est la boucle."),Q("Q3 - Pour mesurer mA, tu mets multimètre ?", ["A) En parallèle en volts","B) En série en mA","C) En parallèle en mA","D) N'importe où"],"B) En série en mA","En parallèle en mA = court-circuit."),Q("Q4 - Transmetteur 24V alimenté en 12V, sature à 15 mA. Que fais-tu ?", ["A) Tu changes transmetteur","B) Tu mets alim 24V","C) Tu fais zéro","D) Tu changes range"],"B) Tu mets alim 24V","12V ne poussent pas à 20 mA.")]),
    "CH8": C("Chapitre 8 : Zéro - Span - Linéarité","Chapitres 2, 4 et 6. Tu dois connaître 4-20 mA, SPAN, calibration 5 points.","À la fin, tu sauras : 1) Différencier zéro, span et linéarité en 10 secondes. 2) Régler dans bon ordre, zéro puis span. 3) Savoir quand changer transmetteur.","1. ZÉRO : tout décalé pareil, exemple 4,50 à 0 bar au lieu de 4,00, 20,50 à 10 bar au lieu de 20,00, +0,50. SPAN : bas bon, haut faux, exemple 4,00 à 0 bar, 19,00 à 10 bar au lieu de 20,00. LINÉARITÉ : milieu tordu, exemple 0% bon, 100% bon, 50% = 11,00 au lieu de 12,00. 2. Ordre : D'ABORD ZÉRO à 0%, PUIS SPAN à 100%, revérifie ZÉRO.",[Q("Q1 - 4,50 mA à 0 bar et 20,50 mA à 10 bar. C'est ?", ["A) Span","B) Zéro","C) Linéarité","D) Câble"],"B) Zéro","Décalage +0,50 = zéro."),Q("Q2 - 4,00 mA à 0 bar, bon, et 19,00 mA à 10 bar, faux. C'est ?", ["A) Zéro","B) Span","C) Linéarité","D) Alimentation"],"B) Span","Bas bon, haut faux."),Q("Q3 - 0% bon, 100% bon, 50% faux. C'est ?", ["A) Zéro","B) Span","C) Linéarité","D) Polarité"],"C) Linéarité","Milieu tordu."),Q("Q4 - Dans quel ordre règle-t-on ?", ["A) Span puis zéro","B) Zéro puis span, puis revérifie zéro","C) Milieu d'abord","D) Au hasard"],"B) Zéro puis span, puis revérifie zéro","Toujours zéro d'abord.")]),
    "CH9": C("Chapitre 9 : Débit par DP - La racine carrée","Chapitres 2, 4 et 6. Tu dois connaître 4-20 mA, SPAN, calibration. Racine(4)=2.","À la fin, tu sauras : 1) Expliquer diaphragme et DP. 2) Utiliser Débit = K x racine(DP). 3) Calculer K. 4) Ne plus dire DP 50% = débit 50%. C'est faux.","1. Diaphragme, plaque avec trou, dans tuyauterie, crée DP. Plus de débit = plus de DP, mais RACINE CARRÉE. 2. Débit = K x racine(DP). K = Débit Max / racine(DP Max). Exemple Débit Max 100 m3/h pour DP Max 500 mbar, K = 4,47, DP 125, Débit = 50. 3. Règle : DP x 4 = Débit x 2. DP 50% = Débit 70,7%. Tableau : DP 0% Débit 0%, DP 25% Débit 50%, DP 50% Débit 70,7%, DP 100% Débit 100%.",[Q("Q1 - DP x 4, le débit fait ?", ["A) x 4","B) x 2","C) x 8","D) Ne change pas"],"B) x 2","Racine(4) = 2."),Q("Q2 - Débit Max 100 pour DP Max 500. DP = 125, débit = ?", ["A) 25","B) 50","C) 75","D) 100"],"B) 50","125 = 25% DP."),Q("Q3 - DP à 50%, débit à ?", ["A) 50%","B) 70,7%","C) 25%","D) 100%"],"B) 70,7%","Racine(0,5) = 0,707."),Q("Q4 - Le mA du FT suit ?", ["A) Le débit, racine","B) La DP, linéaire","C) Ni l'un ni l'autre","D) La température"],"B) La DP, linéaire","Transmetteur envoie mA pour DP.")]),
    "CH10": C("Chapitre 10 : Vannes - PID - La boucle complète","Chapitres 1 à 4. Tu dois connaître boucle Mesurer, Réfléchir, Agir, et 4-20 mA.","À la fin, tu sauras : 1) Expliquer boucle complète. 2) Expliquer P, I, D simplement. 3) Différencier vanne TOR et vanne de réglage. 4) Dépanner niveau qui ne monte pas.","1. Boucle : Transmetteur MESURE, PID RÉFLÉCHIT, vanne AGIT. Exemple LT 2,5 m, consigne 3,0 m, vanne ouvre 60%, niveau monte à 3,0 m. 2. PID : P = Proportionnel, plus erreur grande, plus on agit fort. I = Intégral, patience, corrige petit à petit. D = Dérivé, anticipation, freine avant de dépasser. P = force, I = patience, D = anticipation. 3. Vannes : TOR = Tout Ouvert / Tout Fermé. Réglage = 0 à 100% progressivement. Pneumatique = besoin d'air 4-6 bar.",[Q("Q1 - Dans une boucle, qui RÉFLÉCHIT ?", ["A) Le transmetteur","B) Le régulateur PID","C) La vanne","D) Le capteur"],"B) Le régulateur PID","Transmetteur mesure, régulateur réfléchit."),Q("Q2 - Que fait le P dans PID ?", ["A) Il anticipe","B) Il agit proportionnellement à l'erreur","C) Il corrige lentement","D) Il ne fait rien"],"B) Il agit proportionnellement à l'erreur","P = Proportionnel."),Q("Q3 - Une vanne de réglage s'ouvre comment ?", ["A) Tout ou rien","B) De 0 à 100% progressivement","C) Jamais","D) Seulement à 50%"],"B) De 0 à 100% progressivement","TOR = tout ou rien."),Q("Q4 - Niveau qui ne monte pas, transmetteur BON. Que vérifies-tu d'abord ?", ["A) Tu changes transmetteur","B) Vanne en AUTO, air et blocage","C) Tu changes Druck","D) Tu fais zéro"],"B) Vanne en AUTO, air et blocage","Problème après.")]),
    "CH11": C("Chapitre 11 : HART - Fieldbus - Le transmetteur qui parle","Chapitres 2 et 7. Tu dois connaître 4-20 mA et câblage 2 fils.","À la fin, tu sauras : 1) Expliquer HART en une phrase. 2) Citer 3 choses que HART permet. 3) Expliquer Fieldbus. 4) Choisir entre 4-20 mA, HART, Fieldbus.","1. 4-20 mA classique ne dit qu'un chiffre : 12 mA = 5 bar. Il ne dit pas TAG, range, s'il est malade. 2. HART = 4-20 mA + infos en plus, comme SMS. Avec communicateur HART : lire TAG, range, diagnostic, changer range SANS démonter. HART ne remplace PAS 4-20 mA, il s'ajoute dessus. 3. Fieldbus : tout le monde parle sur même câble, comme groupe WhatsApp.",[Q("Q1 - Avec HART, tu peux ?", ["A) Changer range sans démonter","B) Supprimer 4-20 mA","C) Faire café","D) Rien de plus"],"A) Changer range sans démonter","HART = 4-20 + com."),Q("Q2 - Fieldbus, c'est ?", ["A) Un seul câble pour plusieurs appareils qui parlent","B) Un 4-20 mA classique","C) Un thermocouple","D) Une vanne"],"A) Un seul câble pour plusieurs appareils qui parlent","Comme WhatsApp."),Q("Q3 - Le 4-20 mA classique ne dit que ?", ["A) Le TAG","B) Un chiffre, le mA","C) Le diagnostic","D) Le range"],"B) Un chiffre, le mA","Juste un chiffre."),Q("Q4 - HART remplace-t-il 4-20 mA ?", ["A) Oui, il remplace","B) Non, il s'ajoute dessus","C) Oui, il supprime","D) Non, il ne sert à rien"],"B) Non, il s'ajoute dessus","4-20 reste.")]),
    "CH12": C("Chapitre 12 : Les 10 pannes de Douala","Tous chapitres 1 à 11. Tu dois connaître 4-20 mA, TAG, range, capteurs, calibration, zéro/span, débit DP, vannes PID, HART.","À la fin, tu sauras : 1) Dépanner en 10 minutes. 2) Appliquer méthode ALIM, CÂBLE, VANNES, PURGE. 3) Citer 10 pannes et symptômes. 4) Réussir examen final pour diplôme.","1. Méthode TOUJOURS : 1 ALIM 24V ? Fusible ? 2 CÂBLE fil coupé ? Humidité ? Polarité ? 3 VANNES ouvertes ? AUTO ? 4 PURGE ligne bouchée ? Air ? Membrane ? 2. 10 pannes : 1 FIL COUPÉ 0 mA. 2 24V MANQUANT 0 mA. 3 VANNE FERMÉE. 4 IMPULSION BOUCHÉE. 5 HUMIDITÉ mA qui saute. 6 MAUVAIS RANGE. 7 POLARITÉ INVERSÉE. 8 AIR DANS LIGNE. 9 ZÉRO QUI BOUGE. 10 OUBLI REMISE EN SERVICE. 3. Règle : ne change JAMAIS un transmetteur avant d'avoir vérifié alim, câble, vannes, purge.",[Q("Q1 - Tu lis 0 mA. Tu vérifies en premier ?", ["A) Tu changes transmetteur","B) Alim 24V, fusible et câble","C) Tu fais span","D) Tu changes vanne"],"B) Alim 24V, fusible et câble","0 mA = alim/câble 80%."),Q("Q2 - Mesure danse tout le temps à Douala. C'est souvent ?", ["A) Le range","B) Humidité, eau dans boîte","C) Le thermocouple","D) Le PID"],"B) Humidité, eau dans boîte","Douala = humidité."),Q("Q3 - Après calibration, tu dois TOUJOURS ?", ["A) Partir vite","B) Rouvrir vannes et remettre en AUTO","C) Couper 24V","D) Fermer vannes"],"B) Rouvrir vannes et remettre en AUTO","Oubli classique."),Q("Q4 - Ordre de dépannage ?", ["A) Changer transmetteur d'abord","B) ALIM, CÂBLE, VANNES, PURGE","C) PURGE, ALIM, CÂBLE, VANNES","D) Au hasard"],"B) ALIM, CÂBLE, VANNES, PURGE","Méthode.")])
    }
CHAPITRES=get_chapitres(LANG)
PHOTOS_CHAPITRES = {
    "CH1": [("🏭 Une vraie usine - Tuyaux, vannes, transmetteurs, manos", "photos/USINE_INSTRUMENTATION.jpg"),("🏭 Le transmetteur - L'oeil de l'usine", "photos/CAPTEUR_PRESSION.jpg")],
    "CH2": [("📟 Le transmetteur 4-20 mA - Avec boutons S et Z", "photos/TRANSMETTEUR_PRESSION.jpg"),("📟 Le transmetteur de Pression", "photos/CAPTEUR_PRESSION.jpg")],
    "CH3": [("🔵 PT - Transmetteur de Pression", "photos/CAPTEUR_PRESSION.jpg"),("🔵 PT Differentiel - Avec boutons S et Z", "photos/TRANSMETTEUR_PRESSION.jpg"),("📏 LT - Transmetteur de Niveau a bride", "photos/LT_BRIDE.jpg"),("💧 FT - Debitmetre Massique Honeywell - 179.6 kg/h", "photos/FT_HONEYWELL.jpg")],
    "CH4": [("🏷️ Lire une plaque en 30s - PT100 / 4WIRE, RANGE 0 a 100C, HART", "photos/PLAQUE_TRANSMETTEUR.jpg"),("🏷️ La plaque - S et Z sur le transmetteur", "photos/TRANSMETTEUR_PRESSION.jpg")],
    "CH5": [("🌡️ Sonde Pt100 - La longue tige en inox", "photos/CAPTEUR_TEMPERATURE.jpg"),("🌡️ TT Complet - Transmetteur bleu + sonde Pt100", "photos/SONDE_pt100.jpg"),("🌡️ TT a tete rouge", "photos/TT_ROUGE.jpg"),("🌡️ 2 TT neufs avec ecran - 20.0C", "photos/TT_TRANSMETTEUR_TEMPERATURE.jpg")],
    "CH6": [("🔧 Calibration 5 points - 0% 25% 50% 75% 100% - Le Fluke mesure les mA", "photos/calibration_fluke.jpg")],
    "CH7": [("🔌 Cablage 2 fils - Rouge = 24V, Vert = Signal 4-20mA", "photos/cablage_2fils.jpg")],
    "CH8": [("🎯 Zero (Z) et Span (S) - Les 2 boutons", "photos/TRANSMETTEUR_PRESSION.jpg")],
    "CH9": [("💧 Debit par DP - La plaque cree la difference de pression", "photos/DIAGRAMME.jpg"),("💧 Debit par DP - Transmetteur differentiel", "photos/TRANSMETTEUR_PRESSION.jpg"),("💧 FT - Debitmetre Massique", "photos/FT_HONEYWELL.jpg")],
    "CH10": [("⚙️ Vanne de reglage + Servomoteur pneumatique", "photos/VANNE_REGULATION_PLUS_ACTIONNEUR.jpg"),("🎛️ Positionneur seul - 2 manos : SUPPLY + OUTPUT", "photos/POSITIONNEUR.jpg")],
    "CH11": [("📱 Communicateur HART 475 - Le telephone du technicien", "photos/HART475.jpg"),("📱 HART - On se branche sur la boucle 4-20 mA", "photos/cablage_2fils.jpg")],
    "CH12": [("🛠️ Depannage - Calibration avec le Fluke", "photos/calibration_fluke.jpg")],
}
def afficher_photos_chapitre(code_chapitre):
    st.markdown("### 📸 PHOTOS - Regarde les vrais elements")
    photos = PHOTOS_CHAPITRES.get(code_chapitre, [])
    for titre_photo, chemin_photo in photos:
        st.markdown(f"**{titre_photo}**")
        try:
            st.image(chemin_photo, use_container_width=True)
        except:
            st.warning(f"Photo a ajouter : {chemin_photo}")
        st.markdown("---")

VIDEOS_CHAPITRES = {
    "CH6": "https://www.youtube.com/watch?v=L7T92J7wpzE",
    "CH10": "https://www.youtube.com/watch?v=ALOPKxtwebk&t=11s",
}

def afficher_video_chapitre(code_chapitre):
    if code_chapitre in VIDEOS_CHAPITRES:
        st.markdown("### 🎥 VIDEO - Regarde en vrai la calibration")
        st.video(VIDEOS_CHAPITRES[code_chapitre])
        st.markdown("---")
def afficher_logo():
    fichiers = glob.glob("*.jpg") + glob.glob("*.jpeg") + glob.glob("*.png") + glob.glob("*.webp")
    fichiers_tries = sorted(fichiers, key=lambda x: (0 if "logo" in x.lower() else (1 if "whatsapp" in x.lower() else 2), x))
    if fichiers_tries:
        try: st.image(fichiers_tries[0], use_container_width=True); return
        except: pass
    st.markdown("<h1 style='text-align:center;'>🎓 ANDRE-MAVIL ACADEMY</h1>", unsafe_allow_html=True)
afficher_logo()
st.title(f"🎓 {L['titre']}")
st.caption("ANDRE-MAVIL ACADEMY | Mesure juste. Calibre comme un pro. | Douala - Cameroun | Fondateur : André Mavil Njikeu")
st.subheader(f"1️⃣ {L['choisis']}")
type_tx=st.selectbox(L['choisis'],[f"🌡️ {type_temp}",f"🔵 {type_press}",f"💧 {type_debit}",f"📏 {type_niv}"],label_visibility="collapsed")
if type_temp in type_tx:
    type_clean="Temperature"; unite_pv="°C"; pv_min_def,pv_max_def,pv_app_def=0.0,200.0,100.0; label_pv=type_temp; emoji="🌡️"; is_dp=False; tag_def="TT-1001"; couleur1,couleur2="#FF4B4B","#FF8C00"
elif type_press in type_tx:
    type_clean="Pression"; unite_pv="bar"; pv_min_def,pv_max_def,pv_app_def=0.0,10.0,5.0; label_pv=type_press; emoji="🔵"; is_dp=False; tag_def="PT-1001"; couleur1,couleur2="#007BFF","#00C6FF"
elif type_debit in type_tx:
    type_clean="Debit DP"; unite_pv="mbar"; pv_min_def,pv_max_def,pv_app_def=0.0,500.0,125.0; label_pv="DP"; emoji="💧"; is_dp=True; tag_def="FT-1001"; couleur1,couleur2="#00B894","#00CEC9"
else:
    type_clean="Niveau"; unite_pv="m"; pv_min_def,pv_max_def,pv_app_def=0.0,5.0,2.5; label_pv=type_niv; emoji="📏"; is_dp=False; tag_def="LT-1001"; couleur1,couleur2="#6C5CE7","#A29BFE"
maintenant=datetime.now()
date_texte=f"{jours[maintenant.weekday()]} {maintenant.day} {mois[maintenant.month-1]} {maintenant.year}"
heure_texte=maintenant.strftime("%H:%M:%S")
st.markdown(f"""<div style="background: linear-gradient(90deg, {couleur1}, {couleur2}); padding: 14px 18px; border-radius: 12px; color: white; text-align: center; font-size: 17px; font-weight: bold;">📅 {date_texte} | 🕐 {heure_texte} | 📍 Douala</div>""",unsafe_allow_html=True)
c0,c1,c2=st.columns(3)
with c0: technicien=st.text_input(L['tech'],value="André Mavil Njikeu")
with c1: tag=st.text_input(L['tag'],value=tag_def)
with c2: unite_debit=st.selectbox("Unité Débit",unite_debit_list)
st.markdown("---")
st.subheader(f"📸 {L['photo']}")
photo=st.camera_input(L['photo_btn'])
if photo is not None:
    st.session_state.photo_plaque=photo.getvalue(); st.image(photo,caption=f"Plaque - {tag}",width=300); st.success(L['photo_ok'])
elif st.session_state.photo_plaque is not None:
    st.image(st.session_state.photo_plaque,caption=f"Plaque - {tag}",width=300)
    if st.button(f"🗑️ {L['photo_del']}"): st.session_state.photo_plaque=None; st.rerun()
tab0,tab1,tab2,tab3,tab4,tab5,tab6=st.tabs(["🏠 Accueil","📊 Calibration","🔄 Convertisseur","📈 Courbe & Historique","🎓 ANDRE-MAVIL ACADEMY","🏆 Examen Final","🛠️ Trouve la Panne"])
if "examen_fini" not in st.session_state: st.session_state.examen_fini=False
if "compris" not in st.session_state: st.session_state.compris={}
def generer_excel():
    df_h=pd.DataFrame(st.session_state.historique)
    buffer=io.BytesIO()
    with pd.ExcelWriter(buffer,engine="openpyxl") as writer:
        df_h.to_excel(writer,index=False,sheet_name="Calibration")
        infos=pd.DataFrame({"Info":["Ecole","Technicien","TAG","Type","PV Min","PV Max","Date"],"Valeur":["ANDRE-MAVIL ACADEMY",technicien,tag,type_clean,pv_min,pv_max,datetime.now().strftime("%d/%m/%Y %H:%M")]})
        infos.to_excel(writer,index=False,sheet_name="Infos")
    buffer.seek(0)
    return buffer.getvalue()
def generer_diplome(nom,score):
    from fpdf import FPDF
    pdf=FPDF(orientation="L",unit="mm",format="A4"); pdf.add_page()
    pdf.set_fill_color(108,92,231); pdf.rect(0,0,297,210,"F")
    pdf.set_fill_color(255,255,255); pdf.rect(8,8,281,194,"F")
    pdf.set_text_color(108,92,231); pdf.set_font("Arial","B",32); pdf.cell(0,22,clean_txt("ANDRE-MAVIL ACADEMY"),ln=1,align="C")
    pdf.set_font("Arial","B",28); pdf.cell(0,18,clean_txt("DIPLOME"),ln=1,align="C")
    pdf.set_font("Arial","",14); pdf.cell(0,10,clean_txt("Ecole de l'Instrumentation et de la Calibration - Douala"),ln=1,align="C")
    pdf.set_font("Arial","",13); pdf.cell(0,10,clean_txt("Decerne a :"),ln=1,align="C")
    pdf.set_text_color(0,0,0); pdf.set_font("Arial","B",28); pdf.cell(0,18,clean_txt(nom.upper()),ln=1,align="C")
    pdf.set_font("Arial","",14); pdf.cell(0,10,clean_txt("Pour avoir reussi les 12 Chapitres avec Prerequis + QCM"),ln=1,align="C")
    pdf.ln(5); pdf.set_font("Arial","B",16); pdf.set_text_color(0,184,148)
    mention="TRES BIEN" if score>=38 else ("BIEN" if score>=28 else "PASSABLE")
    pdf.cell(0,10,clean_txt(f"MENTION : {mention} - Score QCM : {score} / 48"),ln=1,align="C")
    pdf.set_text_color(0,0,0); pdf.set_font("Arial","",12)
    pdf.cell(0,10,clean_txt(f"Douala, le {datetime.now().strftime('%d/%m/%Y')}"),ln=1,align="C")
    pdf.cell(0,8,clean_txt(f"Fondateur : Andre Mavil Njikeu - ANDRE-MAVIL ACADEMY"),ln=1,align="C")
    pdf.cell(0,8,clean_txt(f"Signature : {nom}"),ln=1,align="C")
    return bytes(pdf.output())
with tab0:
    afficher_logo()
    st.markdown(f"""<div style="background: white; padding: 16px; border-radius: 12px; text-align: center; border: 2px solid #6C5CE7; margin-top: 12px;"><h2 style="margin:0; color:#6C5CE7;">{L['acc_titre']}</h2><p style="font-size:16px;">{L['acc_sous']}</p><p style="margin:0;">{L['acc_fondateur']}</p></div>""",unsafe_allow_html=True)
    st.markdown("---")
    a1,a2,a3,a4=st.columns(4)
    a1.metric("Chapitres","12"); a2.metric("QCM","48 Questions"); a3.metric("Langues","FR + EN"); a4.metric("Diplôme","Inclus")
    st.markdown(f"**{L['acc_p1']}**")
    st.info(L['acc_p2'])
    st.success(L['acc_p3'])
    st.warning("📌 Mesure juste. Calibre comme un pro. | ANDRE-MAVIL ACADEMY - Douala")
with tab1:
    st.subheader(f"2️⃣ {L['install']} - {emoji} {type_tx}")
    col1,col2=st.columns(2)
    with col1: pv_min=st.number_input(f"{L['pvmin']} ({unite_pv})",value=pv_min_def,key="pvmin1")
    with col2: pv_max=st.number_input(f"{L['pvmax']} ({unite_pv})",value=pv_max_def,key="pvmax1")
    if is_dp:
        debit_max=st.number_input(f"{L['debitmax']} (m³/h)",value=2683.28,key="dmax"); k=debit_max/math.sqrt(pv_max) if pv_max>0 else 0; st.info(f"{L['kfact']} : {k:.2f} | {L['form_dp']}")
    else: debit_max=0; k=0; st.info(L['form_lin'])
    st.markdown("---"); st.subheader(f"⚡ {L['cinq']}"); st.info(L['cinq_info'])
    pourcents=[0,25,50,75,100]; lignes_5=[]
    for i,pct in enumerate(pourcents):
        if is_dp: pv_point=(pct/100)*pv_max; pv_theo_point=k*math.sqrt(pv_point) if pv_point>=0 else 0; ma_theo_point=4+(pv_point/pv_max*16) if pv_max>0 else 4
        else: pv_point=pv_min+(pct/100)*(pv_max-pv_min); pv_theo_point=pv_point; ma_theo_point=4+(pct/100)*16
        cA,cB,cC,cD=st.columns([1,1,1,1])
        with cA: st.write(f"**{pct}%**")
        with cB: st.write(f"{pv_point:.1f} {unite_pv}")
        with cC: st.write(f"{ma_theo_point:.2f} mA")
        with cD: ma_lu_point=st.number_input(f"mA lu {pct}%",value=float(round(ma_theo_point,2)),min_value=0.0,max_value=25.0,key=f"ma5_{pct}",label_visibility="collapsed")
        err_pct=(ma_lu_point-ma_theo_point)/16*100; stat=L['bon'] if abs(err_pct)<=0.5 else (L['surv'] if abs(err_pct)<=1.0 else L['retal'])
        lignes_5.append({"Heure":datetime.now().strftime("%H:%M:%S"),"Type":type_clean,"TAG":tag,"PV":round(pv_point,2),"PV Theo":round(pv_theo_point,2),"mA Theo":round(ma_theo_point,2),"mA Lu":ma_lu_point,"Erreur %":round(err_pct,2),"Statut":stat,"Point":f"{pct}%"})
    if lignes_5:
        df5=pd.DataFrame(lignes_5); st.dataframe(df5[["Point","PV","mA Theo","mA Lu","Erreur %","Statut"]],use_container_width=True,hide_index=True)
        max_err=max([abs(x["Erreur %"]) for x in lignes_5])
        if max_err<=0.5: st.success(f"✅ {L['bon']} - Erreur Max : {max_err:.2f}%")
        elif max_err<=1.0: st.warning(f"⚠️ {L['surv']} - Erreur Max : {max_err:.2f}%")
        else: st.error(f"❌ {L['retal']} - Erreur Max : {max_err:.2f}%")
        if st.button(f"➕ {L['cinq_btn']}",use_container_width=True):
            for lig in lignes_5: st.session_state.historique.append(lig)
            st.success(f"✅ 5 points ajoutés ! Total : {len(st.session_state.historique)} tests")
    st.markdown("---"); st.subheader(f"3️⃣ {L['test']} - 1 Point")
    a,b=st.columns(2)
    with a: pv_mesure=st.number_input(f"{label_pv} ({unite_pv})",value=pv_app_def,key="pv1pt")
    with b: ma_lu=st.number_input(L['lu'],value=12.00,min_value=0.0,max_value=25.0,key="malu1pt")
    if is_dp: pv_theo=k*math.sqrt(pv_mesure) if pv_mesure>=0 else 0; label_theo="DÉBIT THÉORIQUE"; unite_theo=unite_debit; ma_theo=4+(pv_mesure/pv_max*16) if pv_max>0 else 4; dp_est=((ma_lu-4)/16*pv_max) if ma_lu>=4 else 0; pv_estime=k*math.sqrt(dp_est) if dp_est>=0 else 0
    else: span=pv_max-pv_min; ma_theo=4+((pv_mesure-pv_min)/span*16) if span!=0 else 4; pv_theo=pv_mesure; label_theo=L['applique']; unite_theo=unite_pv; pv_estime=pv_min+((ma_lu-4)/16*span) if ma_lu>=4 else pv_min
    erreur=ma_lu-ma_theo; erreur_pct=erreur/16*100; statut=L['bon'] if abs(erreur_pct)<=0.5 else (L['surv'] if abs(erreur_pct)<=1.0 else L['retal'])
    m1,m2,m3=st.columns(3); m1.metric(label_theo,f"{pv_theo:.2f} {unite_theo}"); m2.metric(L['theo'],f"{ma_theo:.2f} mA"); m3.metric(L['lu2'],f"{ma_lu:.2f} mA")
    prog=pv_mesure/pv_max if is_dp and pv_max>0 else ((pv_mesure-pv_min)/(pv_max-pv_min) if (pv_max-pv_min)!=0 else 0); st.progress(min(max(prog,0.0),1.0))
    st.info(f"{L['croit']} {ma_lu:.2f} mA {L['croit2']} : {pv_estime:.2f} {unite_theo} ({L['au_lieu']} {pv_theo:.2f})")
    if abs(erreur_pct)<=0.5: st.success(f"✅ {L['bon']} - Erreur : {erreur_pct:+.2f}% ({erreur:+.2f} mA)")
    elif abs(erreur_pct)<=1.0: st.warning(f"⚠️ {L['surv']} - Erreur : {erreur_pct:+.2f}%")
    else: st.error(f"❌ {L['retal']} - Erreur : {erreur_pct:+.2f}%")
    if st.button(f"➕ {L['ajouter']}",use_container_width=True):
        st.session_state.historique.append({"Heure":datetime.now().strftime("%H:%M:%S"),"Type":type_clean,"TAG":tag,"PV":pv_mesure,"PV Theo":round(pv_theo,2),"mA Theo":round(ma_theo,2),"mA Lu":ma_lu,"Erreur %":round(erreur_pct,2),"Statut":statut,"Point":"1pt"}); st.success("✅ Test ajouté !")
    st.markdown("---"); st.subheader(f"📄 {L['rapport']}")
    if st.session_state.historique:
        try:
            from fpdf import FPDF
            pdf=FPDF(); pdf.add_page(); pdf.set_font("Arial","B",16); pdf.cell(0,10,clean_txt("ANDRE-MAVIL ACADEMY - RAPPORT DE CALIBRATION"),ln=1,align="C"); pdf.set_font("Arial","",11); pdf.cell(0,8,clean_txt(f"Technicien : {technicien}"),ln=1); pdf.cell(0,8,clean_txt(f"TAG : {tag} | Type : {type_clean}"),ln=1); pdf.cell(0,8,clean_txt(f"Date : {datetime.now().strftime('%d/%m/%Y %H:%M')}"),ln=1)
            pdf.ln(5); pdf.set_font("Arial","B",9); pdf.cell(22,8,"Point",border=1); pdf.cell(22,8,"PV",border=1); pdf.cell(22,8,"PV Theo",border=1); pdf.cell(25,8,"mA Theo",border=1); pdf.cell(25,8,"mA Lu",border=1); pdf.cell(25,8,"Erreur %",border=1); pdf.cell(49,8,"Statut",border=1,ln=1); pdf.set_font("Arial","",9)
            for r in st.session_state.historique:
                pdf.cell(22,8,clean_txt(str(r.get("Point",""))),border=1); pdf.cell(22,8,clean_txt(str(r["PV"])),border=1); pdf.cell(22,8,clean_txt(str(r["PV Theo"])),border=1); pdf.cell(25,8,clean_txt(str(r["mA Theo"])),border=1); pdf.cell(25,8,clean_txt(str(r["mA Lu"])),border=1); pdf.cell(25,8,clean_txt(str(r["Erreur %"])),border=1); pdf.cell(49,8,clean_txt(str(r["Statut"])),border=1,ln=1)
            pdf_bytes=bytes(pdf.output()); st.download_button(f"📥 {L['pdf']}",data=pdf_bytes,file_name=f"Rapport_{tag}.pdf",mime="application/pdf",use_container_width=True)
        except Exception as e: st.warning(f"PDF en maintenance, utilise Excel. Erreur : {e}")
        excel_data=generer_excel(); st.download_button(f"📥 {L['excel']}",data=excel_data,file_name=f"Historique_{tag}.xlsx",mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",use_container_width=True)
    else: st.info(L['ajoute_dabord'])
with tab2:
    st.subheader(f"🔄 {L['conv_p']}"); mbar=st.number_input(L['val_mbar'],value=500.0); c1,c2=st.columns(2)
    with c1: st.metric("bar",f"{mbar/1000:.4f} bar"); st.metric("kPa",f"{mbar/10:.2f} kPa"); st.metric("Pa",f"{mbar*100:.0f} Pa")
    with c2: st.metric("psi",f"{mbar*0.0145038:.3f} psi"); st.metric("mmH2O",f"{mbar*10.1972:.1f} mmH2O"); st.metric("inH2O",f"{mbar*0.401463:.2f} inH2O")
    st.markdown("---"); st.subheader(f"🌡️ {L['conv_t']}"); tc=st.number_input(L['val_c'],value=100.0); st.metric("°F",f"{tc*9/5+32:.1f} °F"); st.metric("Kelvin",f"{tc+273.15:.2f} K")
with tab3:
    st.subheader(f"📈 {L['courbe']}")
    if is_dp: dps=np.linspace(0,pv_max,11); debits=[k*math.sqrt(d) for d in dps]; df_courbe=pd.DataFrame({"DP (mbar)":dps.round(1),"Débit":np.round(debits,2)}); st.line_chart(df_courbe.set_index("DP (mbar)")); st.dataframe(df_courbe,use_container_width=True)
    else: pvs=np.linspace(pv_min,pv_max,11); mas=[4+((p-pv_min)/(pv_max-pv_min)*16) if pv_max!=pv_min else 4 for p in pvs]; df_courbe=pd.DataFrame({f"PV ({unite_pv})":np.round(pvs,2),"mA":np.round(mas,2)}); st.line_chart(df_courbe.set_index(f"PV ({unite_pv})")); st.dataframe(df_courbe,use_container_width=True)
    st.markdown("---"); st.subheader(f"📋 {L['hist']} ({len(st.session_state.historique)} tests)")
    if st.session_state.historique:
        st.dataframe(pd.DataFrame(st.session_state.historique),use_container_width=True)
        if st.button(f"🗑️ {L['effacer']}",use_container_width=True): st.session_state.historique=[]; st.rerun()
    else: st.info(L['aucun'])
with tab4:
    st.markdown(f"""<div style="background: linear-gradient(90deg, #6C5CE7, #00B894); padding: 16px; border-radius: 12px; color: white; text-align: center;"><h2 style="margin:0;">🎓 ANDRE-MAVIL ACADEMY</h2><p style="margin:5px 0 0 0;">{L['ecole']} | Mesure juste. Calibre comme un pro.</p></div>""",unsafe_allow_html=True)
    total_qcm=sum(st.session_state.scores_qcm.values()) if st.session_state.scores_qcm else 0
    st.markdown("---")
    col_s1,col_s2,col_s3=st.columns(3)
    col_s1.metric("Score QCM Total",f"{total_qcm} / 48"); col_s2.metric("Chapitres Validés",f"{len([v for v in st.session_state.scores_qcm.values() if v>=3])} / 12"); col_s3.metric("Progression",f"{int(total_qcm/48*100)} %")
    st.progress(total_qcm/48 if total_qcm>0 else 0.0)
    if total_qcm>=38:
        st.success(f"🏆 BRAVO {technicien} ! Tu as {total_qcm}/48. Diplôme ANDRE-MAVIL ACADEMY Mention TRÈS BIEN débloqué !")
        try:
            diplome_bytes=generer_diplome(technicien,total_qcm); st.download_button(f"🏆 {L['diplome']}",data=diplome_bytes,file_name=f"Diplome_ANDRE-MAVIL-ACADEMY_{technicien.replace(' ','_')}.pdf",mime="application/pdf",use_container_width=True)
        except Exception as e: st.warning(f"Diplôme : {e}")
    elif total_qcm>=28:
        st.warning(f"👏 Bien {technicien}, {total_qcm}/48. Encore un peu pour TRÈS BIEN (il faut 38/48).")
        try:
            diplome_bytes=generer_diplome(technicien,total_qcm); st.download_button(f"🏆 {L['diplome']} (Mention BIEN)",data=diplome_bytes,file_name=f"Diplome_ANDRE-MAVIL-ACADEMY_{technicien.replace(' ','_')}.pdf",mime="application/pdf",use_container_width=True)
        except: pass
    if st.button("🔄 Recommencer les QCM à zéro"): st.session_state.scores_qcm={}; st.rerun()
    st.markdown("---")
    choix=st.selectbox("Choisis ton Chapitre :",list(CHAPITRES.keys()),format_func=lambda x: CHAPITRES[x]["titre"])
    data=CHAPITRES[choix]
    st.markdown(f"## {data['titre']}")
    st.markdown("---")
    st.markdown(f"📌 **PRÉREQUIS :**\n\n{data['prerequis']}")
    st.markdown(f"🎯 **OBJECTIFS :**")
    st.markdown(formater_liste(data['objectifs']))
    st.markdown("---")
    st.markdown("### 📖 LE COURS")
    st.markdown(formater_cours(data['cours']))
    st.markdown("---")
    afficher_photos_chapitre(choix)
    afficher_video_chapitre(choix)
    st.markdown("---")
    st.markdown("### ✍️ QCM - Réponds aux 4 questions")
    score_mod=0
    for idx,q in enumerate(data["qcm"]):
        st.markdown(f"**{q['q']}**")
        rep_user=st.radio(f"Ta réponse Q{idx+1} - {choix}",q["options"],key=f"qcm_{choix}_{idx}_{LANG}",index=None)
        if rep_user is not None:
            if rep_user==q["rep"]: st.success(f"✅ BONNE RÉPONSE ! {q['expl']}"); score_mod+=1
            else: st.error(f"❌ Pas encore. La bonne réponse est : **{q['rep']}**. Explication : {q['expl']}")
        st.markdown("---")
    if st.button(f"✅ Valider mon score pour {data['titre']}",key=f"val_{choix}_{LANG}"):
        st.session_state.scores_qcm[choix]=score_mod
        if score_mod>=3: st.success(f"🎉 CHAPITRE VALIDÉ ! Score : {score_mod} / 4. Score total : {sum(st.session_state.scores_qcm.values())} / 48")
        else: st.warning(f"Score : {score_mod} / 4. Il faut 3/4 pour valider.")
        st.rerun()
st.markdown("---")
# ============ 🏆 EXAMEN FINAL ============
with tab5:
    st.markdown("## 🏆 EXAMEN FINAL - 20 Questions / 20 Minutes")
    st.warning("Tu dois avoir fini les 12 chapitres. Si tu as 16/20, tu as ton diplôme TRÈS BIEN.")
    if st.button("▶️ Commencer l'Examen Final", use_container_width=True):
        st.session_state.examen_fini=False
        st.session_state.examen_reponses={}
        st.rerun()
    # On prend 20 questions de tous les chapitres
    toutes_q=[]
    for code, d in CHAPITRES.items():
        for q in d["qcm"]:
            toutes_q.append((code,q))
    import random
    random.seed(42)
    questions_examen = toutes_q[:20]  # 20 premieres, melangees deja
    score_ex=0
    for i,(code,q) in enumerate(questions_examen):
        st.markdown(f"**{i+1}. [{code}] {q['q']}**")
        rep=st.radio(f"Examen Q{i+1}", q["options"], key=f"ex_{i}", index=None)
        if rep is not None:
            if rep==q["rep"]:
                st.success("✅ Bon !")
                score_ex+=1
            else:
                st.error(f"❌ Mauvaise. Bonne réponse : {q['rep']} - {q['expl']}")
        st.markdown("---")
    if st.button("✅ Terminer l'Examen - Voir mon score", use_container_width=True):
        st.session_state.examen_fini=True
        st.session_state.score_examen=score_ex
    if st.session_state.examen_fini:
        sc=st.session_state.get("score_examen", score_ex)
        st.metric("Score Examen Final", f"{sc} / 20")
        if sc>=16:
            st.success(f"🏆 BRAVO {technicien} ! {sc}/20 - DIPLÔME TRÈS BIEN DÉBLOQUÉ !")
            try:
                diplome_bytes=generer_diplome(technicien, int(sc*2.4))
                st.download_button("🏆 Télécharger mon Diplôme Examen", data=diplome_bytes, file_name=f"Diplome_Examen_{technicien.replace(' ','_')}.pdf", mime="application/pdf", use_container_width=True)
            except Exception as e: st.warning(f"Diplôme : {e}")
        elif sc>=12:
            st.warning(f"👏 Pas loin {technicien}, {sc}/20. Il faut 16/20. Refais les chapitres CH6 et CH12.")
        else:
            st.error(f"📚 {sc}/20. Relis les chapitres et recommence. Tu peux le faire !")

# ============ 🛠️ SIMULATEUR DE PANNE ============
with tab6:
    st.markdown("## 🛠️ SIMULATEUR - Trouve la Panne à Douala")
    st.info("10 cas réels. Tu es le technicien. Tu choisis la bonne action.")
    pannes=[
        ("PT-1001 affiche 0.00 mA", ["A) Changer le transmetteur","B) Vérifier 24V, fusible et câble","C) Faire le zéro","D) Changer le range"], "B) Vérifier 24V, fusible et câble", "0 mA = 80% alim / câble. Ne change JAMAIS le transmetteur d'abord."),
        ("La mesure danse, saute tout le temps", ["A) Changer le range","B) Vérifier humidité / eau dans la boîte","C) Faire le span","D) Changer le Druck"], "B) Vérifier humidité / eau dans la boîte", "Douala = humidité. Eau dans la boîte = mesure qui danse."),
        ("Après calibration, la vanne ne bouge plus", ["A) Couper le 24V","B) Remettre en AUTO et rouvrir les vannes","C) Changer le transmetteur","D) Partir vite"], "B) Remettre en AUTO et rouvrir les vannes", "Oubli classique ! Tu es resté en MANUEL."),
        ("Thermocouple : température BAISSE quand ça chauffe", ["A) Normal","B) Polarité inversée, inverser + et -","C) Membrane bouchée","D) Fusible grillé"], "B) Polarité inversée, inverser + et -", "Jaune = +, Rouge = -. Si inversé, ça baisse."),
        ("Transmetteur 24V alimenté en 12V, bloque à 15 mA", ["A) Changer transmetteur","B) Mettre alim 24V","C) Faire le zéro","D) Changer le range"], "B) Mettre alim 24V", "12V ne peut pas pousser jusqu'à 20 mA."),
        ("Pt100 affiche -50°C tout le temps", ["A) Normal","B) Fil coupé","C) Court-circuit","D) Vanne fermée"], "B) Fil coupé", "Fil coupé = résistance infinie = -50°C."),
        ("DP à 50%, débit affiché à 50% - C'est faux ?", ["A) Non c'est bon","B) Oui, DP 50% = Débit 70.7%","C) Oui, DP 50% = Débit 25%","D) Je ne sais pas"], "B) Oui, DP 50% = Débit 70.7%", "Racine carrée ! Racine(0.5)=0.707."),
        ("Transmetteur 0-10 bar, automate 0-16 bar. PV 5 bar, automate affiche ?", ["A) 5 bar","B) 8 bar","C) 10 bar","D) 12 bar"], "B) 8 bar", "12 mA = 50% de 16 = 8 bar. Les ranges doivent être identiques."),
        ("Niveau ne monte pas, transmetteur BON", ["A) Changer transmetteur","B) Vérifier vanne en AUTO, air, blocage","C) Changer Druck","D) Faire le zéro"], "B) Vérifier vanne en AUTO, air, blocage", "Problème après le transmetteur, pas le transmetteur."),
        ("4.50 mA à 0 bar et 20.50 mA à 10 bar", ["A) Span","B) Zéro décalé de +0.50","C) Linéarité","D) Câble"], "B) Zéro décalé de +0.50", "Tout décalé pareil = Zéro. On règle zéro d'abord."),
    ]
    score_panne=0
    for i,(titre,opts,bonne,expl) in enumerate(pannes):
        st.markdown(f"**Cas {i+1} : {titre}**")
        rep=st.radio(f"Ta solution Cas {i+1}", opts, key=f"panne_{i}", index=None)
        if rep is not None:
            if rep==bonne:
                st.success(f"✅ BRAVO ! {expl}")
                score_panne+=1
            else:
                st.error(f"❌ Pas encore. Bonne réponse : {bonne}. {expl}")
        st.markdown("---")
    st.metric("Score Simulateur", f"{score_panne} / 10")
    if score_panne>=8:
        st.success("🏆 Tu es prêt pour le terrain à Douala !")
st.caption("ANDRE-MAVIL ACADEMY - André Mavil Njikeu | Mesure juste. Calibre comme un pro. | Douala - Cameroun")
