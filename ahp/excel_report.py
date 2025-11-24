"""
AHP - Excel-raportin luonti
Luotu: 2025-11-23 20:25:35 UTC
Tekijä: artoxs
"""

import numpy as np
import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
from datetime import datetime
from pathlib import Path
from typing import List, Dict


# ============================================================
# TYYLIT
# ============================================================

def get_styles():
    """Palauta Excel-tyylit."""
    return {
        'title_fill': PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid"),
        'title_font': Font(bold=True, color="FFFFFF", size=14),
        'header_fill': PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid"),
        'header_font': Font(bold=True, color="FFFFFF", size=12),
        'subheader_fill': PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid"),
        'subheader_font': Font(bold=True, size=10),
        'result_fill': PatternFill(start_color="C6E0B4", end_color="C6E0B4", fill_type="solid"),
        'result_font': Font(bold=True, size=11),
        'warning_fill': PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid"),
        'warning_font': Font(bold=True, color="9C0006"),
        'formula_fill': PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid"),
        'winner_fill': PatternFill(start_color="FFD966", end_color="FFD966", fill_type="solid"),
        'winner_font': Font(bold=True, size=12),
        'border_thin': Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
    }


# ============================================================
# YHTEENVETO-VÄLILEHTI
# ============================================================

def create_summary_sheet(wb, ranking, criteria_results, alternatives_results):
    """
    Luo yhteenveto-välilehti.
    
    Args:
        wb: Workbook
        ranking: Sijoituslista
        criteria_results: Kriteerien tulokset
        alternatives_results: Vaihtoehtojen tulokset
    """
    ws = wb.create_sheet("1_Yhteenveto", 0)
    styles = get_styles()
    
    row = 1
    
    # Otsikko
    ws[f'A{row}'] = "AHP ANALYYSI - YHTEENVETO"
    ws[f'A{row}'].font = styles['title_font']
    ws[f'A{row}'].fill = styles['title_fill']
    ws.merge_cells(f'A{row}:E{row}')
    ws.row_dimensions[row].height = 25
    
    row += 1
    ws[f'A{row}'] = f"Luotu: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC"
    ws[f'A{row}'].font = Font(italic=True, size=9)
    ws.merge_cells(f'A{row}:E{row}')
    
    row += 1
    ws[f'A{row}'] = "Käyttäjä: artoxs"
    ws[f'A{row}'].font = Font(italic=True, size=9)
    ws.merge_cells(f'A{row}:E{row}')
    
    row += 3
    
    # LOPPUTULOKSET
    ws[f'A{row}'] = "🏆 LOPPUTULOKSET"
    ws[f'A{row}'].font = styles['header_font']
    ws[f'A{row}'].fill = styles['header_fill']
    ws.merge_cells(f'A{row}:E{row}')
    ws.row_dimensions[row].height = 20
    
    row += 1
    headers = ['Sijoitus', 'Vaihtoehto', 'Pisteet', '%', 'Tila']
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=row, column=col_idx, value=header)
        cell.font = styles['subheader_font']
        cell.fill = styles['subheader_fill']
        cell.alignment = Alignment(horizontal='center')
    
    row += 1
    start_row = row
    
    for item in ranking:
        ws[f'A{row}'] = item['rank']
        ws[f'B{row}'] = item['alternative']
        ws[f'C{row}'] = item['score']
        ws[f'D{row}'] = item['percentage'] / 100
        
        if item['rank'] == 1:
            ws[f'E{row}'] = "🥇 VOITTAJA"
            for col in ['A', 'B', 'C', 'D', 'E']:
                ws[f'{col}{row}'].fill = styles['winner_fill']
                ws[f'{col}{row}'].font = styles['winner_font']
        elif item['rank'] == 2:
            ws[f'E{row}'] = "🥈"
        elif item['rank'] == 3:
            ws[f'E{row}'] = "🥉"
        
        ws[f'A{row}'].alignment = Alignment(horizontal='center')
        ws[f'C{row}'].number_format = '0.0000'
        ws[f'D{row}'].number_format = '0.00%'
        
        row += 1
    
    row += 2
    
    # KRITEERIEN PAINOARVOT
    ws[f'A{row}'] = "📋 KRITEERIEN PAINOARVOT"
    ws[f'A{row}'].font = styles['header_font']
    ws[f'A{row}'].fill = styles['header_fill']
    ws.merge_cells(f'A{row}:D{row}')
    ws.row_dimensions[row].height = 20
    
    row += 1
    headers = ['Kriteeri', 'Painoarvo', '%', 'Johdonmukaisuus']
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=row, column=col_idx, value=header)
        cell.font = styles['subheader_font']
        cell.fill = styles['subheader_fill']
        cell.alignment = Alignment(horizontal='center')
    
    row += 1
    for i, criterion in enumerate(criteria_results['items']):
        ws[f'A{row}'] = criterion
        ws[f'B{row}'] = criteria_results['weights'][i]
        ws[f'C{row}'] = criteria_results['weights'][i]
        ws[f'D{row}'] = f"CR = {criteria_results['consistency']['CR']:.4f}"
        
        ws[f'B{row}'].number_format = '0.0000'
        ws[f'C{row}'].number_format = '0.00%'
        
        row += 1
    
    # Leveydet
    ws.column_dimensions['A'].width = 25
    ws.column_dimensions['B'].width = 15
    ws.column_dimensions['C'].width = 12
    ws.column_dimensions['D'].width = 20
    ws.column_dimensions['E'].width = 15


