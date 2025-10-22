#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exemplo de uso da Calculadora de Área de Explosão Nuclear
"""

from nuclear_explosion_calculator import NuclearExplosionCalculator

def exemplo_basico():
    """Exemplo básico de uso da calculadora."""
    print("=== EXEMPLO BÁSICO ===")
    
    # Criar instância da calculadora
    calculator = NuclearExplosionCalculator()
    
    # Calcular para uma bomba de 1 megaton
    yield_megatons = 1.0
    results = calculator.calculate_areas(yield_megatons)
    
    # Imprimir resultados
    calculator.print_results(yield_megatons, results)

def exemplo_comparacao():
    """Exemplo comparando diferentes yields."""
    print("\n=== COMPARAÇÃO DE EXPLOSÕES ===")
    
    calculator = NuclearExplosionCalculator()
    
    # Diferentes explosões para comparar
    explosoes = [
        ("Hiroshima", 0.015),
        ("Nagasaki", 0.021),
        ("Bomba H típica", 1.0),
        ("Tsar Bomba", 50.0)
    ]
    
    print(f"{'Nome':<20} {'Yield (MT)':<10} {'Bola Fogo (km)':<15} {'Choque 10 PSI (km)':<18} {'Térmico 125 kJ/m² (km)':<25}")
    print("-" * 90)
    
    for nome, yield_mt in explosoes:
        results = calculator.calculate_areas(yield_mt)
        
        fireball_km = results['bola_fogo']['raio_metros'] / 1000
        blast_km = results['onda_choque']['10_psi']['raio_metros'] / 1000
        thermal_km = results['termico']['125_kJ_m2']['raio_metros'] / 1000
        
        print(f"{nome:<20} {yield_mt:<10.3f} {fireball_km:<15.2f} {blast_km:<18.2f} {thermal_km:<25.2f}")

def exemplo_areas_especificas():
    """Exemplo focando em áreas específicas."""
    print("\n=== ÁREAS DE DESTRUIÇÃO TOTAL ===")
    
    calculator = NuclearExplosionCalculator()
    yield_megatons = 1.0  # 1 megaton
    results = calculator.calculate_areas(yield_megatons)
    
    # Área de destruição total (50 PSI)
    destruicao_total = results['onda_choque']['50_psi']
    print(f"Para uma explosão de {yield_megatons} MT:")
    print(f"Área de destruição total: {destruicao_total['area_km2']:.2f} km²")
    print(f"Raio: {destruicao_total['raio_metros']/1000:.2f} km")
    
    # Comparar com área de uma cidade
    print(f"\nPara referência:")
    print(f"Área do centro de São Paulo: ~25 km²")
    print(f"Área da Ilha de Manhattan: ~60 km²")
    print(f"Área de Paris: ~105 km²")

def exemplo_visualizacao():
    """Exemplo mostrando como usar a visualização."""
    print("\n=== VISUALIZAÇÃO ===")
    
    calculator = NuclearExplosionCalculator()
    
    # Calcular para uma bomba menor para melhor visualização
    yield_megatons = 0.1  # 100 kilotons
    results = calculator.calculate_areas(yield_megatons)
    
    print(f"Criando gráfico para explosão de {yield_megatons} MT...")
    
    # Descomente a linha abaixo para mostrar o gráfico
    # calculator.plot_areas(yield_megatons, results)
    
    print("(Gráfico desabilitado neste exemplo)")
    print("Para ver o gráfico, descomente a linha no código")

if __name__ == "__main__":
    exemplo_basico()
    exemplo_comparacao()
    exemplo_areas_especificas()
    exemplo_visualizacao()





