import streamlit as st

st.set_page_config(page_title="Formation Instrumentation", page_icon="⚙️")

PHOTOS_CHAPITRES = {
    "CH1": [
        ("🏭 Une vraie usine - Tuyaux, vannes, transmetteurs, manos, tout est là", "photos/USINE_INSTRUMENTATION.jpg"),
        ("🏭 Le transmetteur - L'oeil de l'usine", "photos/CAPTEUR_PRESSION.jpg"),
    ],
    "CH2": [
        ("📟 Le transmetteur 4-20 mA - Avec boutons S et Z", "photos/TRANSMETTEUR_PRESSION.jpg"),
        ("📟 Le transmetteur de Pression", "photos/CAPTEUR_PRESSION.jpg"),
    ],
    "CH3": [
        ("🔵 PT - Transmetteur de Pression", "photos/CAPTEUR_PRESSION.jpg"),
        ("🔵 PT Differentiel - Avec boutons S (Span) et Z (Zero)", "photos/TRANSMETTEUR_PRESSION.jpg"),
        ("📏 LT - Transmetteur de Niveau a bride - Monte sur le reservoir", "photos/LT_BRIDE.jpg"),
        ("💧 FT - Debitmetre Massique Honeywell - 179.6 kg/h", "photos/FT_HONEYWELL.jpg"),
    ],
    "CH4": [
        ("🏷️ Lire une plaque en 30s - PT100 / 4WIRE, RANGE 0 a 100C, HART - Rosemount 644", "photos/PLAQUE_TRANSMETTEUR.jpg"),
        ("🏷️ La plaque - S et Z sur le transmetteur", "photos/TRANSMETTEUR_PRESSION.jpg"),
    ],
    "CH5": [
        ("🌡️ Sonde Pt100 / TT - La longue tige en inox, on la plonge dans le tuyau", "photos/CAPTEUR_TEMPERATURE.jpg"),
        ("🌡️ TT Complet - A gauche le transmetteur bleu, a droite la sonde Pt100 seule", "photos/SONDE_pt100.jpg"),
        ("🌡️ TT a tete rouge - Meme chose que le bleu, juste la couleur qui change", "photos/TT_ROUGE.jpg"),
        ("🌡️ 2 TT neufs avec ecran - Ils affichent 20.0C, temperature ambiante", "photos/TT_TRANSMETTEUR_TEMPERATURE.jpg"),
    ],
    "CH6": [
        ("🔧 Calibration 5 points - 0% 25% 50% 75% 100% - Le Fluke mesure les mA", "photos/calibration_fluke.jpg"),
    ],
    "CH7": [
        ("🔌 Cablage 2 fils - Rouge = 24V, Vert = Signal 4-20mA", "photos/cablage_2fils.jpg"),
    ],
    "CH8": [
        ("🎯 Zero (Z) et Span (S) - Les 2 boutons sur le transmetteur", "photos/TRANSMETTEUR_PRESSION.jpg"),
    ],
    "CH9": [
        ("💧 Debit par DP - Q = K x racine de DP - La plaque cree la difference de pression", "photos/DIAGRAMME.jpg"),
        ("💧 Debit par DP - Transmetteur differentiel 4-20 mA", "photos/TRANSMETTEUR_PRESSION.jpg"),
        ("💧 FT - Debitmetre Massique - Il mesure directement en kg/h", "photos/FT_HONEYWELL.jpg"),
    ],
    "CH10": [
        ("⚙️ Vanne de reglage + Servomoteur pneumatique", "photos/VANNE_REGULATION_PLUS_ACTIONNEUR.jpg"),
        ("🎛️ Positionneur seul - 2 manos : SUPPLY + OUTPUT, ecran = position de la vanne", "photos/POSITIONNEUR.jpg"),
    ],
    "CH11": [
        ("📱 Communicateur HART 475 - Le telephone du technicien", "photos/HART475.jpg"),
        ("📱 HART - On se branche sur la boucle 4-20 mA", "photos/cablage_2fils.jpg"),
    ],
    "CH12": [
        ("🛠️ Depannage - Calibration avec le Fluke", "photos/calibration_fluke.jpg"),
    ],
}

def afficher_photos_chapitre(code_chapitre):
    st.markdown("### 📸 PHOTOS - Regarde les vrais elements")
    st.info("Ce sont les VRAIS elements que tu vas voir a l'ecole / en usine. Pas des photos d'internet.")
    photos = PHOTOS_CHAPITRES.get(code_chapitre, [])
    for titre_photo, chemin_photo in photos:
        st.markdown(f"**{titre_photo}**")
        try:
            st.image(chemin_photo, use_container_width=True)
        except:
            st.warning(f"Photo a ajouter : {chemin_photo}")
        st.markdown("---")