# ============================================================
# KRITEERIT-VÄLILEHTI
# ============================================================

def create_criteria_sheet(wb, criteria_results):
    """
    Luo kriteerien välilehti.
    """
    ws = wb.create_sheet("2_Kriteerit")
    styles = get_styles()
    
    row = 1
    
    # Otsikko
    ws[f'A{row}'] = "KRITEERIEN ANALYYSI"
    ws[f'A{row}'].font = styles['title_font']
    ws[f'A{row}'].fill = styles['title_fill']
    ws.merge_cells(f'A{row}:D{row}')
    ws.row_dimensions[row].height = 25
    
    row += 3
    
    # Vertailumatriisi
    ws[f'A{row}'] = "PARITTAISVERTAILUMATRIISI (A)"
    ws[f'A{row}'].font = styles['header_font']
    ws[f'A{row}'].fill = styles['header_fill']
    ws.merge_cells(f'A{row}:D{row}')
    
    row += 1
    
    # Header-rivi
    ws[f'A{row}'] = ""
    for col_idx, criterion in enumerate(criteria_results['items'], 2):
        cell = ws.cell(row=row, column=col_idx, value=criterion)
        cell.font = styles['subheader_font']
        cell.fill = styles['subheader_fill']
        cell.alignment = Alignment(horizontal='center', wrap_text=True)
    
    row += 1
    
    # Matriisi
    matrix = criteria_results['matrix']
    for i, criterion in enumerate(criteria_results['items']):
        ws[f'A{row}'] = criterion
        ws[f'A{row}'].font = styles['subheader_font']
        ws[f'A{row}'].fill = styles['subheader_fill']
        
        for j in range(len(criteria_results['items'])):
            cell = ws.cell(row=row, column=j+2, value=matrix[i, j])
            cell.number_format = '0.00'
            cell.alignment = Alignment(horizontal='center')
            
            if i == j:
                cell.fill = styles['result_fill']
        
        row += 1
    
    row += 2
    
    # Painoarvot
    ws[f'A{row}'] = "PAINOARVOJEN LASKENTA"
    ws[f'A{row}'].font = styles['header_font']
    ws[f'A{row}'].fill = styles['header_fill']
    ws.merge_cells(f'A{row}:D{row}')
    
    row += 1
    headers = ['Kriteeri', 'Geom. keskiarvo', 'Painoarvo', '%']
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=row, column=col_idx, value=header)
        cell.font = styles['subheader_font']
        cell.fill = styles['subheader_fill']
    
    row += 1
    for i, criterion in enumerate(criteria_results['items']):
        ws[f'A{row}'] = criterion
        ws[f'B{row}'] = criteria_results['geometric_means'][i]
        ws[f'C{row}'] = criteria_results['weights'][i]
        ws[f'D{row}'] = criteria_results['weights'][i]
        
        ws[f'B{row}'].number_format = '0.0000'
        ws[f'C{row}'].number_format = '0.0000'
        ws[f'D{row}'].number_format = '0.00%'
        
        row += 1
    
    # Summa
    ws[f'A{row}'] = "SUMMA"
    ws[f'A{row}'].font = Font(bold=True)
    ws[f'B{row}'] = criteria_results['geometric_means'].sum()
    ws[f'C{row}'] = criteria_results['weights'].sum()
    ws[f'D{row}'] = criteria_results['weights'].sum()
    
    ws[f'B{row}'].number_format = '0.0000'
    ws[f'C{row}'].number_format = '0.0000'
    ws[f'D{row}'].number_format = '0.00%'
    ws[f'C{row}'].fill = styles['result_fill']
    
    row += 3
    
    # Johdonmukaisuus
    ws[f'A{row}'] = "JOHDONMUKAISUUDEN TARKISTUS"
    ws[f'A{row}'].font = styles['header_font']
    ws[f'A{row}'].fill = styles['header_fill']
    ws.merge_cells(f'A{row}:D{row}')
    
    row += 1
    consistency = criteria_results['consistency']
    
    metrics = [
        ('n (matriisin koko)', consistency['n'], '0'),
        ('λ_max (lambda max)', consistency['lambda_max'], '0.0000'),
        ('CI (Consistency Index)', consistency['CI'], '0.0000'),
        ('RI (Random Index)', consistency['RI'], '0.0000'),
        ('CR (Consistency Ratio)', consistency['CR'], '0.0000'),
    ]
    
    for label, value, fmt in metrics:
        ws[f'A{row}'] = label
        ws[f'B{row}'] = value
        ws[f'B{row}'].number_format = fmt
        row += 1
    
    row += 1
    ws[f'A{row}'] = "Tila:"
    ws[f'A{row}'].font = Font(bold=True)
    
    if consistency['is_consistent']:
        ws[f'B{row}'] = "✅ JOHDONMUKAINEN"
        ws[f'B{row}'].fill = styles['result_fill']
    else:
        ws[f'B{row}'] = "❌ EI JOHDONMUKAINEN"
        ws[f'B{row}'].fill = styles['warning_fill']
        ws[f'B{row}'].font = styles['warning_font']
    
    # Leveydet
    ws.column_dimensions['A'].width = 30
    ws.column_dimensions['B'].width = 18
    ws.column_dimensions['C'].width = 15
    ws.column_dimensions['D'].width = 12


