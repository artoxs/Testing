"""
AHP - Laskentafunktiot
Painoarvojen laskenta ja tulosten yhdistäminen

Luotu: 2025-11-23 20:08:19 UTC
Tekijä: artoxs
"""

import numpy as np
from typing import List, Dict, Tuple
from .matrix import PairwiseMatrix
from .consistency import check_consistency


def calculate_criteria_results(
    criteria: List[str],
    criteria_matrix: np.ndarray
) -> Dict:
    """
    Laske kriteerien painoarvot ja johdonmukaisuus.
    
    Args:
        criteria: Lista kriteereistä
        criteria_matrix: Kriteerien vertailumatriisi
        
    Returns:
        Sanakirja tuloksista
    """
    # Luo PairwiseMatrix-objekti
    pm = PairwiseMatrix(criteria, criteria_matrix)
    
    # Laske painoarvot
    weights = pm.calculate_weights()
    
    # Laske geometriset keskiarvot (debuggausta varten)
    gm = pm.get_geometric_means()
    
    # Tarkista johdonmukaisuus
    consistency = check_consistency(criteria_matrix, weights)
    
    return {
        'items': criteria,
        'matrix': criteria_matrix,
        'geometric_means': gm,
        'weights': weights,
        'consistency': consistency
    }


def calculate_alternatives_results(
    alternatives: List[str],
    criteria: List[str],
    alternatives_matrices: Dict[str, np.ndarray]
) -> Dict:
    """
    Laske vaihtoehtojen painoarvot per kriteeri ja johdonmukaisuus.
    
    Args:
        alternatives: Lista vaihtoehdoista
        criteria: Lista kriteereistä
        alternatives_matrices: Sanakirja matriiseista per kriteeri
        
    Returns:
        Sanakirja tuloksista per kriteeri
    """
    results = {}
    
    for criterion in criteria:
        matrix = alternatives_matrices[criterion]
        
        # Luo PairwiseMatrix-objekti
        pm = PairwiseMatrix(alternatives, matrix)
        
        # Laske painoarvot
        weights = pm.calculate_weights()
        
        # Laske geometriset keskiarvot
        gm = pm.get_geometric_means()
        
        # Tarkista johdonmukaisuus
        consistency = check_consistency(matrix, weights)
        
        results[criterion] = {
            'items': alternatives,
            'matrix': matrix,
            'geometric_means': gm,
            'weights': weights,
            'consistency': consistency
        }
    
    return results


def calculate_final_scores(
    alternatives: List[str],
    criteria_weights: np.ndarray,
    alternatives_results: Dict
) -> Tuple[np.ndarray, List[Dict]]:
    """
    Laske lopulliset pisteet vaihtoehdoille.
    
    Kaava:
        Scoreᵢ = Σⱼ (wᶜⱼ · wᴬᵢⱼ)
    
    Args:
        alternatives: Lista vaihtoehdoista
        criteria_weights: Kriteerien painoarvot
        alternatives_results: Vaihtoehtojen tulokset per kriteeri
        
    Returns:
        (final_scores, ranking)
    """
    n_alternatives = len(alternatives)
    final_scores = np.zeros(n_alternatives)
    
    # Laske painotettu summa
    for criterion_idx, criterion in enumerate(alternatives_results.keys()):
        criterion_weight = criteria_weights[criterion_idx]
        alt_weights = alternatives_results[criterion]['weights']
        
        final_scores += criterion_weight * alt_weights
    
    # Luo sijoituslista
    sorted_indices = np.argsort(final_scores)[::-1]
    
    ranking = []
    for rank, idx in enumerate(sorted_indices, start=1):
        ranking.append({
            'rank': rank,
            'alternative': alternatives[idx],
            'score': float(final_scores[idx]),
            'percentage': float(final_scores[idx] * 100)
        })
    
    return final_scores, ranking