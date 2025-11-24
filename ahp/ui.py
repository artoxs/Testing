"""
AHP - Käyttöliittymäfunktiot
Syötteiden kysely ja näyttö
"""

import numpy as np
import pandas as pd
from typing import List, Tuple


def print_box(text: str, width: int = 70, char: str = "="):
    """
    Tulosta laatikkomuotoinen otsikko.
    
    Args:
        text: Otsikkoteksti
        width: Laatikon leveys
        char: Reunamerkki
    """
    print("\n" + char * width)
    print(f"{text:^{width}}")
    print(char * width)


def print_ahp_explanation():
    """
    Selitä AHP-menetelmä käyttäjälle.
    """
    print_box("AHP - ANALYTIC HIERARCHY PROCESS", char="=")
    
    print("""
╔════════════════════════════════════════════════════════════════════╗
║                    MIKÄ ON AHP?                                    ║
╚════════════════════════════════════════════════════════════════════╝

AHP (Analytic Hierarchy Process) on Thomas L. Saatyn (1980) 
kehittämä päätöksenteon tukimenetelmä.

┌────────────────────────────────────────────────────────────────────┐
│ 🎯 TARKOITUS                                                       │
└────────────────────────────────────────────────────────────────────┘
  Auttaa tekemään monimutkaisia päätöksiä systemaattisesti ja
  objektiivisesti vertailemalla vaihtoehtoja pareittain.

┌────────────────────────────────────────────────────────────────────┐
│ 📊 PROSESSI                                                        │
└────────────────────────────────────────────────────────────────────┘

  1️⃣  HIERARKIA
      Määritä tavoite, kriteerit ja vaihtoehdot
      
         TAVOITE (esim. "Valitse paras auto")
            ↓
      KRITEERIT (esim. Hinta, Laatu, Turvallisuus)
            ↓
      VAIHTOEHDOT (esim. Auto A, Auto B, Auto C)

  2️⃣  KRITEERIEN VERTAILU
      "Kumpi kriteeri on tärkeämpi tavoitteen kannalta?"
      → Muodostetaan YKSI vertailumatriisi

  3️⃣  VAIHTOEHTOJEN VERTAILU
      "Kumpi vaihtoehto on parempi tämän kriteerin suhteen?"
      → Muodostetaan yksi matriisi PER KRITEERI

  4️⃣  PAINOARVOJEN LASKENTA
      Geometrinen keskiarvo + normalisointi

  5️⃣  JOHDONMUKAISUUDEN TARKISTUS
      CR < 0.10 → Hyväksyttävä

  6️⃣  LOPPUTULOS
      Painotettu summa → Paras vaihtoehto

┌────────────────────────────────────────────────────────────────────┐
│ 📐 SAATYN ASTEIKKO (1-9)                                           │
└────────────────────────────────────────────────────────────────────┘

  1 = Yhtä tärkeä
  3 = Jonkin verran tärkeämpi
  5 = Selvästi tärkeämpi
  7 = Paljon tärkeämpi
  9 = Äärimmäisen tärkeämpi

  2, 4, 6, 8 = Väliarvot
  1/3, 1/5, 1/7, 1/9 = Käänteisarvot (toinen tärkeämpi)

┌────────────────────────────────────────────────────────────────────┐
│ ✅ EDUT                                                            │
└────────────────────────────────────────────────────────────────────┘
  • Systemaattinen ja toistettava
  • Tarkistaa johdonmukaisuuden
  • Helppo ymmärtää ja käyttää
  • Tieteellisesti perusteltu (tuhansia sovelluksia)

┌────────────────────────────────────────────────────────────────────┐
│ 📚 LÄHDE                                                           │
└────────────────────────────────────────────────────────────────────┘
  Saaty, T. L. (1980). The Analytic Hierarchy Process. McGraw-Hill.
""")
    
    print("=" * 70)
    input("\nPaina ENTER jatkaaksesi...")