# ============================================================
# VAIHTOEHDOT-VÄLILEHTI
# ============================================================

def create_alternatives_sheets(wb, alternatives_results):
    """
    Luo välilehdet vaihtoehdoille (yksi per kriteeri).
    """
    styles = get_styles()
    
    for sheet_idx, (criterion, result) in enumerate(alternatives_results.items(), 3):
        ws = wb.create_sheet(f"{sheet_idx}_{criterion[:20]}")
        
        row = 1
        
        # Otsikko
        ws[f'A{row}'] = f"VAIHTOEHDOT - {criterion}"
        ws[f'A{row}'].font = styles['title_font']
        ws[f'A{row}'].fill = styles['title_fill']
        ws.merge_cells(f'A{row}:D{row}')
        ws.row_dimensions[row].height = 25
        
        row += 3
        
        # Vertailumatriisi
        ws[f'A{row}'] = "PARITTAISVERTAILUMATRIISI (A)"
        ws[f'A{row}'].font = styles['header_font']
        ws[f'A{row}'].fill = styles['header_fill']
        ws.merge_cells(f'A{row}:D{row}')
        
        row += 1
        
        # Header
        ws[f'A{row}'] = ""
        for col_idx, alt in enumerate(result['items'], 2):
            cell = ws.cell(row=row, column=col_idx, value=alt)
            cell.font = styles['subheader_font']
            cell.fill = styles['subheader_fill']
            cell.alignment = Alignment(horizontal='center', wrap_text=True)
        
        row += 1
        
        # Matriisi
        matrix = result['matrix']
        for i, alt in enumerate(result['items']):
            ws[f'A{row}'] = alt
            ws[f'A{row}'].font = styles['subheader_font']
            ws[f'A{row}'].fill = styles['subheader_fill']
            
            for j in range(len(result['items'])):
                cell = ws.cell(row=row, column=j+2, value=matrix[i, j])
                cell.number_format = '0.00'
                cell.alignment = Alignment(horizontal='center')
                
                if i == j:
                    cell.fill = styles['result_fill']
            
            row += 1
        
        row += 2
        
        # Painoarvot
        ws[f'A{row}'] = "PAINOARVOJEN LASKENTA"
        ws[f'A{row}'].font = styles['header_font']
        ws[f'A{row}'].fill = styles['header_fill']
        ws.merge_cells(f'A{row}:D{row}')
        
        row += 1
        headers = ['Vaihtoehto', 'Geom. keskiarvo', 'Painoarvo', '%']
        for col_idx, header in enumerate(headers, 1):
            cell = ws.cell(row=row, column=col_idx, value=header)
            cell.font = styles['subheader_font']
            cell.fill = styles['subheader_fill']
        
        row += 1
        for i, alt in enumerate(result['items']):
            ws[f'A{row}'] = alt
            ws[f'B{row}'] = result['geometric_means'][i]
            ws[f'C{row}'] = result['weights'][i]
            ws[f'D{row}'] = result['weights'][i]
            
            ws[f'B{row}'].number_format = '0.0000'
            ws[f'C{row}'].number_format = '0.0000'
            ws[f'D{row}'].number_format = '0.00%'
            
            row += 1
        
        # Johdonmukaisuus
        row += 2
        ws[f'A{row}'] = "JOHDONMUKAISUUS"
        ws[f'A{row}'].font = styles['header_font']
        ws[f'A{row}'].fill = styles['header_fill']
        ws.merge_cells(f'A{row}:D{row}')
        
        row += 1
        consistency = result['consistency']
        
        ws[f'A{row}'] = f"CR = {consistency['CR']:.4f}"
        if consistency['is_consistent']:
            ws[f'B{row}'] = "✅ OK"
            ws[f'B{row}'].fill = styles['result_fill']
        else:
            ws[f'B{row}'] = "❌ Tarkista"
            ws[f'B{row}'].fill = styles['warning_fill']
        
        # Leveydet
        ws.column_dimensions['A'].width = 30
        ws.column_dimensions['B'].width = 18
        ws.column_dimensions['C'].width = 15
        ws.column_dimensions['D'].width = 12


