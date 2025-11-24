"""
AHP - Konfiguraatiotiedosto
Monte Carlo -simuloinnin asetukset

Päivitetty: 2025-11-23 20:35:10 UTC
Tekijä: artoxs
"""

# ============================================================
# MONTE CARLO -SIMULOINTI
# ============================================================

# Simulaatioiden määrä
MC_SIMULATIONS = 10000  # Oletus: 10,000 simulaatiota

# Satunnaisgeneraattorin siemen (toistettavuus)
MC_RANDOM_SEED = 42

# Variaatiokerroin (CV = coefficient of variation)
# Kuinka paljon painoarvot voivat vaihdella (std / mean)
MC_VARIATION_COEFFICIENT = 0.10  # 10% vaihtelu oletuksena

# Luottamusvälin taso
MC_CONFIDENCE_LEVEL = 0.95  # 95% luottamusväli

# Jakauma (käytettävä satunnaisvaihteluun)
MC_DISTRIBUTION = 'lognormal'  # Vaihtoehdot: 'normal', 'lognormal', 'uniform'

# Visualisointi
MC_PLOT_HISTOGRAMS = True
MC_PLOT_SENSITIVITY = True
MC_SAVE_PLOTS = True
MC_PLOTS_DPI = 150

# Tulostus
MC_VERBOSE = True
MC_SAVE_RESULTS = True
MC_RESULTS_PATH = 'monte_carlo_results.xlsx'

# ============================================================
# HERKKYYSANALYYSI
# ============================================================

# Parametrien vaihteluväli (± prosenttia)
SENSITIVITY_RANGE = 0.20  # ±20%

# Askellus
SENSITIVITY_STEPS = 10  # 10 askelta per suunta

# ============================================================
# TULOSTUSTEN MUOTOILU
# ============================================================

# Desimaalien määrä
DECIMAL_PLACES = 4

# Prosenttien muotoilu
PERCENT_DECIMALS = 2

# ============================================================
# YLEISET ASETUKSET
# ============================================================

# Ohjelman nimi ja versio
APP_NAME = "AHP Decision Support Tool"
APP_VERSION = "1.5.0"
APP_AUTHOR = "artoxs"