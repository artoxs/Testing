@"
# 🎯 AHP Decision Support Tool v1.5.0

**Analytic Hierarchy Process** - Make better decisions with science

---

## 📖 What is AHP?

AHP (Analytic Hierarchy Process) is a structured decision-making method developed by Thomas L. Saaty (1980).

**Features:**
- ✅ Systematic alternative comparison
- ✅ Objective weight calculation
- ✅ Consistency checking
- ✅ Monte Carlo simulation
- ✅ Comprehensive Excel reports

---

## 🔧 Installation (Windows)

### Requirements:
- Python 3.8 or newer
- Windows 10/11

### Steps:

1. **Install Python** (if not installed):
   - Download: https://www.python.org/downloads/
   - ⚠️ Check "Add Python to PATH" during installation!

2. **Extract ZIP file**:
   \`\`\`
   Extract AHP-Decision-Tool-v1.5.0.zip to C:\AHP
   \`\`\`

3. **Install dependencies**:
   \`\`\`powershell
   cd C:\AHP\ahp-project
   pip install -r requirements.txt
   \`\`\`

---

## 🚀 Usage

### Run the program:
\`\`\`powershell
python main.py
\`\`\`

### Follow the steps:

1. **Define criteria** (e.g., Price, Quality, Safety)
2. **Compare criteria pairwise** (use scale 1-9)
3. **Define alternatives** (e.g., Car A, Car B, Car C)
4. **Compare alternatives** (per criterion)
5. **Review results**
6. **(Optional)** Run Monte Carlo simulation
7. **(Optional)** Create Excel report

---

## 📐 Saaty's Scale (1-9)

| Value | Meaning |
|-------|---------|
| 1 | Equal importance |
| 3 | Moderate importance |
| 5 | Strong importance |
| 7 | Very strong importance |
| 9 | Extreme importance |
| 2,4,6,8 | Intermediate values |
| 1/3, 1/5, 1/7, 1/9 | Reciprocal values |

**Tip:** You can also use negative values (-3, -5, etc.) for reciprocals.

---

## 📊 Example

**Goal:** Choose the best car

**Criteria:**
- Purchase price
- Operating costs
- Reliability

**Alternatives:**
- Gasoline car
- Hybrid car
- Electric car

**Output:**
- Criteria weights
- Alternative scores per criterion
- Final ranking
- Winner 🏆

**Monte Carlo:**
- Win probabilities
- Confidence intervals
- Robustness analysis

---

## 🛠️ Troubleshooting

| Error | Solution |
|-------|----------|
| \`python: command not found\` | Install Python and add to PATH |
| \`No module named 'numpy'\` | Run: \`pip install -r requirements.txt\` |
| \`ModuleNotFoundError: ahp\` | Navigate to: \`cd ahp-project\` |
| Monte Carlo doesn't work | Install: \`pip install scipy matplotlib seaborn\` |

---

## 📁 Project Structure

\`\`\`
ahp-project/
├── main.py              # Main program (run this!)
├── config.py            # Configuration
├── requirements.txt     # Dependencies
├── README.md            # Documentation
├── KAYTTOOHJE.txt       # Instructions (Finnish)
└── ahp/                 # AHP library
    ├── ui.py            # User interface
    ├── calculations.py  # Calculations
    ├── monte_carlo.py   # Monte Carlo
    └── ...
\`\`\`

---

## 📚 Scientific Background

**AHP Method:**
- Saaty, T. L. (1980). *The Analytic Hierarchy Process.* McGraw-Hill.
- Saaty, T. L. (2008). *Decision making with the analytic hierarchy process.* International Journal of Services Sciences, 1(1), 83-98.

**Monte Carlo Method:**
- Metropolis, N., & Ulam, S. (1949). *The Monte Carlo method.* Journal of the American Statistical Association, 44(247), 335-341.

---

## 💡 Tips

- ✅ Start small (2-3 criteria, 2-3 alternatives)
- ✅ Be consistent in comparisons
- ✅ Check CR value (must be < 0.10)
- ✅ Use Monte Carlo for uncertainty
- ✅ Save Excel report for documentation

---

## 📄 License

MIT License - Free to use and modify

---

## 👤 Author

**artoxs**  
Created: 2025-11-23  
Version: 1.5.0

---

**Happy decision making!** 🎯📊🚀
"@ | Out-File -FilePath ahp-project\README_ENGLISH.md -Encoding UTF8

# 🎯 AHP (Analytic Hierarchy Process) - Päätöksenteon tukityökalu

**Versio:** 1.0.0  
**Tekijä:** artoxs  
**Päivämäärä:** 2025-11-23  
**Luotu:** 2025-11-23 14:32:42 UTC

---

## 📖 Mikä on AHP?

**Analytic Hierarchy Process (AHP)** on Thomas L. Saatyn (1980) kehittämä päätöksenteon tukimenetelmä, joka:

- ✅ Jakaa monimutkaisen päätöksen hierarkiaksi
- ✅ Vertaa vaihtoehtoja pareittain
- ✅ Laskee objektiiviset painoarvot
- ✅ Tarkistaa arvioiden johdonmukaisuuden

---

## 🔤 KESKEISET SYMBOLIT

### **Symboli: A**

| Ominaisuus | Kuvaus |
|------------|--------|
| **Nimi** | Parittaisvertailumatriisi (Pairwise Comparison Matrix) |
| **Tyyppi** | n × n neliömatriisi |
| **Määritelmä** | Matriisi, joka sisältää kaikki elementtien väliset pareittaiset vertailut |
| **Merkintä** | **A** = [aᵢⱼ] |

**Matriisimuoto:**

```
     ⎡ a₁₁  a₁₂  a₁₃  ⋯  a₁ₙ ⎤
     ⎢ a₂₁  a₂₂  a₂₃  ⋯  a₂ₙ ⎥
