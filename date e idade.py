import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

def calculate_age_and_birthday():
    try:
        
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())
        
        
        birth_hour = int(hour_entry.get())
        birth_minute = int(minute_entry.get())
        birth_second = int(second_entry.get())

        
        now = datetime.now()

        
        birth_datetime = datetime(year, month, day, birth_hour, birth_minute, birth_second)
        
        
        age_timedelta = now - birth_datetime
        age_in_hours = age_timedelta.total_seconds() / 3600
        
       
        next_birthday_year = now.year
        next_birthday = datetime(next_birthday_year, month, day, birth_hour, birth_minute, birth_second)

        
        if now > next_birthday:
            next_birthday_year += 1
            next_birthday = datetime(next_birthday_year, month, day, birth_hour, birth_minute, birth_second)

        
        if month == 2 and day == 29:
            try:
                next_birthday = datetime(next_birthday_year, 2, 29, birth_hour, birth_minute, birth_second)
            except ValueError:
                next_birthday = datetime(next_birthday_year, 2, 28, birth_hour, birth_minute, birth_second)

        
        time_difference = next_birthday - now
        hours_to_birthday = time_difference.total_seconds() / 3600

        
        age_label.config(text=f"Sua idade em horas é: {age_in_hours:,.2f}")
        birthday_label.config(text=f"Faltam {hours_to_birthday:,.2f} horas para o seu próximo aniversário!")

    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira uma data e hora de nascimento válidas.")


root = tk.Tk()
root.title("Calculadora de Aniversário")
root.geometry("450x300")


date_frame = ttk.LabelFrame(root, text="Sua Data de Nascimento")
date_frame.pack(pady=10, padx=10, fill="x")

ttk.Label(date_frame, text="Dia:").pack(side="left", padx=5)
day_entry = ttk.Entry(date_frame, width=5)
day_entry.pack(side="left")

ttk.Label(date_frame, text="Mês:").pack(side="left", padx=5)
month_entry = ttk.Entry(date_frame, width=5)
month_entry.pack(side="left")

ttk.Label(date_frame, text="Ano:").pack(side="left", padx=5)
year_entry = ttk.Entry(date_frame, width=7)
year_entry.pack(side="left")


time_frame = ttk.LabelFrame(root, text="Sua Hora de Nascimento")
time_frame.pack(pady=10, padx=10, fill="x")

ttk.Label(time_frame, text="Hora:").pack(side="left", padx=5)
hour_entry = ttk.Entry(time_frame, width=5)
hour_entry.pack(side="left")

ttk.Label(time_frame, text="Minuto:").pack(side="left", padx=5)
minute_entry = ttk.Entry(time_frame, width=5)
minute_entry.pack(side="left")

ttk.Label(time_frame, text="Segundo:").pack(side="left", padx=5)
second_entry = ttk.Entry(time_frame, width=5)
second_entry.pack(side="left")


calculate_button = ttk.Button(root, text="Calcular", command=calculate_age_and_birthday)
calculate_button.pack(pady=10)


age_label = ttk.Label(root, text="", font=("Arial", 12))
age_label.pack(pady=5)

birthday_label = ttk.Label(root, text="", font=("Arial", 12))
birthday_label.pack(pady=5)

root.mainloop()