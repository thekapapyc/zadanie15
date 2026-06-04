import tkinter as tk
from tkinter import messagebox
import requests

def get_facts():
    category = category_entry.get().lower()
    if category not in ["astronomy", "biology", "physics", "animals", "history", "technology"]:
        messagebox.showwarning("Предупреждение", "Доступные категории: astronomy, biology, physics, animals, history, technology")
        return

    url = f"https://f-api.ir/api/facts/category/{category}"
    try:
        response = requests.get(url)
        data = response.json()
        if "data" in data and data["data"]:
            facts = data["data"][:3]
            facts_text = "\n\n".join([f"{i+1}. {fact['fact']}" for i, fact in enumerate(facts)])
            result_label.config(text=facts_text)
        else:
            messagebox.showinfo("Информация", "Факты не найдены")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось получить данные: {e}")

def get_random_fact():
    url = "https://f-api.ir/api/facts/random"
    try:
        response = requests.get(url)
        data = response.json()
        if "data" in data and data["data"]:
            result_label.config(text=data["data"][0]["fact"])
        else:
            messagebox.showinfo("Информация", "Факт не найден")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось получить данные: {e}")

root = tk.Tk()
root.title("Исторические факты")
root.geometry("500x400")
root.configure(bg="#34495e")

tk.Label(root, text="Исторические факты", font=("Arial", 18, "bold"), fg="white", bg="#34495e").pack(pady=10)

frame = tk.Frame(root, bg="#34495e")
frame.pack(pady=10)

tk.Label(frame, text="Категория:", font=("Arial", 12), fg="white", bg="#34495e").grid(row=0, column=0, padx=5)
category_entry = tk.Entry(frame, font=("Arial", 12), width=20)
category_entry.grid(row=0, column=1, padx=5)
tk.Button(frame, text="Показать факты", command=get_facts, font=("Arial", 10), bg="#e67e22", fg="white").grid(row=0, column=2, padx=5)

tk.Button(root, text="Случайный факт", command=get_random_fact, font=("Arial", 12), bg="#1abc9c", fg="white").pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 10), fg="white", bg="#34495e", wraplength=450, justify="left")
result_label.pack(pady=20, padx=20)

tk.Label(root, text="Доступные категории: astronomy, biology, physics, animals, history, technology", font=("Arial", 9), fg="#bdc3c7", bg="#34495e").pack(side="bottom", pady=10)

root.mainloop()