import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO

API_KEY = "YOUR_OPENWEATHERMAP_API_KEY"

def get_weather():
    city = city_entry.get()
    if not city:
        messagebox.showwarning("Предупреждение", "Введите название города")
        return

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ru"
    try:
        response = requests.get(url)
        data = response.json()
        if data["cod"] != 200:
            messagebox.showerror("Ошибка", "Город не найден")
            return

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        description = data["weather"][0]["description"]

        result_label.config(text=f"Температура: {temp}°C\nВлажность: {humidity}%\nВетер: {wind} м/с\n{description.capitalize()}")

        icon_code = data["weather"][0]["icon"]
        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_response = requests.get(icon_url)
        icon_image = Image.open(BytesIO(icon_response.content))
        icon_photo = ImageTk.PhotoImage(icon_image)
        icon_label.config(image=icon_photo)
        icon_label.image = icon_photo
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось получить данные: {e}")

root = tk.Tk()
root.title("Погодное приложение")
root.geometry("400x400")
root.configure(bg="#2c3e50")

tk.Label(root, text="Погодное приложение", font=("Arial", 20, "bold"), fg="white", bg="#2c3e50").pack(pady=10)

frame = tk.Frame(root, bg="#2c3e50")
frame.pack(pady=10)

tk.Label(frame, text="Город:", font=("Arial", 12), fg="white", bg="#2c3e50").grid(row=0, column=0, padx=5)
city_entry = tk.Entry(frame, font=("Arial", 12), width=20)
city_entry.grid(row=0, column=1, padx=5)
tk.Button(frame, text="Узнать погоду", command=get_weather, font=("Arial", 12), bg="#3498db", fg="white").grid(row=0, column=2, padx=5)

result_label = tk.Label(root, text="", font=("Arial", 12), fg="white", bg="#2c3e50", justify="left")
result_label.pack(pady=20)

icon_label = tk.Label(root, bg="#2c3e50")
icon_label.pack(pady=10)

root.mainloop()