def get_items_from_user(item_type: str = "kriteeri") -> List[str]:
    """
    Kysy käyttäjältä lista kohteita (kriteerit tai vaihtoehdot).
    
    Args:
        item_type: "kriteeri" tai "vaihtoehto"
        
    Returns:
        Lista merkkijonoja
    """
    print_box(f"MÄÄRITÄ {item_type.upper()}T", char="-")
    
    print(f"""
Syötä {item_type}t yksi kerrallaan.
Paina ENTER tyhjällä rivillä kun olet valmis.

HUOM: Vähintään 2 {item_type}a tarvitaan.
""")
    
    items = []
    counter = 1
    
    while True:
        if counter <= 2:
            prompt = f"  {counter}. {item_type.capitalize()} (pakollinen): "
        else:
            prompt = f"  {counter}. {item_type.capitalize()} (tai ENTER lopettaa): "
        
        user_input = input(prompt).strip()
        
        # Tyhjä syöte
        if not user_input:
            if len(items) >= 2:
                break
            else:
                print(f"     ❌ Vähintään 2 {item_type}a tarvitaan!")
                continue
        
        # Duplikaatti
        if user_input in items:
            print(f"     ⚠️  '{user_input}' on jo lisätty!")
            continue
        
        # Lisää
        items.append(user_input)
        print(f"     ✅ Lisätty")
        counter += 1
    
    # Näytä yhteenveto
    print(f"\n{'─' * 70}")
    print(f"📋 Yhteensä {len(items)} {item_type}a:")
    for i, item in enumerate(items, 1):
        print(f"  {i}. {item}")
    print("─" * 70)
    
    return items


def display_matrix(items: List[str], matrix: np.ndarray, title: str = "MATRIISI"):
    """
    Näytä matriisi taulukkomuodossa.
    
    Args:
        items: Rivin/sarakkeen nimet
        matrix: NumPy matriisi
        title: Otsikko
    """
    print_box(title, char="─")
    
    # Luo DataFrame
    df = pd.DataFrame(
        matrix,
        index=items,
        columns=items
    )
    
    # Muotoile
    df_formatted = df.map(lambda x: f"{x:6.2f}")
    
    print("\n" + df_formatted.to_string())
    print("\n" + "─" * 70)


def confirm_items(items: List[str], item_type: str) -> bool:
    """
    Kysy käyttäjältä vahvistus.
    
    Args:
        items: Lista kohteita
        item_type: "kriteeri" tai "vaihtoehto"
        
    Returns:
        True jos hyväksytty, False jos pitää muuttaa
    """
    print(f"\n{'─' * 70}")
    while True:
        response = input(f"Ovatko {item_type}t oikein? (k/e): ").strip().lower()
        
        if response == 'k':
            return True
        elif response == 'e':
            return False
        else:
            print("  ⚠️  Vastaa 'k' (kyllä) tai 'e' (ei)")


def ask_criteria() -> Tuple[List[str], np.ndarray]:
    """
    ALIOHJELMA: Kysy kriteerit käyttäjältä.
    
    Returns:
        (kriteerit, tyhjä matriisi)
    """
    print_box("VAIHE 1: KRITEERIEN MÄÄRITTELY", char="═")
    
    print("""
┌────────────────────────────────────────────────────────────────────┐
│ KRITEERIT                                                          │
└────────────────────────────────────────────────────────────────────┘

Kriteerit ovat tekijöitä, joiden perusteella vaihtoehtoja arvioidaan.

ESIMERKKEJÄ:
  • Auton valinta:      Hinta, Kulutus, Turvallisuus, Käytettävyys
  • Asunnon valinta:    Hinta, Sijainti, Koko, Kunto
  • Toimittajan valinta: Hinta, Laatu, Toimitusaika, Luotettavuus
  • Työn valinta:       Palkka, Työnkuva, Sijainti, Kehitysmahdollisuudet
""")
    
    while True:
        # Kysy kriteerit
        criteria = get_items_from_user("kriteeri")
        
        # Luo tyhjä matriisi (diagonaali = 1)
        n = len(criteria)
        matrix = np.eye(n)  # Identiteettimatriisi
        
        # Näytä matriisi
        display_matrix(criteria, matrix, "KRITEERIEN VERTAILUMATRIISI (tyhjä)")
        
        print(f"""
┌────────────────────────────────────────────────────────────────────┐
│ MATRIISIRAKENNE                                                    │
└────────────────────────────────────────────────────────────────────┘

  • Diagonaali (1.00):  Kriteeri vs itse = yhtä tärkeä
  • Yläkolmio:          Täytetään myöhemmin vertailuilla
  • Alakolmio:          Lasketaan automaattisesti (käänteisarvot)
  
  • Vertailuja yhteensä: {n * (n - 1) // 2}
""")
        
        # Vahvistus
        if confirm_items(criteria, "kriteeri"):
            print("\n✅ Kriteerit hyväksytty!")
            return criteria, matrix
        else:
            print("\n🔄 Aloitetaan alusta...\n")


