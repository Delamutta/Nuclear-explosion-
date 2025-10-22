import tkinter as tk
from tkinter import ttk
from tkcalendar import Calendar
from datetime import datetime

def show_time_of_year():
    def calculate_hours_from_start():
        try:
            # Pega a data selecionada no calendário
            selected_date = cal.selection_get()
            
            # Pega a hora, minuto e segundo das entradas de texto
            hour_str = hour_entry.get().zfill(2)
            minute_str = minute_entry.get().zfill(2)
            second_str = second_entry.get().zfill(2)
            
            # Cria um objeto datetime com a data e hora selecionadas
            full_date = datetime.strptime(
                f"{selected_date.strftime('%Y-%m-%d')} {hour_str}:{minute_str}:{second_str}",
                "%Y-%m-%d %H:%M:%S"
            )
            
            # Cria um objeto datetime para o início do ano
            start_of_year = datetime(full_date.year, 1, 1, 0, 0, 0)
            
            # Calcula a diferença de tempo (timedelta)
            time_difference = full_date - start_of_year
            
            # Converte a diferença para horas
            hours_of_year = time_difference.total_seconds() / 3600
            
            # Atualiza o rótulo com o resultado formatado
            result_label.config(text=f"Horas do ano: {hours_of_year:,.6f}")
            
        except ValueError:
            result_label.config(text="Erro: Por favor, insira um horário válido.")

    # Cria a janela principal do date picker
    top = tk.Toplevel(root)
    top.title("Selecione a Data e Hora")
    
    # Cria o calendário
    cal = Calendar(top, selectmode="day", date_pattern="dd/MM/yyyy")
    cal.pack(pady=10)
    
    # Frame para a entrada de hora, minuto e segundo
    time_frame = ttk.LabelFrame(top, text="Selecione a Hora")
    time_frame.pack(pady=5, padx=10, fill="x")
    
    ttk.Label(time_frame, text="Hora (00-23):").pack(side="left", padx=5)
    hour_entry = ttk.Entry(time_frame, width=5)
    hour_entry.pack(side="left")
    
    ttk.Label(time_frame, text="Minuto (00-59):").pack(side="left", padx=5)
    minute_entry = ttk.Entry(time_frame, width=5)
    minute_entry.pack(side="left")
    
    ttk.Label(time_frame, text="Segundo (00-59):").pack(side="left", padx=5)
    second_entry = ttk.Entry(time_frame, width=5)
    second_entry.pack(side="left")

    # Botão para calcular
    select_button = ttk.Button(top, text="Calcular Horas do Ano", command=calculate_hours_from_start)
    select_button.pack(pady=10)
    
    # Rótulo para exibir o resultado
    result_label = ttk.Label(top, text="Horas do ano: ", font=("Arial", 12))
    result_label.pack(pady=5)

# --- Configuração da janela principal ---
root = tk.Tk()
root.title("Calculadora de Horas do Ano")
root.geometry("300x150")

# Botão para abrir o calendário
open_cal_button = ttk.Button(root, text="Abrir Calendário", command=show_time_of_year)
open_cal_button.pack(pady=40)

root.mainloop()