A =  ⎢ a₃₁  a₃₂  a₃₃  ⋯  a₃ₙ ⎥
     ⎢  ⋮    ⋮    ⋮   ⋱   ⋮  ⎥
     ⎣ aₙ₁  aₙ₂  aₙ₃  ⋯  aₙₙ ⎦
```

**Matriisiominaisuudet:**

1. **Diagonaali:** aᵢᵢ = 1 (elementti on yhtä tärkeä kuin itse)
2. **Käänteissymmetria:** aⱼᵢ = 1/aᵢⱼ (käänteisarvo)
3. **Saatyn asteikko:** aᵢⱼ ∈ {1/9, 1/8, ..., 1, ..., 8, 9}

---

### **Symboli: aᵢⱼ**

| Ominaisuus | Kuvaus |
|------------|--------|
| **Nimi** | Parittaisvertailuarvo (Pairwise comparison value) |
| **Tyyppi** | Positiivinen reaaliluku |
| **Määritelmä** | Matriisin **A** alkio rivillä i, sarakkeessa j |
| **Merkitys** | **Kuinka paljon elementti i on tärkeämpi kuin elementti j** |

**Tulkinta:**

```
aᵢⱼ = 1   → Elementit i ja j ovat yhtä tärkeitä
aᵢⱼ > 1   → Elementti i on tärkeämpi kuin j
aᵢⱼ < 1   → Elementti j on tärkeämpi kuin i
```

**Esimerkkejä:**

- **a₁₂ = 3** → "Elementti 1 on **3 kertaa tärkeämpi** kuin elementti 2"
- **a₁₂ = 1/3** → "Elementti 2 on **3 kertaa tärkeämpi** kuin elementti 1"
- **a₁₂ = 1** → "Elementit 1 ja 2 ovat **yhtä tärkeitä**"

**Käänteissymmetria:**

```
Jos a₁₂ = 3, niin a₂₁ = 1/3
Jos a₁₂ = 5, niin a₂₁ = 1/5
Jos a₁₂ = 1, niin a₂₁ = 1
```

**Konkreettinen esimerkki (n=3):**

Vertaillaan kriteereitä: A (Hinta), B (Laatu), C (Saatavuus)

```
Vertailut:
  • Hinta vs Laatu:      Hinta 3× tärkeämpi     → a₁₂ = 3
  • Hinta vs Saatavuus:  Hinta 5× tärkeämpi     → a₁₃ = 5
  • Laatu vs Saatavuus:  Laatu 2× tärkeämpi     → a₂₃ = 2

Matriisi A:
        Hinta   Laatu   Saatavuus
    ⎡    1       3         5     ⎤
A = ⎢   1/3      1         2     ⎥
    ⎣   1/5     1/2        1     ⎦
```

---

## 🎓 AHP-prosessi

AHP perustuu viiteen vaiheeseen:

### 1️⃣ Hierarkian rakentaminen

```
        TAVOITE
           |
    ┌──────┼──────┐
    │      │      │
  KRIT1  KRIT2  KRIT3
    │      │      │
  ┌─┴─┐  ┌─┴─┐  ┌─┴─┐
 VAR1 VAR2 ...