# ============================================================
# LASKENTAKAAVAT-VÄLILEHTI
# ============================================================

def create_formulas_sheet(wb):
    """
    Luo laskentakaavojen välilehti.
    """
    ws = wb.create_sheet("0_Laskentakaavat")
    styles = get_styles()
    
    row = 1
    
    ws[f'A{row}'] = "AHP LASKENTAKAAVAT"
    ws[f'A{row}'].font = styles['title_font']
    ws[f'A{row}'].fill = styles['title_fill']
    ws.merge_cells(f'A{row}:C{row}')
    
    row += 3
    
    formulas = [
        {
            'nimi': 'GEOMETRINEN KESKIARVO',
            'kaava': 'GMᵢ = (∏ aᵢⱼ)^(1/n)',
            'selitys': 'Laske jokaiselle riville geometrinen keskiarvo',
            'esimerkki': '[1, 3, 5] → (1×3×5)^(1/3) = 2.466'
        },
        {
            'nimi': 'PAINOARVO',
            'kaava': 'wᵢ = GMᵢ / Σ GMₖ',
            'selitys': 'Normalisoi (summa = 1)',
            'esimerkki': 'GM=[2.5, 1.2, 3.0] → w=[0.37, 0.18, 0.45]'
        },
        {
            'nimi': 'LAMBDA MAX',
            'kaava': 'λₘₐₓ = (1/n) × Σ [(A·w)ᵢ / wᵢ]',
            'selitys': 'Suurin ominaisarvo',
            'esimerkki': 'Täydellinen: λ_max = n'
        },
        {
            'nimi': 'CONSISTENCY INDEX',
            'kaava': 'CI = (λₘₐₓ - n) / (n - 1)',
            'selitys': 'Johdonmukaisuusindeksi',
            'esimerkki': 'λ=4.05, n=4 → CI=0.0167'
        },
        {
            'nimi': 'CONSISTENCY RATIO',
            'kaava': 'CR = CI / RI',
            'selitys': 'Hyväksyttävä jos < 0.10',
            'esimerkki': 'CI=0.02, RI=0.90 → CR=0.022 ✅'
        },
        {
            'nimi': 'LOPULLINEN PISTEMÄÄRÄ',
            'kaava': 'Scoreᵢ = Σ (wᶜⱼ · wᴬᵢⱼ)',
            'selitys': 'Painotettu summa',
            'esimerkki': '0.4×0.5 + 0.3×0.3 = 0.29'
        }
    ]
    
    for formula in formulas:
        ws[f'A{row}'] = formula['nimi']
        ws[f'A{row}'].font = styles['header_font']
        ws[f'A{row}'].fill = styles['header_fill']
        ws.merge_cells(f'A{row}:C{row}')
        row += 1
        
        ws[f'A{row}'] = "Kaava:"
        ws[f'A{row}'].font = Font(bold=True)
        ws[f'B{row}'] = formula['kaava']
        ws[f'B{row}'].font = Font(name='Segoe UI Symbol', size=11)
        ws.merge_cells(f'B{row}:C{row}')
        row += 1
        
        ws[f'A{row}'] = "Selitys:"
        ws[f'A{row}'].font = Font(bold=True)
        ws[f'B{row}'] = formula['selitys']
        ws.merge_cells(f'B{row}:C{row}')
        row += 1
        
        ws[f'A{row}'] = "Esimerkki:"
        ws[f'A{row}'].font = Font(bold=True, italic=True)
        ws[f'B{row}'] = formula['esimerkki']
        ws.merge_cells(f'B{row}:C{row}')
        row += 2
    
    ws.column_dimensions['A'].width = 25
    ws.column_dimensions['B'].width = 50
    ws.column_dimensions['C'].width = 20


