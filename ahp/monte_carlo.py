"""
AHP - Monte Carlo -simulointi
Epävarmuuden analyysi ja riskiarviointi

Luotu: 2025-11-23 20:35:10 UTC
Tekijä: artoxs
"""

import numpy as np
from typing import Dict, List, Tuple
import config
from scipy import stats


class MonteCarloSimulation:
    """
    Monte Carlo -simulointi AHP-tuloksille.
    
    Simuloi satunnaisvaihtelua painoarvoissa ja analysoi
    tulosten robustisuutta.
    """
    
    def __init__(
        self,
        criteria: List[str],
        alternatives: List[str],
        criteria_weights: np.ndarray,
        alternatives_weights: Dict[str, np.ndarray],
        n_simulations: int = config.MC_SIMULATIONS,
        variation: float = config.MC_VARIATION_COEFFICIENT,
        distribution: str = config.MC_DISTRIBUTION,
        random_seed: int = config.MC_RANDOM_SEED
    ):
        """
        Alusta Monte Carlo -simulointi.
        
        Args:
            criteria: Lista kriteereistä
            alternatives: Lista vaihtoehdoista
            criteria_weights: Kriteerien painoarvot
            alternatives_weights: Vaihtoehtojen painoarvot per kriteeri
            n_simulations: Simulaatioiden määrä
            variation: Variaatiokerroin (CV)
            distribution: Jakauma ('normal', 'lognormal', 'uniform')
            random_seed: Satunnaislukugeneraattorin siemen
        """
        self.criteria = criteria
        self.alternatives = alternatives
        self.criteria_weights = criteria_weights
        self.alternatives_weights = alternatives_weights
        self.n_simulations = n_simulations
        self.variation = variation
        self.distribution = distribution
        
        # Aseta siemen toistettavuutta varten
        np.random.seed(random_seed)
        
        # Tulokset
        self.results = None
        self.simulation_scores = None
        self.win_counts = None
        self.win_probabilities = None
        
    def _generate_varied_weights(self, weights: np.ndarray) -> np.ndarray:
        """
        Generoi satunnaisesti varioitu painoarvovektori.
        
        Args:
            weights: Alkuperäiset painoarvot
            
        Returns:
            Varioitu painoarvovektori (normalisoitu)
        """
        n = len(weights)
        varied = np.zeros(n)
        
        for i in range(n):
            mean = weights[i]
            std = mean * self.variation  # CV = std / mean
            
            if self.distribution == 'lognormal':
                # Log-normaalijakauma (positiivinen, oikealle vino)
                sigma = np.sqrt(np.log(1 + (std / mean) ** 2))
                mu = np.log(mean) - 0.5 * sigma ** 2
                varied[i] = np.random.lognormal(mu, sigma)
                
            elif self.distribution == 'normal':
                # Normaalijakauma (voi olla negatiivinen, rajataan)
                varied[i] = max(0.001, np.random.normal(mean, std))
                
            elif self.distribution == 'uniform':
                # Tasainen jakauma
                lower = mean * (1 - self.variation)
                upper = mean * (1 + self.variation)
                varied[i] = np.random.uniform(lower, upper)
            
            else:
                raise ValueError(f"Tuntematon jakauma: {self.distribution}")
        
        # Normalisointi (summa = 1)
        varied = varied / varied.sum()
        
        return varied
    
    def simulate(self) -> Dict:
        """
        Suorita Monte Carlo -simulointi.
        
        Returns:
            Sanakirja tuloksista
        """
        print(f"\n🎲 MONTE CARLO -SIMULOINTI")
        print("=" * 70)
        print(f"  Simulaatioita:  {self.n_simulations:,}")
        print(f"  Variaatio:      ±{self.variation * 100:.1f}%")
        print(f"  Jakauma:        {self.distribution}")
        print("=" * 70)
        
        n_alternatives = len(self.alternatives)
        n_criteria = len(self.criteria)
        
        # Tallenna kaikki simulaatioiden pisteet
        self.simulation_scores = np.zeros((self.n_simulations, n_alternatives))
        
        # Laske voittojen määrät
        self.win_counts = np.zeros(n_alternatives)
        
        # Suorita simulaatiot
        if config.MC_VERBOSE:
            print("\n🔄 Suoritetaan simulaatioita...", end='', flush=True)
        
        for sim in range(self.n_simulations):
            # Progressi
            if config.MC_VERBOSE and (sim + 1) % 1000 == 0:
                print(f"\r🔄 Suoritetaan simulaatioita... {sim + 1:,}/{self.n_simulations:,}", end='', flush=True)
            
            # Varioi kriteerien painoarvot
            varied_criteria_weights = self._generate_varied_weights(self.criteria_weights)
            
            # Varioi vaihtoehtojen painoarvot per kriteeri
            varied_alternatives_weights = {}
            for criterion in self.criteria:
                varied_alternatives_weights[criterion] = self._generate_varied_weights(
                    self.alternatives_weights[criterion]
                )
            
            # Laske lopulliset pisteet tälle simulaatiolle
            scores = np.zeros(n_alternatives)
            
            for crit_idx, criterion in enumerate(self.criteria):
                crit_weight = varied_criteria_weights[crit_idx]
                alt_weights = varied_alternatives_weights[criterion]
                scores += crit_weight * alt_weights
            
            # Tallenna pisteet
            self.simulation_scores[sim, :] = scores
            
            # Laske voittaja
            winner_idx = np.argmax(scores)
            self.win_counts[winner_idx] += 1
        
        if config.MC_VERBOSE:
            print(f"\r✅ Simulaatiot valmiit: {self.n_simulations:,}/{self.n_simulations:,}")
        
        # Laske tilastot
        self.win_probabilities = self.win_counts / self.n_simulations
        
        mean_scores = self.simulation_scores.mean(axis=0)
        std_scores = self.simulation_scores.std(axis=0)
        median_scores = np.median(self.simulation_scores, axis=0)
        
        # Luottamusvälit
        confidence_level = config.MC_CONFIDENCE_LEVEL
        alpha = 1 - confidence_level
        
        lower_percentile = (alpha / 2) * 100
        upper_percentile = (1 - alpha / 2) * 100
        
        ci_lower = np.percentile(self.simulation_scores, lower_percentile, axis=0)
        ci_upper = np.percentile(self.simulation_scores, upper_percentile, axis=0)
        
        # Rakenna tulokset
        self.results = {
            'alternatives': self.alternatives,
            'n_simulations': self.n_simulations,
            'variation': self.variation,
            'distribution': self.distribution,
            'win_counts': self.win_counts,
            'win_probabilities': self.win_probabilities,
            'mean_scores': mean_scores,
            'std_scores': std_scores,
            'median_scores': median_scores,
            'confidence_level': confidence_level,
            'ci_lower': ci_lower,
            'ci_upper': ci_upper,
            'all_scores': self.simulation_scores
        }
        
        return self.results
    
    def get_summary(self) -> str:
        """
        Palauta yhteenveto tekstinä.
        
        Returns:
            Yhteenvetoteksti
        """
        if self.results is None:
            return "Monte Carlo -simulointi ei ole vielä suoritettu."
        
        summary = []
        summary.append("\n" + "=" * 70)
        summary.append("🎲 MONTE CARLO -SIMULOINNIN TULOKSET")
        summary.append("=" * 70)
        
        summary.append(f"\n📊 PARAMETRIT:")
        summary.append(f"  Simulaatioita:   {self.results['n_simulations']:,}")
        summary.append(f"  Variaatio:       ±{self.results['variation'] * 100:.1f}%")
        summary.append(f"  Jakauma:         {self.results['distribution']}")
        summary.append(f"  Luottamusväli:   {self.results['confidence_level'] * 100:.0f}%")
        
        summary.append(f"\n🏆 VOITTOTODENNÄKÖISYYDET:")
        
        # Järjestä voittotodennäköisyyden mukaan
        sorted_indices = np.argsort(self.results['win_probabilities'])[::-1]
        
        for rank, idx in enumerate(sorted_indices, 1):
            alt = self.results['alternatives'][idx]
            prob = self.results['win_probabilities'][idx]
            wins = self.results['win_counts'][idx]
            
            medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else "  "
            
            summary.append(f"{medal} {rank}. {alt:30} {prob * 100:>6.2f}% ({wins:>8,.0f} voittoa)")
        
        summary.append(f"\n📈 TILASTOT (pisteet):")
        summary.append(f"\n{'Vaihtoehto':30} {'Keskiarvo':>12} {'Mediaani':>12} {'Std':>10} {self.results['confidence_level']*100:.0f}% CI")
        summary.append("─" * 70)
        
        for idx, alt in enumerate(self.results['alternatives']):
            mean = self.results['mean_scores'][idx]
            median = self.results['median_scores'][idx]
            std = self.results['std_scores'][idx]
            ci_l = self.results['ci_lower'][idx]
            ci_u = self.results['ci_upper'][idx]
            
            summary.append(
                f"{alt:30} {mean:>12.4f} {median:>12.4f} {std:>10.4f} "
                f"[{ci_l:.4f}, {ci_u:.4f}]"
            )
        
        summary.append("=" * 70)
        
        return "\n".join(summary)
    
    def plot_results(self, save_path: str = None):
        """
        Visualisoi Monte Carlo -tulokset.
        
        Args:
            save_path: Tallennuspolku (None = näytä vain)
        """
        if self.results is None:
            print("❌ Suorita ensin simulate()")
            return
        
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
        except ImportError:
            print("⚠️  matplotlib/seaborn puuttuu. Asenna: pip install matplotlib seaborn")
            return
        
        sns.set_style("whitegrid")
        
        # Luo kuva
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Monte Carlo -simuloinnin tulokset', fontsize=16, fontweight='bold')
        
        # 1. Histogrammit
        ax1 = axes[0, 0]
        for idx, alt in enumerate(self.alternatives):
            ax1.hist(
                self.simulation_scores[:, idx],
                bins=50,
                alpha=0.6,
                label=alt,
                edgecolor='black'
            )
        ax1.set_xlabel('Pisteet', fontsize=11)
        ax1.set_ylabel('Frekvenssi', fontsize=11)
        ax1.set_title('Pisteiden jakaumat', fontsize=12, fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # 2. Box plot
        ax2 = axes[0, 1]
        box_data = [self.simulation_scores[:, i] for i in range(len(self.alternatives))]
        bp = ax2.boxplot(box_data, labels=self.alternatives, patch_artist=True)
        
        for patch, color in zip(bp['boxes'], plt.cm.Set3.colors):
            patch.set_facecolor(color)
        
        ax2.set_ylabel('Pisteet', fontsize=11)
        ax2.set_title('Pisteiden vaihteluvälit', fontsize=12, fontweight='bold')
        ax2.grid(True, alpha=0.3, axis='y')
        plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # 3. Voittotodennäköisyydet
        ax3 = axes[1, 0]
        colors = plt.cm.Set3.colors[:len(self.alternatives)]
        bars = ax3.bar(self.alternatives, self.win_probabilities * 100, color=colors, edgecolor='black')
        ax3.set_ylabel('Todennäköisyys (%)', fontsize=11)
        ax3.set_title('Voittotodennäköisyydet', fontsize=12, fontweight='bold')
        ax3.grid(True, alpha=0.3, axis='y')
        plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # Lisää prosentit palkkeihin
        for bar in bars:
            height = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}%',
                    ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        # 4. Luottamusvälit
        ax4 = axes[1, 1]
        x_pos = np.arange(len(self.alternatives))
        means = self.results['mean_scores']
        ci_lower = self.results['ci_lower']
        ci_upper = self.results['ci_upper']
        errors = np.array([means - ci_lower, ci_upper - means])
        
        ax4.errorbar(x_pos, means, yerr=errors, fmt='o', capsize=5, capthick=2,
                     markersize=8, linewidth=2, color='darkblue')
        ax4.set_xticks(x_pos)
        ax4.set_xticklabels(self.alternatives)
        ax4.set_ylabel('Pisteet', fontsize=11)
        ax4.set_title(f'{self.results["confidence_level"]*100:.0f}% luottamusvälit', 
                      fontsize=12, fontweight='bold')
        ax4.grid(True, alpha=0.3)
        plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=config.MC_PLOTS_DPI, bbox_inches='tight')
            print(f"✅ Kuva tallennettu: {save_path}")
        
        if not config.MC_SAVE_PLOTS or save_path is None:
            plt.show()
        
        plt.close()


def is_monte_carlo_available() -> bool:
    """
    Tarkista onko Monte Carlo -ominaisuus käytettävissä.
    
    Returns:
        True jos matplotlib ja scipy saatavilla
    """
    try:
        import matplotlib
        import scipy
        return True
    except ImportError:
        return False