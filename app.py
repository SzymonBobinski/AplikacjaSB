import streamlit as st
import pandas as pd
import magazyn

# Ustawienia strony
st.set_page_config(page_title="System Magazynowy", layout="centered")
st.title("📦 Prosty System Magazynowy z Cenami - Etap 1")

# Inicjalizacja danych w sesji
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

st.subheader("Zarządzanie asortymentem")

# Formularz operacji na magazynie
with st.form("formularz_magazynowy", clear_on_submit=False):
    lista_towarow = sorted(st.session_state["towary"]["nazwa"].tolist())
    
    nazwa_towaru = st.text_input(
        "Nazwa towaru:",
        help="Wpisz nazwę nowego towaru lub istniejącego z listy."
    ).strip()
    
    st.caption(f"Podpowiedź (istniejące towary): {', '.join(lista_towarow[:4])}... ")
    
    ilosc = st.number_input("Ilość (min. 1):", min_value=1, value=1, step=1)
    
    # Opcjonalne pole ceny jednostkowej przy przyjęciu towaru
    cena_jednostkowa = st.number_input(
        "Cena jednostkowa (PLN) - opcjonalnie przy przyjęciu:", 
        min_value=0.0, 
        value=0.0, 
        step=0.01,
        format="%.2f"
    )
    
    operacja = st.radio("Typ operacji:", ["Przyjęcie", "Wydanie"])
    
    zatwierdz = st.form_submit_button("Wykonaj operację")

# Obsługa akcji po kliknięciu przycisku
if zatwierdz:
    if not nazwa_towaru:
        st.error("Błąd: Nazwa towaru nie może być pusta!")
    else:
        try:
            if operacja == "Przyjęcie":
                cena_arg = cena_jednostkowa if cena_jednostkowa > 0 else None
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"], 
                    nazwa_towaru, 
                    ilosc,
                    cena=cena_arg
                )
                st.success(f"Pomyślnie przyjęto towar: {nazwa_towaru} (ilość: {ilosc})")
            elif operacja == "Wydanie":
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"], 
                    nazwa_towaru, 
                    ilosc
                )
                st.success(f"Pomyślnie wydano towar: {nazwa_towaru} (ilość: {ilosc})")
        except ValueError as e:
            st.error(str(e))

# Prezentacja aktualnego stanu magazynu pod formularzem
st.subheader("Aktualny stan magazynowy")
st.dataframe(
    st.session_state["towary"],
    use_container_width=True,
    hide_index=True
)
