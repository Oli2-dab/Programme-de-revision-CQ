#   Programme pour le pilotage de révision basé sur les notes de cours personnels
#
#   Olivier Moreau
#

import streamlit as st

#Page

st.title("Platforme de révision pour les cours de pilotage")

#Initialisation

initialisation = {
    "matière_choisie":[],
    "bqjeu":[],
    "etape":"choix_matière",
    "scorecat":{},
    "scoretotal":0,
    "totalcat":{},
    "qdscore":{},
    "qactuel":None,
    "no_q":0,
    "nbquestion":0,
    "répval":False,
    "réussite":False,

    # Variables du jeu de maths
    "choix_opérateur":[],
    "nbmath":0,
    "noqmath":0,
    "score_math":0,
    "opération":"",
    "rép_envoyé":False,
    "choix_math":False,
    "victoire":False,

    # Variables pour la question en cours
    "nb1":None,
    "nb2":None,
    "réponse_jeu":None,
    "op_symbole":None
}

for nom, valeur in initialisation.items():
    if nom not in st.session_state:
        st.session_state[nom] = valeur

avertissement = st.container(border = True)
avertissement.header("AVERTISSEMENT")
avertissement.write("Cette platforme est utiliser pour différents projets.")
avertissement.write("Si vous renconter des erreurs, svp m'écrire pour que je puisse les corriger et que les autres ne les rencontrent pas.")

if st.button("Pour réviser la matière des différents cours") :
    st.switch_page("Pages/jeu.py")

if st.button("Pour pratiquer le calcul mental") :
    st.switch_page("Pages/math.py")

#Version

st.write("Version 2.4.60")

st.markdown("""
-**2.4.60**  
Ajout d'élement dans la banque de question d'instrumentation : Questions en lien avec la matière du première examen.  
-**2.3.60**  
Correction d'erreurs d'affichage.  
-**2.3.55**  
Ajout de toutes les questions pour l'examen 2 d'instrumentation et correction de fautes dans les questions d'instrumentation.  
-**2.2.54**  
Ajout de la banque de question pour le cours d'instrumentation.  
-**2.1.53**  
Ajout de la fonctionnalité pour pratiquer le calcul mental.  
-**1.1.29**  
Mis à jour de la banque de question météo pour la convertir du format de l'ancien site à celui-ci.  
-**1.0.28**  
Lancement du site version publique avec la banque de question de météo.  
-**0.0.0**  
Création du site.
""")