def ask_alternatives() -> Tuple[List[str], np.ndarray]:
    """
    ALIOHJELMA: Kysy vaihtoehdot käyttäjältä.
    
    Returns:
        (vaihtoehdot, tyhjä matriisi)
    """
    print_box("VAIHE 2: VAIHTOEHTOJEN MÄÄRITTELY", char="═")
    
    print("""
┌────────────────────────────────────────────────────────────────────┐
│ VAIHTOEHDOT                                                        │
└────────────────────────────────────────────────────────────────────┘

Vaihtoehdot ovat mahdolliset ratkaisut, joista valitaan paras.

ESIMERKKEJÄ:
  • Autot:         Tesla Model 3, Toyota Prius, VW Golf
  • Asunnot:       Asunto A (Keskusta), Asunto B (Lähiö), Asunto C (Maaseutu)
  • Toimittajat:   Toimittaja X, Toimittaja Y, Toimittaja Z
  • Työpaikat:     Yritys A, Yritys B, Yritys C
""")
    
    while True:
        # Kysy vaihtoehdot
        alternatives = get_items_from_user("vaihtoehto")
        
        # Luo tyhjä matriisi
        n = len(alternatives)
        matrix = np.eye(n)
        
        # Näytä matriisi
        display_matrix(alternatives, matrix, "VAIHTOEHTOJEN VERTAILUMATRIISI (tyhjä)")
        
        print(f"""
┌────────────────────────────────────────────────────────────────────┐
│ HUOMIO                                                             │
└────────────────────────────────────────────────────────────────────┘

  Vaihtoehtoja vertaillaan ERIKSEEN JOKAISELLE KRITEERILLE.
  
  Jos kriteerejä on {4}, luodaan {4} erillistä vertailumatriisia.
  
  Jokainen matriisi sisältää {n * (n - 1) // 2} vertailua.
  Yhteensä: {4} × {n * (n - 1) // 2} = {4 * n * (n - 1) // 2} vertailua.
""")
        
        # Vahvistus
        if confirm_items(alternatives, "vaihtoehto"):
            print("\n✅ Vaihtoehdot hyväksytty!")
            return alternatives, matrix
        else:
            print("\n🔄 Aloitetaan alusta...\n")
            
# LISAYS

"""
AHP - Käyttöliittymäfunktiot
Syötteiden kysely ja näyttö

Päivitetty: 2025-11-23 15:28:15 UTC
Tekijä: artoxs
"""

import numpy as np
import pandas as pd
from typing import List, Tuple, Dict


# ============================================================
# OLEMASSA OLEVAT FUNKTIOT (säilytetään)
# ============================================================

# print_box()
# print_ahp_explanation()
# get_items_from_user()
# display_matrix()
# confirm_items()
# ask_criteria()
# ask_alternatives()

# ... (kaikki aiemmat funktiot säilyvät)


# ============================================================
# UUDET FUNKTIOT: PARITTAISVERTAILUT
# ============================================================