CHAPITRES = {
    "CH1": ("CH1 - L'Usine et l'Instrumentation", """
**C'est quoi l'instrumentation ?**
C'est les yeux et les mains de l'usine. Sans elle, l'operateur est aveugle.

**La boucle de regulation :**
1. MESURE : Le transmetteur mesure (Pression, Temperature, Niveau, Debit)
2. DECISION : L'automate compare avec la consigne
3. ACTION : La vanne corrige

**Les 4 grandeurs :**
- **P** = Pression (bar, mbar, KPa)
- **T** = Temperature (C)
- **L** = Niveau (%, m)
- **F** = Debit (kg/h, m3/h)

**Regle d'or :** On ne touche jamais a une vanne ou un transmetteur sans autorisation et sans EPI.
"""),
    "CH2": ("CH2 - Le Signal 4-20 mA", """
**Pourquoi 4-20 mA et pas 0-20 mA ?**
- **4 mA = 0%** : Si le fil est coupe, on tombe a 0 mA. On sait que c'est une panne, pas un 0%.
- **20 mA = 100%**

**Formule magique a retenir :**
Valeur = ((mA - 4) / 16) x Etendue + Debut d'echelle

**Exemple :** Transmetteur 0 a 10 bar qui affiche 12 mA.
((12 - 4) / 16) x 10 = 5 bar.

**Test rapide :** Si tu mesures 4 mA, c'est 0%. 12 mA = 50%. 20 mA = 100%.
"""),
    "CH3": ("CH3 - PT, LT, FT : Pression, Niveau, Debit", """
**PT = Transmetteur de Pression**
Il mesure la pression dans le tuyau. Exemple sur ta photo : 0.000 KPa = tuyau a l'arret.

**LT = Transmetteur de Niveau**
Il mesure le niveau dans un reservoir. Souvent monte sur bride, comme sur ta photo.

**FT = Transmetteur de Debit**
Il mesure combien de produit passe. Exemple : 179.6 kg/h sur ton Honeywell.

**PT Differentiel (DP) :**
Il a 2 entrees : H (Haute) et L (Basse). Il mesure la DIFFERENCE. Il sert pour le niveau et pour le debit.
"""),
    "CH4": ("CH4 - Lire une Plaque Transmetteur", """
**Sur ta plaque Rosemount 644, on lit en 30 secondes :**
- **SENSOR : PT100 / 4WIRE** = le capteur est une Pt100, branchee en 4 fils
- **RANGE : 0 a 100 C** = il mesure de 0 a 100 degres
- **OUTPUT : 4-20 mA HART** = il envoie un signal 4-20 mA
- **SUPPLY : 24 VDC** = il est alimente en 24V continu

**Astuce :** Avant de demonter un transmetteur, prends toujours la photo de sa plaque. C'est sa carte d'identite.
"""),
    "CH5": ("CH5 - Temperature : Pt100 et TT", """
**La Pt100 :**
C'est une resistance qui change avec la temperature.
- A 0 C = 100 ohms
- A 100 C = 138.5 ohms
Plus c'est chaud, plus la resistance monte.

**Le TT (Transmetteur de Temperature) :**
La sonde Pt100 seule donne des ohms. Le TT convertit les ohms en 4-20 mA.
- 4 mA = 0 C
- 20 mA = 100 C (si range 0-100C)

**Les 2 types sur tes photos :**
- Tete bleue et tete rouge = pareil, juste la marque qui change
- Sur l'ecran : 20.0 C = temperature ambiante, c'est normal si la sonde est a l'air libre.
"""),
    "CH6": ("CH6 - Calibration 5 Points", """
**C'est quoi calibrer ?**
Verifier que le transmetteur dit la verite. On lui applique une pression connue, on regarde ce qu'il envoie.

**Les 5 points :**
0% - 25% - 50% - 75% - 100%
Puis on redescend : 75% - 50% - 25% - 0%

**Exemple PT 0-10 bar :**
- 0 bar -> doit envoyer 4 mA
- 2.5 bar -> 8 mA
- 5 bar -> 12 mA
- 7.5 bar -> 16 mA
- 10 bar -> 20 mA

**Materiel :** Pompe de calibration + Manometre de reference + Multimetre / Fluke pour lire les mA.
"""),
    "CH7": ("CH7 - Cablage 2 Fils", """
**Le transmetteur 2 fils est alimente par la boucle elle-meme.**

**Branchement :**
- Fil ROUGE (+) : +24V de l'alimentation
- Fil VERT / NOIR (-) : retour vers l'automate, c'est la que circule le 4-20 mA

**Schema :**
Alim 24V (+) -> Transmetteur (+) -> Transmetteur (-) -> Automate -> Alim 24V (-)

**Erreur classique :** Inverser les fils. Le transmetteur ne s'allume pas, mais il ne grille pas toujours. Verifie toujours avant de mettre sous tension.
"""),
    "CH8": ("CH8 - Zero et Span", """
**Z = ZERO :** C'est le 4 mA. On le regle quand la pression est a 0.
**S = SPAN :** C'est le 20 mA. On le regle quand la pression est au maximum.

**Procedure :**
1. Mettre 0% de pression -> Appuyer sur Z -> doit afficher 4 mA
2. Mettre 100% de pression -> Appuyer sur S -> doit afficher 20 mA
3. Refaire 2 fois, car Z et S s'influencent un peu.

**Avec le Manifold 5 vannes :** On peut faire le zero sans demonter le transmetteur, en l'isolant et en le mettant a l'air libre.
"""),
    "CH9": ("CH9 - Debit par Pression Differentielle", """
**Le principe :**
On met un obstacle dans le tuyau (diaphragme / plaque a orifice). Ca cree une perte de pression.
Plus le debit est grand, plus la difference de pression (DP) est grande.

**Formule :**
Q = K x racine carree de DP

**Attention :** Ce n'est PAS proportionnel !
- Si DP x 4, alors Debit x 2 seulement.
- Exemple : DP = 100 mbar -> Debit = 50%. DP = 400 mbar -> Debit = 100%.

**Le FT Massique Honeywell :** Lui, il mesure directement en kg/h, sans calcul de racine carree.
"""),
    "CH10": ("CH10 - Vanne de Regulation", """
**Les 2 parties de la vanne :**
1. **CORPS DE VANNE :** En bas, traverse par le fluide. C'est lui qui ouvre / ferme.
2. **ACTIONNEUR :** En haut, c'est le muscle. Il recoit de l'air (3-15 psi ou 0.2-1 bar) et il pousse la tige.

**Le POSITIONNEUR :**
C'est le cerveau. Il recoit le 4-20 mA de l'automate et il envoie juste ce qu'il faut d'air a l'actionneur.
- 4 mA = vanne fermee (0%)
- 12 mA = vanne a moitie (50%)
- 20 mA = vanne ouverte (100%)

**Sur ta photo :** Les 2 manos du positionneur : SUPPLY = air qui arrive (6 bar), OUTPUT = air qui part vers l'actionneur.
"""),
    "CH11": ("CH11 - Communicateur HART", """
**C'est quoi HART ?**
C'est un langage qui voyage SUR le signal 4-20 mA, sans le perturber. On peut parler au transmetteur tout en le laissant travailler.

**Le HART 475 :**
C'est le telephone du technicien. On le branche sur la boucle, en parallele.

**Avec lui, on peut :**
- Lire la valeur, l'unite, le range
- Changer le range (ex : de 0-10 bar a 0-6 bar)
- Faire le zero et le span
- Voir si le capteur est en defaut

**Regle :** Ne change jamais un parametre sans noter l'ancien. Sinon tu ne pourras plus revenir en arriere.
"""),
    "CH12": ("CH12 - Depannage", """
**Methode en 4 etapes, toujours dans l'ordre :**

**1. OBSERVER :** Que dit l'operateur ? Que dit l'ecran ? C'est 0 mA ? 4 mA ? 20 mA ? Fixe ou qui bouge ?

**2. MESURER :** Prends ton multimetre. Mesure le 24V, puis le 4-20 mA.

**3. ISOLER :**
- Si 0 mA = fil coupe ou alim HS ou fusible
- Si 4 mA fixe = capteur a zero, vanne fermee, ou transmetteur bloque
- Si 20 mA fixe = capteur sature, surpression, ou span deregle

**4. TESTER :** Avec la pompe de calibration, injecte 0%, 50%, 100% et regarde si le transmetteur suit.

**Ne jamais faire :** Demonter un transmetteur sous pression. Toujours isoler avec le manifold d'abord.
"""),
}

st.title("⚙️ Formation Instrumentation")
st.markdown("Choisis ton chapitre dans le menu a gauche.")

choix_nom = st.sidebar.selectbox("Choisir un chapitre", [v[0] for v in CHAPITRES.values()])
code_choisi = [k for k, v in CHAPITRES.items() if v[0] == choix_nom][0]

st.header(CHAPITRES[code_choisi][0])
st.markdown(CHAPITRES[code_choisi][1])

afficher_photos_chapitre(code_choisi)

st.markdown("### ✍️ A toi de jouer")
st.text_area("Ecris ce que tu as compris sur ce chapitre :")
if st.button("J'ai fini ce chapitre"):
    st.success("Bravo ! Passe au chapitre suivant.")