```

### 2️⃣ Kriteerien väliset vertailut

**Tarkoitus:** Määrittää kriteerien suhteelliset tärkeydet.

**Kysymys:** *"Kumpi kriteeri on tärkeämpi tavoitteen saavuttamiseksi?"*

**Saatyn asteikko:**

| Arvo | Merkitys | Kuvaus |
|------|----------|--------|
| 1 | Yhtä tärkeä | Kaksi kriteeriä yhtä tärkeitä |
| 3 | Jonkin verran tärkeämpi | Kokemus suosii hieman |
| 5 | Selvästi tärkeämpi | Vahva suosinta |
| 7 | Paljon tärkeämpi | Erittäin vahva suosinta |
| 9 | Äärimmäisen tärkeämpi | Ylivoimainen tärkeys |
| 2,4,6,8 | Väliarvot | Kompromissit |
| 1/x | Käänteisarvot | Toinen elementti tärkeämpi |

**Esimerkki:**

Kriteerit: Hankintahinta (K₁), Käyttökustannukset (K₂), Luotettavuus (K₃), Jälleenmyyntiarvo (K₄)

| Vertailu | Vastaus | Arvo | Selitys |
|----------|---------|------|---------|
| K₂ vs K₁ | K₂ jonkin verran tärkeämpi | **3** | Pitkäaikaiset kulut tärkeämpiä |
| K₂ vs K₃ | K₂ hieman tärkeämpi | **2** | Molemmat tärkeitä |
| K₂ vs K₄ | K₂ paljon tärkeämpi | **5** | Käyttö > jälleenmyynti |
| K₁ vs K₃ | K₃ jonkin verran tärkeämpi | **1/3** | Luotettavuus tärkeämpi |
| K₁ vs K₄ | K₁ hieman tärkeämpi | **2** | Alkukustannus tärkeämpi |
| K₃ vs K₄ | K₃ selvästi tärkeämpi | **5** | Luotettavuus paljon tärkeämpi |

**Matriisi A (kriteerit):**

```
              K₁    K₂    K₃    K₄
         ⎡    1    1/3   1/3    2   ⎤
         ⎢    3     1    1/2    5   ⎥
A_krit = ⎢    3     2     1     5   ⎥
         ⎣   1/2   1/5   1/5    1   ⎦
```

**Tulokset:**
- Käyttökustannukset (K₂): **43.2%** ← Tärkein
- Luotettavuus (K₃): **28.5%**
- Hankintahinta (K₁): **19.8%**
- Jälleenmyyntiarvo (K₄): **8.5%** ← Vähiten tärkeä

---

### 3️⃣ Vaihtoehtojen väliset vertailut (useita matriiseja, yksi per kriteeri)

**Tarkoitus:** Määrittää vaihtoehtojen suhteelliset suoriutumiset kullakin kriteerillä.

**Tärkeää:**
- Tehdään **erikseen jokaiselle kriteerille**
- Jos on 4 kriteeriä → 4 erillistä matriisia A
- Kysymys muuttuu kriteerin mukaan

**Kysymys:** *"Kumpi vaihtoehto on parempi **tämän kriteerin** suhteen?"*

---

#### **3.1 Matriisi A (Hankintahinta)**

**Kysymys:** *"Kumpi vaihtoehto on parempi hankintahinnan suhteen?"* (Halvin = paras)

Vaihtoehdot: Polttomoottori (V₁), Hybridi (V₂), Sähköauto (V₃)

| Vertailu | Vastaus | Arvo | Perustelut |
|----------|---------|------|------------|
| V₁ vs V₂ | V₁ selvästi parempi | **5** | Polttomoottori ~25k, Hybridi ~35k |
| V₁ vs V₃ | V₁ paljon parempi | **7** | Polttomoottori ~25k, Sähkö ~40k |
| V₂ vs V₃ | V₂ jonkin verran parempi | **3** | Hybridi ~35k, Sähkö ~40k |

**Matriisi A₁ (Hankintahinta):**

```
              V₁    V₂    V₃
         ⎡    1     5     7   ⎤
A₁ =     ⎢   1/5    1     3   ⎥
         ⎣   1/7   1/3    1   ⎦