def print_saaty_scale():
    """
    Tulosta Saatyn asteikko käyttäjälle.
    """
    print("\n" + "═" * 70)
    print("📐 SAATYN ASTEIKKO (1-9)")
    print("═" * 70)
    print("""
┌────────────────────────────────────────────────────────────────────┐
│ PERUSSKAALA                                                        │
└────────────────────────────────────────────────────────────────────┘

  1  →  Yhtä tärkeä
        Kaksi elementtiä ovat yhtä tärkeitä

  3  →  Jonkin verran tärkeämpi
        Kokemus ja arvio suosivat hieman yhtä elementtiä

  5  →  Selvästi tärkeämpi
        Vahva suosinta yhdelle elementille

  7  →  Paljon tärkeämpi
        Erittäin vahva suosinta, käytännössä todistettu

  9  →  Äärimmäisen tärkeämpi
        Ylivoimainen tärkeys, selvä ero

┌────────────────────────────────────────────────────────────────────┐
│ VÄLIARVOT                                                          │
└────────────────────────────────────────────────────────────────────┘

  2, 4, 6, 8  →  Kompromissit perusskaalan välillä

┌────────────────────────────────────────────────────────────────────┐
│ KÄÄNTEISARVOT                                                      │
└────────────────────────────────────────────────────────────────────┘

  Jos B on tärkeämpi kuin A:
    • Syötä: 1/3, 1/5, 1/7, 1/9
    • TAI negatiivinen: -3, -5, -7, -9  (muunnetaan automaattisesti)

┌────────────────────────────────────────────────────────────────────┐
│ ESIMERKKEJÄ                                                        │
└────────────────────────────────────────────────────────────────────┘

  "Hinta vs Laatu: Hinta 3× tärkeämpi"        →  syötä: 3
  "Hinta vs Laatu: Laatu 5× tärkeämpi"        →  syötä: 1/5  (tai -5)
  "Hinta vs Laatu: Yhtä tärkeitä"             →  syötä: 1
""")
    print("═" * 70)


def get_pairwise_comparison(item1: str, item2: str, comparison_num: int, total: int) -> float:
    """
    Kysy yksi parittaisvertailu käyttäjältä.
    
    Args:
        item1: Ensimmäinen elementti
        item2: Toinen elementti
        comparison_num: Vertailun numero (1, 2, 3, ...)
        total: Vertailujen kokonaismäärä
        
    Returns:
        Vertailuarvo (positiivinen)
    """
    print(f"\n{'─' * 70}")
    print(f"VERTAILU {comparison_num}/{total}")
    print("─" * 70)
    print(f"\n  A: {item1}")
    print(f"  B: {item2}")
    print(f"\n  ❓ Kumpi on tärkeämpi / parempi?")
    print(f"     • Jos A tärkeämpi → syötä 1-9")
    print(f"     • Jos B tärkeämpi → syötä 1/3, 1/5, ... (tai -3, -5, ...)")
    print(f"     • Jos yhtä tärkeitä → syötä 1")
    
    while True:
        try:
            value_str = input(f"\n  Arvo: ").strip()
            
            if not value_str:
                print("    ⚠️  Tyhjä syöte! Anna arvo.")
                continue
            
            # Käsittele murtoluku (1/3, 1/5, ...)
            if '/' in value_str:
                parts = value_str.split('/')
                if len(parts) != 2:
                    print("    ❌ Virheellinen murtoluku! Käytä muotoa: 1/3")
                    continue
                num = float(parts[0])
                den = float(parts[1])
                if den == 0:
                    print("    ❌ Jakaja ei voi olla 0!")
                    continue
                value = num / den
            else:
                value = float(value_str)
            
            # Negatiivinen → käänteisluku
            if value < 0:
                value = 1 / abs(value)
            
            # Tarkista että arvo on positiivinen
            if value <= 0:
                print("    ❌ Arvo ei voi olla 0 tai negatiivinen!")
                continue
            
            # Varoita epätavallisista arvoista
            if value > 9:
                print(f"    ⚠️  Arvo {value:.2f} on poikkeuksellisen suuri (> 9)")
                print(f"    Saatyn asteikko suosittelee arvoja 1-9.")
                confirm = input("    Jatketaanko silti? (k/e): ").strip().lower()
                if confirm != 'k':
                    continue
            
            # Tulkinta
            if value > 1:
                print(f"\n    ✅ '{item1}' on {value:.2f}× tärkeämpi kuin '{item2}'")
            elif value < 1:
                print(f"\n    ✅ '{item2}' on {1/value:.2f}× tärkeämpi kuin '{item1}'")
            else:
                print(f"\n    ✅ '{item1}' ja '{item2}' ovat yhtä tärkeitä")
            
            return abs(value)
            
        except ValueError:
            print("    ❌ Virheellinen syöte! Anna numero tai murtoluku (esim. 3 tai 1/5)")
        except Exception as e:
            print(f"    ❌ Virhe: {e}")


