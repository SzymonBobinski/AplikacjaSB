import random
import pandas as pd

def generuj_towary(seed=42):
    """
    Generuje początkową bazę 7 przykładowych towarów w magazynie.
    Używa stałego ziarna (seed) dla powtarzalności wyników.
    """
    # Przykładowy wariant magazynu: Artykuły biurowe i papiernicze
    asortyment = [
        "Długopis niebieski",
        "Zeszyt A5 w kratkę",
        "Segregator A4 czarny",
        "Papier ksero A4",
        "Zszywacz biurowy",
        "Taśma klejąca",
        "Nożyczki biurowe"
    ]
    
    # Inicjalizacja generatora liczb pseudolosowych
    rng = random.Random(seed)
    
    # Tworzenie listy słowników z losowymi stanami początkowymi
    dane = []
    for towar in asortyment:
        dane.append({
            "nazwa": towar,
            "liczba": rng.randint(10, 100)  # Losowa ilość między 10 a 100 sztuk
        })
        
    # Tworzenie i zwracanie ramki danych
    return pd.DataFrame(dane)

def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Realizuje przyjęcie towaru do magazynu. Zwraca nową kopię DataFrame.
    """
    # Praca na kopii
    nowy_df = df.copy()
    
    # Normalizacja nazwy (usunięcie zbędnych spacji)
    nazwa_czysta = nazwa.strip()
    
    # Sprawdzenie czy towar już istnieje w magazynie
    indeks = nowy_df[nowy_df["nazwa"].str.lower() == nazwa_czysta.lower()].index
    
    if not indeks.empty:
        # Towar istnieje - zwiększamy jego ilość
        idx = indeks[0]
        nowy_df.loc[idx, "liczba"] += n
    else:
        # Towar nie istnieje - dodajemy nowy wiersz przy użyciu pd.concat
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_czysta, "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_wiersz], ignore_index=True)
        
    return nowy_df

def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Realizuje wydanie towaru z magazynu. Zwraca nową kopię DataFrame.
    Zgłasza ValueError w przypadku braku towaru lub zbyt małej ilości.
    """
    nowy_df = df.copy()
    nazwa_czysta = nazwa.strip()
    
    # Szukanie towaru
    indeks = nowy_df[nowy_df["nazwa"].str.lower() == nazwa_czysta.lower()].index
    
    if indeks.empty:
        raise ValueError(f"Błąd: Towar '{nazwa_czysta}' nie istnieje w magazynie.")
        
    idx = indeks[0]
    stan_obecny = nowy_df.loc[idx, "liczba"]
    
    if stan_obecny < n:
        raise ValueError(f"Błąd: Brak wystarczającej ilości towaru '{nazwa_czysta}'. Dostępne: {stan_obecny}, żądane: {n}.")
        
    # Aktualizacja stanu - nawet przy stanie 0 towar pozostaje w tabeli
    nowy_df.loc[idx, "liczba"] = stan_obecny - n
    return nowy_df