# ============================================================
# PÄÄFUNKTIO
# ============================================================

def create_excel_report(
    filename: str,
    criteria_results: Dict,
    alternatives_results: Dict,
    ranking: List[Dict]
):
    """
    Luo täydellinen Excel-raportti.
    
    Args:
        filename: Tiedostonimi
        criteria_results: Kriteerien tulokset
        alternatives_results: Vaihtoehtojen tulokset
        ranking: Sijoituslista
    """
    print("\n📊 Luodaan Excel-raporttia...")
    
    # Luo workbook
    wb = openpyxl.Workbook()
    wb.remove(wb.active)  # Poista default sheet
    
    # Luo välilehdet
    print("   1/6 - Laskentakaavat...")
    create_formulas_sheet(wb)
    
    print("   2/6 - Yhteenveto...")
    create_summary_sheet(wb, ranking, criteria_results, alternatives_results)
    
    print("   3/6 - Kriteerit...")
    create_criteria_sheet(wb, criteria_results)
    
    print("   4/6 - Vaihtoehdot...")
    create_alternatives_sheets(wb, alternatives_results)
    
    # Tallenna
    print("   5/6 - Tallennetaan...")
    wb.save(filename)
    
    print("   6/6 - Valmis!")
    print(f"\n✅ Excel-raportti luotu: {filename}")
    print(f"   📄 Välilehdet: {len(wb.sheetnames)} kpl")
    for i, sheet_name in enumerate(wb.sheetnames, 1):
        print(f"      {i}. {sheet_name}")