def fill_pairwise_matrix(items: List[str], matrix: np.ndarray, context: str = "") -> np.ndarray:
    """
    Täytä parittaisvertailumatriisi kysymällä käyttäjältä.
    
    Args:
        items: Lista elementeistä
        matrix: Tyhjä matriisi (diagonaali = 1)
        context: Konteksti (esim. "KRITEERIT" tai "Hankintahinta")
        
    Returns:
        Täytetty matriisi
    """
    n = len(items)
    total_comparisons = n * (n - 1) // 2
    
    print_box(f"PARITTAISVERTAILUT: {context}", char="═")
    
    print(f"""
┌────────────────────────────────────────────────────────────────────┐
│ OHJE                                                               │
└────────────────────────────────────────────────────────────────────┘

  Vertaillaan {n} elementtiä pareittain.
  Yhteensä {total_comparisons} vertailua.
  
  Täytetään vain matriisin yläkolmio.
  Alakolmio lasketaan automaattisesti käänteisarvoina.
""")
    
    # Näytä Saatyn asteikko
    print_saaty_scale()
    
    input("\nPaina ENTER aloittaaksesi vertailut...")
    
    # Kysy vertailut (vain yläkolmio)
    comparison_num = 1
    comparisons_log = []
    
    for i in range(n):
        for j in range(i + 1, n):
            # Kysy vertailu
            value = get_pairwise_comparison(items[i], items[j], comparison_num, total_comparisons)
            
            # Tallenna matriisiin
            matrix[i, j] = value
            matrix[j, i] = 1 / value  # Käänteisarvo
            
            # Lokita
            comparisons_log.append({
                'item1': items[i],
                'item2': items[j],
                'value': value,
                'reciprocal': 1 / value
            })
            
            comparison_num += 1
    
    return matrix


def display_filled_matrix(items: List[str], matrix: np.ndarray, title: str = "MATRIISI"):
    """
    Näytä täytetty matriisi väritetuilla ominaisuuksilla.
    
    Args:
        items: Elementtien nimet
        matrix: NumPy matriisi
        title: Otsikko
    """
    print_box(title, char="═")
    
    # Luo DataFrame
    df = pd.DataFrame(matrix, index=items, columns=items)
    
    print("\n")
    
    # Header
    print(f"{'':20}", end="")
    for item in items:
        print(f"{item:>12}", end="")
    print("\n" + "─" * (20 + 12 * len(items)))
    
    # Rivit
    for i, row_name in enumerate(items):
        print(f"{row_name:20}", end="")
        for j, col_name in enumerate(items):
            value = matrix[i, j]
            
            # Väritys (yksinkertaistettu ASCII-versio)
            if i == j:
                # Diagonaali
                print(f"    [1.00]  ", end="")
            elif i < j:
                # Yläkolmio (käyttäjän syöttämät)
                print(f"    {value:>5.2f}   ", end="")
            else:
                # Alakolmio (käänteisarvot)
                print(f"   ({value:>5.2f})  ", end="")
        print()
    
    print("\n" + "─" * 70)
    print("Selite:")
    print("  [1.00]  = Diagonaali (elementti vs itse)")
    print("   X.XX   = Yläkolmio (käyttäjän syöttämät arvot)")
    print("  (X.XX)  = Alakolmio (automaattiset käänteisarvot)")
    print("─" * 70)