```

**Painoarvot:**
- Polttomoottori: **68.7%** ← Paras (halvin)
- Hybridi: **22.1%**
- Sähköauto: **9.2%** ← Huonoin (kallein)

---

#### **3.2 Matriisi A (Käyttökustannukset)**

**Kysymys:** *"Kumpi vaihtoehto on parempi käyttökustannusten suhteen?"* (Edullisin = paras)

| Vertailu | Vastaus | Arvo | Perustelut |
|----------|---------|------|------------|
| V₃ vs V₁ | V₃ äärimmäisen parempi | **9** | Sähkö ~2€/100km, Poltto ~10€/100km |
| V₃ vs V₂ | V₃ selvästi parempi | **5** | Sähkö ~2€/100km, Hybridi ~4€/100km |
| V₂ vs V₁ | V₂ paljon parempi | **7** | Hybridi ~4€/100km, Poltto ~10€/100km |

**Matriisi A₂ (Käyttökustannukset):**

```
                V₁    V₂    V₃
          ⎡    1    1/7   1/9  ⎤
A₂ =      ⎢    7     1    1/5  ⎥
          ⎣    9     5     1   ⎦
```

**Painoarvot:**
- Sähköauto: **71.4%** ← Paras (halvin käyttää)
- Hybridi: **21.3%**
- Polttomoottori: **7.3%** ← Huonoin (kallein käyttää)

---

#### **3.3 Matriisi A (Luotettavuus)**

**Kysymys:** *"Kumpi vaihtoehto on luotettavampi?"*

| Vertailu | Vastaus | Arvo | Perustelut |
|----------|---------|------|------------|
| V₁ vs V₂ | V₁ jonkin verran parempi | **3** | Yksinkertaisempi tekniikka |
| V₁ vs V₃ | V₁ selvästi parempi | **5** | Pitkä kokemus |
| V₂ vs V₃ | V₂ hieman parempi | **2** | Vähemmän akusta riippuvainen |

**Matriisi A₃ (Luotettavuus):**

```
                 V₁    V₂    V₃
           ⎡    1     3     5   ⎤
A₃ =       ⎢   1/3    1     2   ⎥
           ⎣   1/5   1/2    1   ⎦
```

**Painoarvot:**
- Polttomoottori: **63.7%** ← Paras
- Hybridi: **25.8%**
- Sähköauto: **10.5%** ← Huonoin

---

#### **3.4 Matriisi A (Jälleenmyyntiarvo)**

**Kysymys:** *"Kummalla on parempi jälleenmyyntiarvo?"*

| Vertailu | Vastaus | Arvo | Perustelut |
|----------|---------|------|------------|
| V₂ vs V₁ | V₂ selvästi parempi | **5** | Kysyntä kasvaa |
| V₂ vs V₃ | V₂ jonkin verran parempi | **3** | Monipuolisuus |
| V₃ vs V₁ | V₃ jonkin verran parempi | **3** | Tulevaisuuden arvo |

**Matriisi A₄ (Jälleenmyyntiarvo):**

```
                  V₁    V₂    V₃
            ⎡    1    1/5   1/3  ⎤
A₄ =        ⎢    5     1     3   ⎥
            ⎣    3    1/3    1   ⎦
```

**Painoarvot:**
- Hybridi: **64.9%** ← Paras
- Sähköauto: **23.7%**
- Polttomoottori: **11.4%** ← Huonoin

---

### 4️⃣ Painoarvojen laskenta

Käytetään **geometrista keskiarvoa** ja **normalisointia**:

```
1. Geometrinen keskiarvo jokaiselle riville:
   GMᵢ = (∏ⱼ₌₁ⁿ aᵢⱼ)^(1/n) = ⁿ√(aᵢ₁ · aᵢ₂ · ... · aᵢₙ)

2. Normalisointi (painoarvot):
   wᵢ = GMᵢ / Σₖ₌₁ⁿ GMₖ

3. Summa:
   Σᵢ₌₁ⁿ wᵢ = 1
```

**Esimerkki:**

```
Matriisi A (rivi 1):  [1, 3, 5]

GM₁ = (1 × 3 × 5)^(1/3) = 15^(1/3) ≈ 2.466

Jos GM₂ = 1.000 ja GM₃ = 0.447:
  Σ GM = 2.466 + 1.000 + 0.447 = 3.913

Painoarvot:
  w₁ = 2.466 / 3.913 ≈ 0.630 (63.0%)
  w₂ = 1.000 / 3.913 ≈ 0.255 (25.5%)
  w₃ = 0.447 / 3.913 ≈ 0.114 (11.4%)
```

---

### 5️⃣ Johdonmukaisuuden tarkistus

```
1. Suurin ominaisarvo:
   λₘₐₓ = (1/n) × Σᵢ₌₁ⁿ [(A·w)ᵢ / wᵢ]

