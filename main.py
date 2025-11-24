"""
AHP - Pääohjelma
Versio: 1.5.0 (Monte Carlo -simulointi lisätty)
Tekijä: artoxs
Päivitetty: 2025-11-23 20:35:10 UTC
"""


def main():
    """
    Pääohjelma - suorita AHP-analyysi.
    
    Versio 1.5.0: Monte Carlo -simulointi
    Päivitetty: 2025-11-23 20:35:10 UTC
    """
    # Importit
    import config
    import openpyxl
    from pathlib import Path
    
    from ahp.ui import (
        ask_criteria_with_comparisons,
        ask_alternatives_with_comparisons
    )
    from ahp.calculations import (
        calculate_criteria_results,
        calculate_alternatives_results,
        calculate_final_scores
    )
    from ahp.display import (
        print_box,
        display_weight_results,
        display_consistency_results,
        display_final_ranking
    )
    from ahp.excel_report import create_excel_report
    from ahp.monte_carlo import MonteCarloSimulation, is_monte_carlo_available
    from ahp.mc_excel import add_monte_carlo_sheet
    from pathlib import Path
    
    print("\n" + "═" * 70)
    print("ALOITETAAN AHP-ANALYYSI".center(70))
    print("═" * 70)
    
    # [... KAIKKI AIEMMAT VAIHEET 1-5 SÄILYVÄT SAMANA ...]
    # Kopioi vaiheet 1-5 edellisestä versiosta
    
    # ========================================
    # VAIHE 1: KRITEERIT - Kysely
    # ========================================
    print("\n📋 VAIHE 1: KRITEERIEN MÄÄRITTELY JA VERTAILUT")
    print("═" * 70)
    
    criteria, criteria_matrix = ask_criteria_with_comparisons()
    
    print(f"\n✅ Kriteerit syötetty: {len(criteria)} kpl")
    
    # VAIHE 2: KRITEERIT - Laskenta
    print("\n🔢 LASKETAAN KRITEERIEN PAINOARVOT...")
    
    criteria_results = calculate_criteria_results(criteria, criteria_matrix)
    
    display_weight_results(
        criteria_results['items'],
        criteria_results['geometric_means'],
        criteria_results['weights'],
        "KRITEERIEN PAINOARVOT"
    )
    
    display_consistency_results(criteria_results['consistency'])
    
    if not criteria_results['consistency']['is_consistent']:
        print("\n⚠️  HUOM: Kriteerien vertailut eivät ole johdonmukaisia!")
        response = input("    Jatketaanko silti? (k/e): ").strip().lower()
        if response != 'k':
            print("\n🔄 Analyysi keskeytetty.")
            return
    
    input("\n✅ Paina ENTER jatkaaksesi vaihtoehtoihin...")
    
    # VAIHE 3: VAIHTOEHDOT - Kysely
    print("\n📋 VAIHE 2: VAIHTOEHTOJEN MÄÄRITTELY JA VERTAILUT")
    print("═" * 70)
    
    alternatives, alternatives_matrices = ask_alternatives_with_comparisons(criteria)
    
    print(f"\n✅ Vaihtoehdot syötetty: {len(alternatives)} kpl")
    
    # VAIHE 4: VAIHTOEHDOT - Laskenta
    print("\n🔢 LASKETAAN VAIHTOEHTOJEN PAINOARVOT...")
    
    alternatives_results = calculate_alternatives_results(
        alternatives,
        criteria,
        alternatives_matrices
    )
    
    for criterion in criteria:
        result = alternatives_results[criterion]
        
        display_weight_results(
            result['items'],
            result['geometric_means'],
            result['weights'],
            f"VAIHTOEHDOT - {criterion}"
        )
        
        display_consistency_results(result['consistency'])
        
        if not result['consistency']['is_consistent']:
            print(f"\n⚠️  HUOM: '{criterion}' ei ole johdonmukainen!")
    
    input("\n✅ Paina ENTER jatkaaksesi lopputuloksiin...")
    
    # VAIHE 5: LOPPUTULOKSET
    print("\n🎯 LASKETAAN LOPULLISET PISTEET...")
    
    final_scores, ranking = calculate_final_scores(
        alternatives,
        criteria_results['weights'],
        alternatives_results
    )
    
    print_box("LOPULLISTEN PISTEIDEN LASKENTA", char="─")
    
    print("\n📐 KAAVA:")
    print("  Scoreᵢ = Σⱼ (w_kriteeri_j × w_vaihtoehto_ij)")
    
    print("\n📊 LASKENTA:")
    
    for alt_idx, alt in enumerate(alternatives):
        print(f"\n{alt}:")
        total = 0.0
        
        for crit_idx, criterion in enumerate(criteria):
            crit_weight = criteria_results['weights'][crit_idx]
            alt_weight = alternatives_results[criterion]['weights'][alt_idx]
            contribution = crit_weight * alt_weight
            total += contribution
            
            print(f"  {criterion:25} {crit_weight:.4f} × {alt_weight:.4f} = {contribution:.4f}")
        
        print(f"  {'─' * 60}")
        print(f"  {'YHTEENSÄ':25} {total:>37.4f}")
    
    display_final_ranking(ranking, "🏆 LOPPUTULOKSET 🏆")
    
    # ========================================
    # VAIHE 6: MONTE CARLO -SIMULOINTI (UUSI!)
    # ========================================
    print("\n" + "═" * 70)
    print("🎲 MONTE CARLO -SIMULOINTI")
    print("═" * 70)
    
    mc_results = None
    
    if is_monte_carlo_available():
        print("""
Monte Carlo -simulointi testaa tulosten robustisuutta simuloimalla
satunnaisvaihtelua painoarvoissa.

HYÖDYT:
  • Tulosten luotettavuuden arviointi
  • Voittotodennäköisyydet
  • Luottamusvälit
  • Riskianalyysi
""")
        
        response = input("Suoritetaanko Monte Carlo -simulointi? (k/e): ").strip().lower()
        
        if response == 'k':
            # Kysy parametrit
            print("\n📊 PARAMETRIT:")
            
            n_sim = input(f"  Simulaatioiden määrä [{config.MC_SIMULATIONS:,}]: ").strip()
            n_sim = int(n_sim) if n_sim else config.MC_SIMULATIONS
            
            var = input(f"  Variaatio % [{config.MC_VARIATION_COEFFICIENT * 100:.0f}]: ").strip()
            var = float(var) / 100 if var else config.MC_VARIATION_COEFFICIENT
            
            # Luo simulaatio
            mc = MonteCarloSimulation(
                criteria=criteria,
                alternatives=alternatives,
                criteria_weights=criteria_results['weights'],
                alternatives_weights={
                    crit: alternatives_results[crit]['weights']
                    for crit in criteria
                },
                n_simulations=n_sim,
                variation=var
            )
            
            # Suorita
            mc_results = mc.simulate()
            
            # Näytä tulokset
            print(mc.get_summary())
            
            # Visualisointi
            if config.MC_PLOT_HISTOGRAMS:
                plot_response = input("\nLuodaanko visualisoinnit? (k/e): ").strip().lower()
                
                if plot_response == 'k':
                    plot_path = "monte_carlo_plots.png"
                    mc.plot_results(save_path=plot_path)
    else:
        print("\n⚠️  Monte Carlo -simulointi ei käytettävissä.")
        print("    Asenna: pip install scipy matplotlib seaborn")
    
    # ========================================
    # VAIHE 7: EXCEL-RAPORTTI
    # ========================================
    print("\n" + "═" * 70)
    print("📄 EXCEL-RAPORTTI")
    print("═" * 70)
    
    response = input("\nLuodaanko Excel-raportti? (k/e): ").strip().lower()
    
    if response == 'k':
        default_filename = f"ahp_analyysi_{ranking[0]['alternative'][:20]}.xlsx"
        filename = input(f"\nTiedostonimi [{default_filename}]: ").strip()
        
        if not filename:
            filename = default_filename
        
        if not filename.endswith('.xlsx'):
            filename += '.xlsx'
        
        # Luo raportti
        create_excel_report(
            filename,
            criteria_results,
            alternatives_results,
            ranking
        )
        
        # Lisää Monte Carlo jos suoritettu
        if mc_results is not None:
            print("   Lisätään Monte Carlo -tulokset...")
            wb = openpyxl.load_workbook(filename)
            add_monte_carlo_sheet(wb, mc_results)
            wb.save(filename)
            print("   ✅ Monte Carlo -tulokset lisätty")
        
        print(f"\n✅ Raportti tallennettu: {Path(filename).absolute()}")
    
    # ========================================
    # YHTEENVETO
    # ========================================
    print("\n" + "═" * 70)
    print("✅ ANALYYSI VALMIS!")
    print("═" * 70)
    
    print(f"""
YHTEENVETO:
  • Kriteerejä:    {len(criteria)}
  • Vaihtoehtoja:  {len(alternatives)}
  • Voittaja:      {ranking[0]['alternative']} ({ranking[0]['percentage']:.2f}%)
""")
    
    if mc_results is not None:
        winner_idx = list(mc_results['alternatives']).index(ranking[0]['alternative'])
        win_prob = mc_results['win_probabilities'][winner_idx] * 100
        print(f"  • MC voittotod.: {win_prob:.2f}%")
    
    print(f"""
JOHDONMUKAISUUS:
  • Kriteerit:     CR = {criteria_results['consistency']['CR']:.4f} {'✅' if criteria_results['consistency']['is_consistent'] else '❌'}
""")
    
    for criterion in criteria:
        cr = alternatives_results[criterion]['consistency']['CR']
        ok = alternatives_results[criterion]['consistency']['is_consistent']
        print(f"  • {criterion:20} CR = {cr:.4f} {'✅' if ok else '❌'}")
    
    print(f"""
Kiitos käytöstä! 🙏
Versio: 1.5.0 (Monte Carlo)
Tekijä: artoxs
Päivitetty: 2025-11-23 20:35:10 UTC
""")


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("🚀 Käynnistetään AHP-ohjelma v1.5.0...")
    print("=" * 70)
    
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Ohjelma keskeytetty (Ctrl+C)")
        print("Näkemiin! 👋\n")
    except Exception as e:
        print(f"\n\n❌ VIRHE: {e}")
        import traceback
        traceback.print_exc()
        print("\nOhjelma päättyi virheeseen.\n")