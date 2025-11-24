"""
AHP - Tulostusfunktiot
Näytä tulokset terminaalissa

Luotu: 2025-11-23 20:08:19 UTC
Tekijä: artoxs
"""

import numpy as np
from typing import List, Dict


def print_box(text: str, width: int = 70, char: str = "="):
    """Tulosta laatikkomuotoinen otsikko."""
    print("\n" + char * width)
    print(f"{text:^{width}}")
    print(char * width)


def display_weight_results(
    items: List[str],
    geometric_means: np.ndarray,
    weights: np.ndarray,
    title: str = "PAINOARVOT"
):
    """
    Näytä painoarvolaskennan tulokset.
    
    Args:
        items: Elementtien nimet
        geometric_means: Geometriset keskiarvot
        weights: Painoarvot
        title: Otsikko
    """
    print_box(title, char="─")
    
    print("\n📐 LASKENTA:")
    print("  1. Geometrinen keskiarvo: GMᵢ = (∏ aᵢⱼ)^(1/n)")
    print("  2. Normalisointi:         wᵢ = GMᵢ / Σ GMₖ")
    
    print("\n📊 TULOKSET:")
    print(f"\n{'Kohde':30} {'GM':>10} {'Painoarvo':>12} {'%':>8}")
    print("─" * 70)
    
    for i, item in enumerate(items):
        print(f"{item:30} {geometric_means[i]:>10.4f} {weights[i]:>12.4f} {weights[i]*100:>7.2f}%")
    
    print("─" * 70)
    print(f"{'SUMMA':30} {geometric_means.sum():>10.4f} {weights.sum():>12.4f} {weights.sum()*100:>7.2f}%")
    print("─" * 70)


def display_consistency_results(consistency: Dict):
    """
    Näytä johdonmukaisuuden tarkistuksen tulokset.
    
    Args:
        consistency: Johdonmukaisuuden tulokset
    """
    print_box("JOHDONMUKAISUUDEN TARKISTUS", char="─")
    
    print("\n📐 KAAVAT:")
    print("  λₘₐₓ = (1/n) × Σ [(A·w)ᵢ / wᵢ]")
    print("  CI = (λₘₐₓ - n) / (n - 1)")
    print("  CR = CI / RI")
    
    print("\n📊 TULOKSET:")
    print(f"  n (matriisin koko):          {consistency['n']}")
    print(f"  λ_max (suurin ominaisarvo):  {consistency['lambda_max']:.4f}")
    print(f"  CI (Consistency Index):      {consistency['CI']:.4f}")
    print(f"  RI (Random Index):           {consistency['RI']:.4f}")
    print(f"  CR (Consistency Ratio):      {consistency['CR']:.4f} ({consistency['CR']*100:.2f}%)")
    
    print("\n💡 TULKINTA:")
    if consistency['is_consistent']:
        print(f"  ✅ JOHDONMUKAINEN (CR < {consistency['threshold']*100:.0f}%)")
        print(f"     Vertailut ovat loogisia ja hyväksyttäviä.")
    else:
        print(f"  ❌ EI JOHDONMUKAINEN (CR ≥ {consistency['threshold']*100:.0f}%)")
        print(f"     Vertailuissa on ristiriitoja!")
        print(f"     SUOSITUS: Tarkista arvot ja harkitse uudelleenvertailua.")
    
    print("─" * 70)


def display_final_ranking(ranking: List[Dict], title: str = "LOPPUTULOKSET"):
    """
    Näytä lopullinen sijoituslista.
    
    Args:
        ranking: Sijoituslista
        title: Otsikko
    """
    print_box(title, char="═")
    
    print(f"\n{'Sij.':>5} {'Vaihtoehto':30} {'Pisteet':>12} {'%':>8}")
    print("═" * 70)
    
    for item in ranking:
        rank = item['rank']
        alt = item['alternative']
        score = item['score']
        pct = item['percentage']
        
        # Mitalit
        if rank == 1:
            medal = "🥇"
        elif rank == 2:
            medal = "🥈"
        elif rank == 3:
            medal = "🥉"
        else:
            medal = "  "
        
        print(f"{medal} {rank:2}. {alt:30} {score:>12.4f} {pct:>7.2f}%")
    
    print("═" * 70)
    print(f"\n🏆 VOITTAJA: {ranking[0]['alternative']}")
    print("═" * 70)