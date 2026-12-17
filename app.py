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
    "CH1": "CH1 - L'Usine et l'Instrumentation",
    "CH2": "CH2 - Le Signal 4-20 mA",
    "CH3": "CH3 - PT, LT, FT : Pression, Niveau, Debit",
    "CH4": "CH4 - Lire une Plaque Transmetteur",
    "CH5": "CH5 - Temperature : Pt100 et TT",
    "CH6": "CH6 - Calibration 5 Points",
    "CH7": "CH7 - Cablage 2 Fils",
    "CH8": "CH8 - Zero et Span",
    "CH9": "CH9 - Debit par Pression Differentielle",
    "CH10": "CH10 - Vanne de Regulation",
    "CH11": "CH11 - Communicateur HART",
    "CH12": "CH12 - Depannage",
}

st.title("⚙️ Formation Instrumentation")
st.markdown("Choisis ton chapitre dans le menu a gauche.")

choix_nom = st.sidebar.selectbox("Choisir un chapitre", list(CHAPITRES.values()))
code_choisi = [k for k, v in CHAPITRES.items() if v == choix_nom][0]

st.header(choix_nom)
st.markdown("**Objectif :** Comprendre le vrai materiel, pas seulement la theorie.")
st.markdown("**Regle d'or :** On ne touche jamais a une vanne ou un transmetteur sans autorisation et sans EPI.")

afficher_photos_chapitre(code_choisi)

st.markdown("### ✍️ A toi de jouer")
st.text_area("Ecris ce que tu as compris sur ce chapitre :")
if st.button("J'ai fini ce chapitre"):
    st.success("Bravo ! Passe au chapitre suivant.")
