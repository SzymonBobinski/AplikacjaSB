import random
import pandas as pd

def generuj_towary(seed=42):
    """
    Generuje początkową bazę 7 przykładowych towarów w magazynie wraz z cenami.
    Używa stałego ziarna (seed) dla powtarzalności wyników.
    """
    asortyment = [
        "Długopis niebieski",
        "Zeszyt A5 w kratkę",
        "Segregator A4 czarny",
        "Papier ksero A4",
        "Zszywacz biurowy",
        "Taśma klejąca",
        "Nożyczki biurowe"
    ]
    
    rng = random.Random(seed)
    
    dane = []
    for towar in asortyment:
        dane.append({
            "nazwa": towar,
            "liczba": rng.randint(10, 100),
            "cena": round(rng.uniform(2.50, 49.99), 2)  # Losowa cena od 2.50 do 49.99 zł
        })
        
    # Tworzenie i zwracanie ramki danych z kolumnami: nazwa, liczba, cena
    return pd.DataFrame(dane)

def przyjecie(df: pd.DataFrame, nazwa: str, n: int, cena: float = None) -> pd.DataFrame:
    """
    Realizuje przyjęcie towaru do magazynu. Zwraca nową kopię DataFrame.
    Jeśli towar istnieje, opcjonalnie aktualizuje jego cenę.
    """
    nowy_df = df.copy()
    nazwa_czysta = nazwa.strip()
    
    indeks = nowy_df[nowy_df["nazwa"].str.lower() == nazwa_czysta.lower()].index
    
    if not indeks.empty:
        # Towar istnieje - zwiększamy jego ilość i aktualizujemy cenę jeśli podano nową
        idx = indeks[0]
        nowy_df.loc[idx, "liczba"] += n
        if cena is not None and cena > 0:
            nowy_df.loc[idx, "cena"] = cena
    else:
        # Towar nie istnieje - dodajemy nowy wiersz wraz z ceną
        cena_nowa = cena if (cena is not None and cena > 0) else 10.00  # Domyślna cena jeśli nie podano
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_czysta, "liczba": n, "cena": cena_nowa}])
        nowy_df = pd.concat([nowy_df, nowy_wiersz], ignore_index=True)
        
    return nowy_df

def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Realizuje wydanie towaru z magazynu. Zwraca nową kopię DataFrame.
    """
    nowy_df = df.copy()
    nazwa_czysta = nazwa.strip()
    
    indeks = nowy_df[nowy_df["nazwa"].str.lower() == nazwa_czysta.lower()].index
    
    if indeks.empty:
        raise ValueError(f"Błąd: Towar '{nazwa_czysta}' nie istnieje w magazynie.")
        
    idx = indeks[0]
    stan_obecny = nowy_df.loc[idx, "liczba"]
    
    if stan_obecny < n:
        raise ValueError(f"Błąd: Brak wystarczającej ilości towaru '{nazwa_czysta}'. Dostępne: {stan_obecny}, żądane: {n}.")
        
    nowy_df.loc[idx, "liczba"] = stan_obecny - n
    return nowy_df
