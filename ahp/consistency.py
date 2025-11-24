"""
AHP - Johdonmukaisuuden tarkistus
Päivitetty: 2025-11-23 20:08:19 UTC
"""

import numpy as np
from typing import Dict


# Random Index taulukko (Saaty 1980)
RI_TABLE = {
    1: 0.00,
    2: 0.00,
    3: 0.58,
    4: 0.90,
    5: 1.12,
    6: 1.24,
    7: 1.32,
    8: 1.41,
    9: 1.45,
    10: 1.49
}


def get_random_index(n: int) -> float:
    """
    Palauta Random Index (RI) matriisin koolle n.
    
    Args:
        n: Matriisin koko
        
    Returns:
        RI-arvo
    """
    return RI_TABLE.get(n, 1.49)


def calculate_lambda_max(matrix: np.ndarray, weights: np.ndarray) -> float:
    """
    Laske suurin ominaisarvo (λ_max).
    
    Kaava:
        λₘₐₓ = (1/n) × Σᵢ [(A·w)ᵢ / wᵢ]
    
    Args:
        matrix: Parittaisvertailumatriisi
        weights: Painoarvovektori
        
    Returns:
        Lambda max
    """
    n = len(weights)
    
    # Matriisitulo A·w
    weighted_sum = matrix @ weights
    
    # Jaa jokaisella painoarvolla
    lambda_values = weighted_sum / weights
    
    # Keskiarvo
    lambda_max = lambda_values.mean()
    
    return lambda_max


def calculate_consistency_index(lambda_max: float, n: int) -> float:
    """
    Laske Consistency Index (CI).
    
    Kaava:
        CI = (λₘₐₓ - n) / (n - 1)
    
    Args:
        lambda_max: Suurin ominaisarvo
        n: Matriisin koko
        
    Returns:
        CI-arvo
    """
    if n <= 1:
        return 0.0
    
    ci = (lambda_max - n) / (n - 1)
    return ci


def calculate_consistency_ratio(ci: float, n: int) -> float:
    """
    Laske Consistency Ratio (CR).
    
    Kaava:
        CR = CI / RI
    
    Args:
        ci: Consistency Index
        n: Matriisin koko
        
    Returns:
        CR-arvo
    """
    ri = get_random_index(n)
    
    if ri == 0:
        return 0.0
    
    cr = ci / ri
    return cr


def is_consistent(cr: float, threshold: float = 0.10) -> bool:
    """
    Tarkista onko matriisi johdonmukainen.
    
    Args:
        cr: Consistency Ratio
        threshold: Raja-arvo (oletus 0.10 = 10%)
        
    Returns:
        True jos johdonmukainen
    """
    return cr < threshold


def check_consistency(matrix: np.ndarray, weights: np.ndarray) -> Dict:
    """
    Suorita täydellinen johdonmukaisuuden tarkistus.
    
    Args:
        matrix: Parittaisvertailumatriisi
        weights: Painoarvovektori
        
    Returns:
        Sanakirja tuloksista
    """
    n = len(weights)
    lambda_max = calculate_lambda_max(matrix, weights)
    ci = calculate_consistency_index(lambda_max, n)
    ri = get_random_index(n)
    cr = calculate_consistency_ratio(ci, n)
    consistent = is_consistent(cr)
    
    return {
        'n': n,
        'lambda_max': lambda_max,
        'CI': ci,
        'RI': ri,
        'CR': cr,
        'is_consistent': consistent,
        'threshold': 0.10
    }