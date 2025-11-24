"""
AHP - Monte Carlo Excel-raportti
Luotu: 2025-11-23 20:35:10 UTC
Tekijä: artoxs
"""

import numpy as np
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, Reference, ScatterChart, Series
from typing import Dict
import config


def add_monte_carlo_sheet(wb, mc_results: Dict):
    """
    Lisää Monte Carlo -tulokset Excel-tiedostoon.
    
    Args:
        wb: Workbook
        mc_results: Monte Carlo -tulokset
    """
    ws = wb.create_sheet("MC_Simulointi")
    
    # Tyylit
    title_fill = PatternFill(start_color="8B0000", end_color="8B0000", fill_type="solid")
    title_font = Font(bold=True, color="FFFFFF", size=14)
    header_fill = PatternFill(start_color="DC143C", end_color="DC143C", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    subheader_fill = PatternFill(start_color="FFE4E1", end_color="FFE4E1", fill_type="solid")
    winner_fill = PatternFill(start_color="FFD700", end_color="FFD700", fill_type="solid")
    
    row = 1
    
    # Otsikko
    ws[f'A{row}'] = "🎲 MONTE CARLO -SIMULOINTI"
    ws[f'A{row}'].font = title_font
    ws[f'A{row}'].fill = title_fill
    ws.merge_cells(f'A{row}:F{row}')
    ws.row_dimensions[row].height = 25
    
    row += 2
    
    # Parametrit
    ws[f'A{row}'] = "PARAMETRIT"
    ws[f'A{row}'].font = header_font
    ws[f'A{row}'].fill = header_fill
    ws.merge_cells(f'A{row}:F{row}')
    
    row += 1
    params = [
        ('Simulaatioita:', f"{mc_results['n_simulations']:,}"),
        ('Variaatio:', f"±{mc_results['variation'] * 100:.1f}%"),
        ('Jakauma:', mc_results['distribution']),
        ('Luottamusväli:', f"{mc_results['confidence_level'] * 100:.0f}%"),
    ]
    
    for label, value in params:
        ws[f'A{row}'] = label
        ws[f'A{row}'].font = Font(bold=True)
        ws[f'B{row}'] = value
        row += 1
    
    row += 2
    
    # Voittotodennäköisyydet
    ws[f'A{row}'] = "🏆 VOITTOTODENNÄKÖISYYDET"
    ws[f'A{row}'].font = header_font
    ws[f'A{row}'].fill = header_fill
    ws.merge_cells(f'A{row}:D{row}')
    
    row += 1
    headers = ['Sij.', 'Vaihtoehto', 'Voitot', 'Todennäköisyys']
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=row, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = subheader_fill
        cell.alignment = Alignment(horizontal='center')
    
    row += 1
    
    # Järjestä todennäköisyyden mukaan
    sorted_indices = np.argsort(mc_results['win_probabilities'])[::-1]
    
    for rank, idx in enumerate(sorted_indices, 1):
        ws[f'A{row}'] = rank
        ws[f'B{row}'] = mc_results['alternatives'][idx]
        ws[f'C{row}'] = int(mc_results['win_counts'][idx])
        ws[f'D{row}'] = mc_results['win_probabilities'][idx]
        
        ws[f'D{row}'].number_format = '0.00%'
        
        if rank == 1:
            for col in ['A', 'B', 'C', 'D']:
                ws[f'{col}{row}'].fill = winner_fill
                ws[f'{col}{row}'].font = Font(bold=True)
        
        row += 1
    
    row += 2
    
    # Tilastolliset tunnusluvut
    ws[f'A{row}'] = "📈 TILASTOLLISET TUNNUSLUVUT"
    ws[f'A{row}'].font = header_font
    ws[f'A{row}'].fill = header_fill
    ws.merge_cells(f'A{row}:F{row}')
    
    row += 1
    headers = ['Vaihtoehto', 'Keskiarvo', 'Mediaani', 'Std', 'CI alaraja', 'CI yläraja']
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=row, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = subheader_fill
        cell.alignment = Alignment(horizontal='center')
    
    row += 1
    
    for idx, alt in enumerate(mc_results['alternatives']):
        ws[f'A{row}'] = alt
        ws[f'B{row}'] = mc_results['mean_scores'][idx]
        ws[f'C{row}'] = mc_results['median_scores'][idx]
        ws[f'D{row}'] = mc_results['std_scores'][idx]
        ws[f'E{row}'] = mc_results['ci_lower'][idx]
        ws[f'F{row}'] = mc_results['ci_upper'][idx]
        
        for col in ['B', 'C', 'D', 'E', 'F']:
            ws[f'{col}{row}'].number_format = '0.0000'
        
        row += 1
    
    # Leveydet
    ws.column_dimensions['A'].width = 30
    ws.column_dimensions['B'].width = 15
    ws.column_dimensions['C'].width = 15
    ws.column_dimensions['D'].width = 12
    ws.column_dimensions['E'].width = 15
    ws.column_dimensions['F'].width = 15