2. Consistency Index:
   CI = (λₘₐₓ - n) / (n - 1)

3. Consistency Ratio:
   CR = CI / RI

4. Hyväksyttävyys:
   CR < 0.10  → ✅ Johdonmukainen
   CR ≥ 0.10  → ❌ Ei johdonmukainen
```

**Random Index (RI) taulukko:**

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|-----|
| RI | 0.00 | 0.00 | 0.58 | 0.90 | 1.12 | 1.24 | 1.32 | 1.41 | 1.45 | 1.49 |

---

### 6️⃣ Lopullinen pisteytys

```
Vaihtoehdon i lopullinen pistemäärä:

Scoreᵢ = Σⱼ₌₁ᵐ (wᶜⱼ · wᴬᵢⱼ)

missä:
  wᶜⱼ  = Kriteerin j painoarvo
  wᴬᵢⱼ = Vaihtoehdon i painoarvo kriteerin j suhteen
  m    = Kriteerien määrä
```

**Esimerkkilaskelma (Hybridi):**

| Kriteeri | w_C | w_A | Tulo |
|----------|-----|-----|------|
| Hankintahinta | 0.198 | 0.221 | 0.044 |
| Käyttökustannukset | 0.432 | 0.213 | 0.092 |
| Luotettavuus | 0.285 | 0.258 | 0.074 |
| Jälleenmyyntiarvo | 0.085 | 0.649 | 0.055 |
| **YHTEENSÄ** | 1.000 | - | **0.265** |

---

## 🚀 Käyttö

### Perusesimerkki:

```python
from ahp import AHPAnalysis

# Luo analyysi
ahp = AHPAnalysis(
    criteria=['Hinta', 'Laatu', 'Saatavuus'],
    alternatives=['Tuote A', 'Tuote B', 'Tuote C']
)

# Aseta kriteerien vertailut
ahp.set_criteria_comparison('Hinta', 'Laatu', 3)
ahp.set_criteria_comparison('Hinta', 'Saatavuus', 5)
ahp.set_criteria_comparison('Laatu', 'Saatavuus', 2)

# Aseta vaihtoehtojen vertailut per kriteeri
ahp.set_alternative_comparison('Hinta', 'Tuote A', 'Tuote B', 2)
ahp.set_alternative_comparison('Hinta', 'Tuote A', 'Tuote C', 5)
ahp.set_alternative_comparison('Hinta', 'Tuote B', 'Tuote C', 3)

# Laske tulokset
results = ahp.calculate()

# Näytä tulokset
print("🏆 Voittaja:", results['ranking'][0]['alternative'])
print("📊 Pisteet:", results['ranking'][0]['score'])
```

---

## 📐 Täydellinen matemaattinen notaatio

| Symboli | Nimi | Määritelmä | Esimerkki |
|---------|------|------------|-----------|
| **A** | Parittaisvertailumatriisi | n×n matriisi | A = [aᵢⱼ] |
| **aᵢⱼ** | Vertailuarvo | Elementti i vs j | a₁₂ = 3 |
| **n** | Matriisin koko | Elementtien määrä | n = 4 |
| **GMᵢ** | Geometrinen keskiarvo | Rivin i GM | GM₁ = 2.466 |
| **wᵢ** | Painoarvo | Normalisoitu | w₁ = 0.630 |
| **w** | Painoarvovektori | [w₁, ..., wₙ] | [0.63, 0.26, 0.11] |
| **λₘₐₓ** | Lambda max | Suurin ominaisarvo | λₘₐₓ = 4.05 |
| **CI** | Consistency Index | Johdonmukaisuusindeksi | CI = 0.017 |
| **RI** | Random Index | Satunnaisindeksi | RI = 0.90 |
| **CR** | Consistency Ratio | Johdonmukaisuussuhde | CR = 0.019 |

---

## 🧪 Testit

```powershell
pytest tests/ -v
```

---

## 📚 Lähteet

- **Saaty, T. L. (1980).** *The Analytic Hierarchy Process.* McGraw-Hill.
- **Saaty, T. L. (2008).** *Decision making with the analytic hierarchy process.* Int. J. Services Sciences, 1(1), 83-98.

---

## 👤 Tekijä

**artoxs**  
Luotu: 2025-11-23 14:32:42 UTC  
Versio: 1.0.0

---

## 📄 Lisenssi

MIT License
# Testing
