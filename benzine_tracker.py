
import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Benzineverbruik Tracker", layout="centered")

st.title("⛽ Benzineverbruik Tracker")

# Load or initialize data
@st.cache_data
def load_data():
    try:
        tankbeurten = pd.read_csv("tankbeurten.csv")
    except:
        tankbeurten = pd.DataFrame(columns=["Datum", "Liters", "Prijs_per_liter", "Totaalbedrag", "Kilometerstand"])
    try:
        ritten = pd.read_csv("ritten.csv")
    except:
        ritten = pd.DataFrame(columns=["Datum", "Startadres", "Eindadres", "Afstand_km"])
    return tankbeurten, ritten

tankbeurten, ritten = load_data()

# Tabs for navigation
tab1, tab2, tab3 = st.tabs(["🚗 Tankbeurt invoeren", "🛣️ Rit invoeren", "📊 Verbruiksoverzicht"])

with tab1:
    st.header("Tankbeurt invoeren")
    with st.form("tank_form"):
        datum = st.date_input("Datum", value=datetime.today())
        liters = st.number_input("Aantal liters", min_value=0.0, step=0.1)
        prijs = st.number_input("Prijs per liter (€)", min_value=0.0, step=0.01)
        totaal = st.number_input("Totaalbedrag (€)", min_value=0.0, step=0.01)
        kmstand = st.number_input("Kilometerstand", min_value=0)
        submitted = st.form_submit_button("Opslaan")
        if submitted:
            new_row = pd.DataFrame([[datum, liters, prijs, totaal, kmstand]],
                                   columns=["Datum", "Liters", "Prijs_per_liter", "Totaalbedrag", "Kilometerstand"])
            tankbeurten = pd.concat([tankbeurten, new_row], ignore_index=True)
            tankbeurten.to_csv("tankbeurten.csv", index=False)
            st.success("Tankbeurt opgeslagen!")

with tab2:
    st.header("Rit invoeren")
    with st.form("rit_form"):
        datum = st.date_input("Datum", value=datetime.today(), key="ritdatum")
        start = st.text_input("Startadres")
        eind = st.text_input("Eindadres")
        afstand = st.number_input("Afstand (km)", min_value=0.0, step=0.1)
        submitted = st.form_submit_button("Opslaan")
        if submitted:
            new_row = pd.DataFrame([[datum, start, eind, afstand]],
                                   columns=["Datum", "Startadres", "Eindadres", "Afstand_km"])
            ritten = pd.concat([ritten, new_row], ignore_index=True)
            ritten.to_csv("ritten.csv", index=False)
            st.success("Rit opgeslagen!")

with tab3:
    st.header("Verbruiksoverzicht")
    if not tankbeurten.empty and not ritten.empty:
        totaal_km = ritten["Afstand_km"].sum()
        totaal_liters = tankbeurten["Liters"].sum()
        if totaal_liters > 0:
            km_per_liter = totaal_km / totaal_liters
            st.metric("Gemiddeld verbruik (km/l)", f"{km_per_liter:.2f}")
        else:
            st.warning("Nog geen liters geregistreerd.")
        st.subheader("Tankbeurten")
        st.dataframe(tankbeurten)
        st.subheader("Ritten")
        st.dataframe(ritten)
    else:
        st.info("Voer eerst tankbeurten en ritten in om het verbruik te berekenen.")
