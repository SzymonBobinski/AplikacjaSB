import streamlit as st
import pandas as pd
import magazyn

# Ustawienia strony
st.set_page_config(page_title="System Magazynowy", layout="centered")
st.title("📦 Prosty System Magazynowy - Etap 1")

# Inicjalizacja danych w sesji (generowane tylko raz na sesję)
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

st.subheader("Zarządzanie asortymentem")

# Formularz operacji na magazynie
with st.form("formularz_magazynowy", clear_on_submit=False):
    # Pole wyboru: wpisanie nowego towaru lub wybranie z listy rozwijanej
    lista_towarow = sorted(st.session_state["towary"]["nazwa"].tolist())
    
    nazwa_towaru = st.text_input(
        "Nazwa towaru:",
        help="Wpisz nazwę nowego towaru lub istniejącego z listy."
    ).strip()
    
    st.caption(f"Podpowiedź (istniejące towary): {', '.join(lista_towarow[:4])}... ")
    
    # Wybór ilości
    ilosc = st.number_input("Ilość (min. 1):", min_value=1, value=1, step=1)
    
    # Wybór typu operacji
    operacja = st.radio("Typ operacji:", ["Przyjęcie", "Wydanie"])
    
    # Przycisk zatwierdzenia formularza
    zatwierdz = st.form_submit_button("Wykonaj operację")

# Obsługa akcji po kliknięciu przycisku
if zatwierdz:
    if not nazwa_towaru:
        st.error("Błąd: Nazwa towaru nie może być pusta!")
    else:
        try:
            if operacja == "Przyjęcie":
                # Wywołanie funkcji przyjęcia i zapis w st.session_state
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"], 
                    nazwa_towaru, 
                    ilosc
                )
                st.success(f"Pomyślnie przyjęto towar: {nazwa_towaru} (ilość: {ilosc})")
            elif operacja == "Wydanie":
                # Wywołanie funkcji wydania i zapis w st.session_state
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"], 
                    nazwa_towaru, 
                    ilosc
                )
                st.success(f"Pomyślnie wydano towar: {nazwa_towaru} (ilość: {ilosc})")
        except ValueError as e:
            # Prezentacja błędów z logiki biznesowej
            st.error(str(e))

# Prezentacja aktualnego stanu magazynu pod formularzem
st.subheader("Aktualny stan magazynowy")
st.dataframe(
    st.session_state["towary"],
    use_container_width=True,
    hide_index=True
)
