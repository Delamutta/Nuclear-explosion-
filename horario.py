import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

def calculate_hours_to_birthday():
    try:
        
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

       
        now = datetime.now()

        
        birth_date = datetime(year, month, day)

        
        next_birthday_year = now.year
        next_birthday = datetime(next_birthday_year, month, day)

        
        if now > next_birthday:
            next_birthday_year += 1
            next_birthday = datetime(next_birthday_year, month, day)
        
        
        if birth_date.month == 2 and birth_date.day == 29:
            try:
                
                next_birthday = datetime(next_birthday_year, 2, 29)
            except ValueError:
                
                next_birthday = datetime(next_birthday_year, 2, 28)

        
        time_difference = next_birthday - now

        
        hours_to_birthday = time_difference.total_seconds() / 3600

        
        result_label.config(text=f"Faltam {hours_to_birthday:,.2f} horas para o seu próximo aniversário!")

    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira uma data de nascimento válida.")


root = tk.Tk()
root.title("Calculadora de Aniversário")
root.geometry("400x250")

date_frame = ttk.LabelFrame(root, text="Insira sua Data de Nascimento")
date_frame.pack(pady=20, padx=10, fill="x")

ttk.Label(date_frame, text="Dia:").pack(side="left", padx=5)
day_entry = ttk.Entry(date_frame, width=5)
day_entry.pack(side="left")

ttk.Label(date_frame, text="Mês:").pack(side="left", padx=5)
month_entry = ttk.Entry(date_frame, width=5)
month_entry.pack(side="left")

ttk.Label(date_frame, text="Ano:").pack(side="left", padx=5)
year_entry = ttk.Entry(date_frame, width=7)
year_entry.pack(side="left")

calculate_button = ttk.Button(root, text="Calcular Horas", command=calculate_hours_to_birthday)
calculate_button.pack(pady=10)

result_label = ttk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=5)

root.mainloop()