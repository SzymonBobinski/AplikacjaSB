import streamlit as st
import pandas as pd
import magazyn

# Ustawienia strony ze świąteczną ikoną
st.set_page_config(page_title="Świąteczny Magazyn Mikołaja", page_icon="🎄", layout="centered")

# Świąteczny nagłówek z dekoracjami
st.title("🎄 Świąteczny Magazyn Świętego Mikołaja 🎁")
st.markdown("""
<style>
.stApp {
    background-color: #f5fafd;
}
</style>
""", unsafe_allow_html=True)

# Inicjalizacja danych w sesji
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

st.subheader("🎅 Panel pomocnika Świętego Mikołaja (Zarządzanie elfią pracą)")

# Formularz operacji na magazynie w świątecznej oprawie
with st.form("formularz_magazynowy", clear_on_submit=False):
    lista_towarow = sorted(st.session_state["towary"]["nazwa"].tolist())
    
    nazwa_towaru = st.text_input(
        "Nazwa podarku / towaru:",
        placeholder="np. Długopis niebieski, Słodki upominek...",
        help="Wpisz nazwę nowej zabawki lub wybierz z listy poniżej."
    ).strip()
    
    st.caption(f"❄️ Sugestie z worka Mikołaja: {', '.join(lista_towarow[:4])}... ")
    
    ilosc = st.number_input("Ilość prezentów (min. 1):", min_value=1, value=1, step=1)
    
    cena_jednostkowa = st.number_input(
        "Koszt wytworzenia prezentu (PLN) - przy przyjęciu:", 
        min_value=0.0, 
        value=0.0, 
        step=0.01,
        format="%.2f"
    )
    
    operacja = st.radio("Akcja elfów:", ["Przyjęcie do fabryki (Dostawa)", "Wydanie do sań Mikołaja (Wysyłka)"])
    
    zatwierdz = st.form_submit_button("✨ Zatwierdź i wyślij elfy do pracy!")

# Obsługa akcji po kliknięciu przycisku ze śnieżnym efektem
if zatwierdz:
    if not nazwa_towaru:
        st.error("🔴 Błąd elfa: Nazwa podarku nie może być pusta!")
    else:
        try:
            if "Dostawa" in operacja:
                cena_arg = cena_jednostkowa if cena_jednostkowa > 0 else None
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"],
                    nazwa_towaru,
                    ilosc,
                    cena=cena_arg
                )
                st.success(f"🟢 Sukces! Elfy wyprodukowały i przyjęły: {nazwa_towaru} (sztuk: {ilosc})")
                st.snow()  # Świąteczny efekt padającego śniegu
            elif "Wysyłka" in operacja:
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"],
                    nazwa_towaru,
                    ilosc
                )
                st.success(f"🔔 Juhu! Zapakowano do sań: {nazwa_towaru} (sztuk: {ilosc})")
                st.snow()  # Świąteczny efekt padającego śniegu
        except ValueError as e:
            st.error(f"❌ {str(e)}")

# Prezentacja aktualnego stanu magazynu pod formularzem
st.subheader("📋 Aktualna lista podarków w świątecznym magazynie")
st.dataframe(
    st.session_state["towary"],
    use_container_width=True,
    hide_index=True
)
