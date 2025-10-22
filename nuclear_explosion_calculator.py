#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Calculadora de Área de Explosão Nuclear
=======================================

Este código calcula diferentes áreas de efeito de uma explosão nuclear
baseado na energia liberada (yield) e outros parâmetros.

Autor: Assistant
Data: 2025
"""

import math
import matplotlib.pyplot as plt
import numpy as np
from typing import Dict, Tuple, List


class NuclearExplosionCalculator:
    """
    Calculadora para áreas de efeito de explosões nucleares.
    
    Baseado em modelos científicos para cálculo de zonas de destruição,
    radiação, calor e pressão de uma explosão nuclear.
    """
    
    def __init__(self):
        # Constantes para cálculos
        self.ATMOSPHERIC_PRESSURE = 101325  # Pa (pressão atmosférica padrão)
        self.OVERPRESSURE_CRITICAL = 20685  # Pa (2 psi) - danos estruturais
        self.OVERPRESSURE_SEVERE = 68950    # Pa (10 psi) - destruição severa
        self.OVERPRESSURE_MODERATE = 344750 # Pa (50 psi) - destruição total
        
    def calculate_fireball_radius(self, yield_megatons: float) -> float:
        """
        Calcula o raio da bola de fogo em metros.
        
        Args:
            yield_megatons: Energia da explosão em megatons
            
        Returns:
            Raio da bola de fogo em metros
        """
        # Fórmula baseada em testes nucleares reais
        # R = 0.28 * (Y^0.4) para explosões de superfície
        return 0.28 * (yield_megatons ** 0.4) * 1000  # Convertendo para metros
    
    def calculate_blast_wave_radius(self, yield_megatons: float, overpressure_psi: float) -> float:
        """
        Calcula o raio da onda de choque para uma pressão específica.
        
        Args:
            yield_megatons: Energia da explosão em megatons
            overpressure_psi: Pressão em PSI (pounds per square inch)
            
        Returns:
            Raio em metros
        """
        # Fórmula baseada na lei de escala de Hopkinson-Cranz
        # R = 1.4 * (Y^0.33) * (P^-0.33)
        return 1.4 * (yield_megatons ** 0.33) * (overpressure_psi ** -0.33) * 1000
    
    def calculate_thermal_radius(self, yield_megatons: float, thermal_dose: float = 125) -> float:
        """
        Calcula o raio para queimaduras térmicas.
        
        Args:
            yield_megatons: Energia da explosão em megatons
            thermal_dose: Dose térmica em kJ/m² (125 = queimaduras de 3º grau)
            
        Returns:
            Raio em metros
        """
        # Fórmula para efeitos térmicos
        return 0.8 * (yield_megatons ** 0.4) * (thermal_dose ** -0.2) * 1000
    
    def calculate_radiation_radius(self, yield_megatons: float, dose_rem: float = 500) -> float:
        """
        Calcula o raio para efeitos de radiação.
        
        Args:
            yield_megatons: Energia da explosão em megatons
            dose_rem: Dose de radiação em rem (500 = 50% mortalidade em 30 dias)
            
        Returns:
            Raio em metros
        """
        # Fórmula para efeitos de radiação ionizante
        return 1.0 * (yield_megatons ** 0.35) * (dose_rem ** -0.3) * 1000
    
    def calculate_areas(self, yield_megatons: float) -> Dict[str, Dict[str, float]]:
        """
        Calcula todas as áreas de efeito para uma explosão nuclear.
        
        Args:
            yield_megatons: Energia da explosão em megatons
            
        Returns:
            Dicionário com todas as áreas calculadas
        """
        results = {}
        
        # Bola de fogo
        fireball_radius = self.calculate_fireball_radius(yield_megatons)
        results['bola_fogo'] = {
            'raio_metros': fireball_radius,
            'area_km2': math.pi * (fireball_radius / 1000) ** 2,
            'descricao': 'Bola de fogo inicial - vaporização total'
        }
        
        # Ondas de choque (diferentes pressões)
        blast_pressures = [2, 5, 10, 20, 50]  # PSI
        results['onda_choque'] = {}
        
        for pressure in blast_pressures:
            radius = self.calculate_blast_wave_radius(yield_megatons, pressure)
            area = math.pi * (radius / 1000) ** 2
            
            if pressure <= 2:
                damage_level = 'Danos estruturais leves'
            elif pressure <= 5:
                damage_level = 'Danos estruturais moderados'
            elif pressure <= 10:
                damage_level = 'Danos estruturais severos'
            elif pressure <= 20:
                damage_level = 'Destruição severa'
            else:
                damage_level = 'Destruição total'
            
            results['onda_choque'][f'{pressure}_psi'] = {
                'raio_metros': radius,
                'area_km2': area,
                'descricao': damage_level
            }
        
        # Efeitos térmicos
        thermal_doses = [50, 125, 250]  # kJ/m²
        results['termico'] = {}
        
        for dose in thermal_doses:
            radius = self.calculate_thermal_radius(yield_megatons, dose)
            area = math.pi * (radius / 1000) ** 2
            
            if dose <= 50:
                burn_level = 'Queimaduras de 1º grau'
            elif dose <= 125:
                burn_level = 'Queimaduras de 2º grau'
            else:
                burn_level = 'Queimaduras de 3º grau'
            
            results['termico'][f'{dose}_kJ_m2'] = {
                'raio_metros': radius,
                'area_km2': area,
                'descricao': burn_level
            }
        
        # Efeitos de radiação
        radiation_doses = [100, 300, 500, 1000]  # rem
        results['radiacao'] = {}
        
        for dose in radiation_doses:
            radius = self.calculate_radiation_radius(yield_megatons, dose)
            area = math.pi * (radius / 1000) ** 2
            
            if dose <= 100:
                effect_level = 'Sintomas leves de radiação'
            elif dose <= 300:
                effect_level = 'Doença por radiação'
            elif dose <= 500:
                effect_level = '50% mortalidade em 30 dias'
            else:
                effect_level = 'Mortalidade quase certa'
            
            results['radiacao'][f'{dose}_rem'] = {
                'raio_metros': radius,
                'area_km2': area,
                'descricao': effect_level
            }
        
        return results
    
    def print_results(self, yield_megatons: float, results: Dict):
        """
        Imprime os resultados de forma organizada.
        
        Args:
            yield_megatons: Energia da explosão em megatons
            results: Resultados dos cálculos
        """
        print("=" * 60)
        print(f"ANÁLISE DE EXPLOSÃO NUCLEAR - {yield_megatons} MT")
        print("=" * 60)
        
        # Bola de fogo
        fireball = results['bola_fogo']
        print(f"\n🔥 BOLA DE FOGO:")
        print(f"   Raio: {fireball['raio_metros']:.1f} m")
        print(f"   Área: {fireball['area_km2']:.2f} km²")
        print(f"   Efeito: {fireball['descricao']}")
        
        # Onda de choque
        print(f"\n💥 ONDA DE CHOQUE:")
        for pressure, data in results['onda_choque'].items():
            print(f"   {pressure}: {data['raio_metros']:.1f} m "
                  f"({data['area_km2']:.2f} km²) - {data['descricao']}")
        
        # Efeitos térmicos
        print(f"\n🔥 EFEITOS TÉRMICOS:")
        for dose, data in results['termico'].items():
            print(f"   {dose}: {data['raio_metros']:.1f} m "
                  f"({data['area_km2']:.2f} km²) - {data['descricao']}")
        
        # Efeitos de radiação
        print(f"\n☢️  EFEITOS DE RADIAÇÃO:")
        for dose, data in results['radiacao'].items():
            print(f"   {dose}: {data['raio_metros']:.1f} m "
                  f"({data['area_km2']:.2f} km²) - {data['descricao']}")
    
    def plot_areas(self, yield_megatons: float, results: Dict):
        """
        Cria um gráfico visual das áreas de efeito.
        
        Args:
            yield_megatons: Energia da explosão em megatons
            results: Resultados dos cálculos
        """
        fig, ax = plt.subplots(figsize=(12, 10))
        
        # Cores para diferentes efeitos
        colors = {
            'bola_fogo': 'red',
            'onda_choque': ['darkred', 'red', 'orange', 'yellow', 'lightyellow'],
            'termico': ['darkorange', 'orange', 'lightcoral'],
            'radiacao': ['purple', 'magenta', 'pink', 'lightpink']
        }
        
        # Plotar círculos para cada efeito
        max_radius = 0
        
        # Bola de fogo (círculo sólido)
        fireball_radius = results['bola_fogo']['raio_metros']
        circle = plt.Circle((0, 0), fireball_radius, color=colors['bola_fogo'], 
                          alpha=0.7, label='Bola de fogo')
        ax.add_patch(circle)
        max_radius = max(max_radius, fireball_radius)
        
        # Ondas de choque (círculos concêntricos)
        blast_colors = colors['onda_choque']
        for i, (pressure, data) in enumerate(results['onda_choque'].items()):
            radius = data['raio_metros']
            circle = plt.Circle((0, 0), radius, fill=False, 
                              color=blast_colors[i % len(blast_colors)], 
                              linewidth=2, linestyle='--',
                              label=f'Choque {pressure}')
            ax.add_patch(circle)
            max_radius = max(max_radius, radius)
        
        # Efeitos térmicos
        thermal_colors = colors['termico']
        for i, (dose, data) in enumerate(results['termico'].items()):
            radius = data['raio_metros']
            circle = plt.Circle((0, 0), radius, fill=False, 
                              color=thermal_colors[i % len(thermal_colors)], 
                              linewidth=2, linestyle=':', alpha=0.8,
                              label=f'Térmico {dose}')
            ax.add_patch(circle)
            max_radius = max(max_radius, radius)
        
        # Efeitos de radiação
        radiation_colors = colors['radiacao']
        for i, (dose, data) in enumerate(results['radiacao'].items()):
            radius = data['raio_metros']
            circle = plt.Circle((0, 0), radius, fill=False, 
                              color=radiation_colors[i % len(radiation_colors)], 
                              linewidth=2, linestyle='-.', alpha=0.8,
                              label=f'Radiação {dose}')
            ax.add_patch(circle)
            max_radius = max(max_radius, radius)
        
        # Configurar o gráfico
        ax.set_xlim(-max_radius * 1.1, max_radius * 1.1)
        ax.set_ylim(-max_radius * 1.1, max_radius * 1.1)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.set_xlabel('Distância (metros)')
        ax.set_ylabel('Distância (metros)')
        ax.set_title(f'Áreas de Efeito - Explosão Nuclear de {yield_megatons} MT\n'
                    f'Raio máximo: {max_radius/1000:.1f} km')
        
        # Adicionar legenda
        ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        
        # Adicionar informações adicionais
        info_text = f"""Informações:
