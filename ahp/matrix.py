"""
AHP - Matriisioperaatiot
Päivitetty: 2025-11-23 20:08:19 UTC
"""

import numpy as np
from typing import List, Tuple


class PairwiseMatrix:
    """
    Parittaisvertailumatriisi (A).
    
    Ominaisuudet:
    - n×n neliömatriisi
    - Diagonaali: aᵢᵢ = 1
    - Symmetria: aⱼᵢ = 1/aᵢⱼ
    """
    
    def __init__(self, items: List[str], matrix: np.ndarray = None):
        """
        Alusta matriisi.
        
        Args:
            items: Lista vertailtavia kohteita
            matrix: Valmis matriisi (tai None → luo tyhjä)
        """
        self.items = items
        self.n = len(items)
        
        if matrix is not None:
            self.matrix = matrix
        else:
            self.matrix = np.eye(self.n)
        
    def calculate_weights(self) -> np.ndarray:
        """
        Laske painoarvot geometrisella keskiarvolla.
        
        Kaava:
            GMᵢ = (∏ⱼ₌₁ⁿ aᵢⱼ)^(1/n)
            wᵢ = GMᵢ / Σₖ GMₖ
        
        Returns:
            Painoarvovektori
        """
        geometric_means = np.zeros(self.n)
        
        for i in range(self.n):
            # Geometrinen keskiarvo = n:s juuri tulosta
            product = np.prod(self.matrix[i, :])
            geometric_means[i] = product ** (1 / self.n)
        
        # Normalisointi (summa = 1)
        weights = geometric_means / geometric_means.sum()
        
        return weights
    
    def get_geometric_means(self) -> np.ndarray:
        """
        Palauta pelkät geometriset keskiarvot (normalisoimatta).
        
        Returns:
            GM-vektori
        """
        geometric_means = np.zeros(self.n)
        
        for i in range(self.n):
            product = np.prod(self.matrix[i, :])
            geometric_means[i] = product ** (1 / self.n)
        
        return geometric_means