def ask_criteria_with_comparisons() -> Tuple[List[str], np.ndarray]:
    """
    ALIOHJELMA 1: Kysy kriteerit JA niiden parittaisvertailut.
    
    Returns:
        (kriteerit, täytetty matriisi)
    """
    print_box("VAIHE 1: KRITEERIEN MÄÄRITTELY JA VERTAILUT", char="═")
    
    print("""
┌────────────────────────────────────────────────────────────────────┐
│ KRITEERIT                                                          │
└────────────────────────────────────────────────────────────────────┘

Kriteerit ovat tekijöitä, joiden perusteella vaihtoehtoja arvioidaan.

ESIMERKKEJÄ:
  • Auton valinta:      Hinta, Kulutus, Turvallisuus, Käytettävyys
  • Asunnon valinta:    Hinta, Sijainti, Koko, Kunto
  • Toimittajan valinta: Hinta, Laatu, Toimitusaika, Luotettavuus
""")
    
    while True:
        # 1. Kysy kriteerit
        criteria = get_items_from_user("kriteeri")
        
        # 2. Luo tyhjä matriisi
        n = len(criteria)
        matrix = np.eye(n)
        
        # 3. Näytä tyhjä matriisi
        display_matrix(criteria, matrix, "KRITEERIEN MATRIISI (tyhjä)")
        
        # 4. Vahvistus ennen täyttöä
        print("\n" + "─" * 70)
        if not confirm_items(criteria, "kriteeri"):
            print("\n🔄 Aloitetaan alusta...\n")
            continue
        
        # 5. Täytä matriisi parittaisvertailuilla
        matrix = fill_pairwise_matrix(criteria, matrix, "KRITEERIT")
        
        # 6. Näytä täytetty matriisi
        print("\n")
        display_filled_matrix(criteria, matrix, "KRITEERIEN VERTAILUMATRIISI (täytetty)")
        
        # 7. Tarkista matriisiominaisuudet
        print("\n" + "═" * 70)
        print("MATRIISIN TARKISTUS")
        print("═" * 70)
        
        # Tarkista diagonaali
        diag_ok = np.allclose(np.diag(matrix), 1.0)
        print(f"  • Diagonaali (aᵢᵢ = 1):        {'✅ OK' if diag_ok else '❌ VIRHE'}")
        
        # Tarkista symmetria
        symmetry_ok = True
        for i in range(n):
            for j in range(i + 1, n):
                if not np.isclose(matrix[i, j] * matrix[j, i], 1.0):
                    symmetry_ok = False
                    break
        print(f"  • Symmetria (aⱼᵢ = 1/aᵢⱼ):    {'✅ OK' if symmetry_ok else '❌ VIRHE'}")
        
        # Tarkista että kaikki positiivisia
        positive_ok = np.all(matrix > 0)
        print(f"  • Positiivisuus (aᵢⱼ > 0):     {'✅ OK' if positive_ok else '❌ VIRHE'}")
        
        print("─" * 70)
        
        # 8. Kysymys: Hyväksytäänkö vai muutetaan?
        print("\n" + "─" * 70)
        while True:
            response = input("Hyväksytkö matriisin? (k = kyllä, e = tee uudelleen): ").strip().lower()
            
            if response == 'k':
                print("\n✅ Kriteerien matriisi hyväksytty!")
                return criteria, matrix
            elif response == 'e':
                print("\n🔄 Aloitetaan kriteerit alusta...\n")
                break
            else:
                print("  ⚠️  Vastaa 'k' (kyllä) tai 'e' (ei)")
        
        if response == 'e':
            continue