• Bola de fogo: {fireball_radius/1000:.1f} km
• Choque 50 PSI: {results['onda_choque']['50_psi']['raio_metros']/1000:.1f} km
• Térmico 250 kJ/m²: {results['termico']['250_kJ_m2']['raio_metros']/1000:.1f} km
• Radiação 1000 rem: {results['radiacao']['1000_rem']['raio_metros']/1000:.1f} km"""
        
        ax.text(0.02, 0.98, info_text, transform=ax.transAxes, 
                verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        plt.tight_layout()
        plt.show()


def main():
    """
    Função principal com exemplos de uso.
    """
    print("💥 CALCULADORA DE ÁREA DE EXPLOSÃO NUCLEAR 💥")
    print("=" * 50)
    
    # Criar instância da calculadora
    calculator = NuclearExplosionCalculator()
    
    # Exemplos de explosões famosas
    examples = [
        ("Little Boy (Hiroshima)", 0.015),  # 15 kilotons
        ("Fat Man (Nagasaki)", 0.021),      # 21 kilotons
        ("Tsar Bomba (maior teste)", 50),   # 50 megatons
        ("Bomba H típica", 1),              # 1 megaton
        ("Arma tática", 0.1),               # 100 kilotons
    ]
    
    print("\nEscolha um exemplo ou digite um valor personalizado:")
    for i, (name, yield_mt) in enumerate(examples, 1):
        print(f"{i}. {name}: {yield_mt} MT")
    
    print("6. Valor personalizado")
    
    try:
        choice = input("\nDigite sua escolha (1-6): ").strip()
        
        if choice == "6":
            yield_megatons = float(input("Digite o yield em megatons: "))
            name = f"Explosão personalizada ({yield_megatons} MT)"
        else:
            choice_idx = int(choice) - 1
            if 0 <= choice_idx < len(examples):
                name, yield_megatons = examples[choice_idx]
            else:
                print("Escolha inválida!")
                return
        
        print(f"\nCalculando para: {name}")
        
        # Calcular áreas
        results = calculator.calculate_areas(yield_megatons)
        
        # Imprimir resultados
        calculator.print_results(yield_megatons, results)
        
        # Perguntar se quer visualizar o gráfico
        plot_choice = input("\nDeseja ver o gráfico visual? (s/n): ").strip().lower()
        if plot_choice in ['s', 'sim', 'y', 'yes']:
            calculator.plot_areas(yield_megatons, results)
        
    except ValueError:
        print("Valor inválido!")
    except KeyboardInterrupt:
        print("\nOperação cancelada pelo usuário.")


if __name__ == "__main__":
    main()