def ask_alternatives_with_comparisons(
    criteria: List[str]
) -> Tuple[List[str], Dict[str, np.ndarray]]:
    """
    ALIOHJELMA 2: Kysy vaihtoehdot JA niiden parittaisvertailut per kriteeri.
    
    Args:
        criteria: Lista kriteereistä
        
    Returns:
        (vaihtoehdot, sanakirja matriiseista per kriteeri)
    """
    print_box("VAIHE 2: VAIHTOEHTOJEN MÄÄRITTELY JA VERTAILUT", char="═")
    
    print(f"""
┌────────────────────────────────────────────────────────────────────┐
│ VAIHTOEHDOT                                                        │
└────────────────────────────────────────────────────────────────────┘

Vaihtoehdot ovat mahdolliset ratkaisut, joista valitaan paras.

HUOMIO:
  Vaihtoehtoja vertaillaan ERIKSEEN JOKAISELLE KRITEERILLE.
  Kriteerejä on {len(criteria)} kpl → {len(criteria)} erillistä matriisia.

ESIMERKKEJÄ:
  • Autot:      Tesla Model 3, Toyota Prius, VW Golf
  • Asunnot:    Asunto A (Keskusta), Asunto B (Lähiö)
  • Toimittajat: Yritys X, Yritys Y, Yritys Z
""")
    
    while True:
        # 1. Kysy vaihtoehdot
        alternatives = get_items_from_user("vaihtoehto")
        
        # 2. Luo tyhjä matriisi
        n = len(alternatives)
        template_matrix = np.eye(n)
        
        # 3. Näytä tyhjä matriisi
        display_matrix(alternatives, template_matrix, "VAIHTOEHTOJEN MATRIISI (tyhjä)")
        
        # 4. Vahvistus
        print("\n" + "─" * 70)
        if not confirm_items(alternatives, "vaihtoehto"):
            print("\n🔄 Aloitetaan alusta...\n")
            continue
        
        # 5. Täytä matriisi JOKAISELLE KRITEERILLE
        matrices = {}
        all_ok = True
        
        for criterion_idx, criterion in enumerate(criteria, 1):
            print("\n" + "═" * 70)
            print(f"KRITEERI {criterion_idx}/{len(criteria)}: {criterion}")
            print("═" * 70)
            
            print(f"""
Nyt vertaillaan VAIHTOEHTOJA kriteerin "{criterion}" suhteen.

KYSYMYS: "Kumpi vaihtoehto on PAREMPI '{criterion}' -kriteerin kannalta?"
""")
            
            input("Paina ENTER jatkaaksesi...")
            
            # Luo uusi tyhjä matriisi tälle kriteerille
            matrix = np.eye(n)
            
            # Täytä matriisi
            matrix = fill_pairwise_matrix(
                alternatives, 
                matrix, 
                f"{criterion}"
            )
            
            # Näytä täytetty matriisi
            print("\n")
            display_filled_matrix(
                alternatives, 
                matrix, 
                f"VAIHTOEHDOT - {criterion} (täytetty)"
            )
            
            # Tallenna
            matrices[criterion] = matrix
        
        # 6. Yhteenveto kaikista matriiseista
        print("\n" + "═" * 70)
        print("YHTEENVETO - KAIKKI VAIHTOEHTOJEN MATRIISIT")
        print("═" * 70)
        
        for criterion in criteria:
            print(f"\n📊 Kriteeri: {criterion}")
            print("─" * 70)
            display_filled_matrix(alternatives, matrices[criterion], f"{criterion}")
        
        # 7. Lopullinen vahvistus
        print("\n" + "═" * 70)
        while True:
            response = input("Hyväksytkö KAIKKI vaihtoehtojen matriisit? (k/e): ").strip().lower()
            
            if response == 'k':
                print("\n✅ Vaihtoehtojen matriisit hyväksytty!")
                return alternatives, matrices
            elif response == 'e':
                print("\n🔄 Aloitetaan vaihtoehdot alusta...\n")
                break
            else:
                print("  ⚠️  Vastaa 'k' (kyllä) tai 'e' (ei)")
        
        if response == 'e':
            continue
