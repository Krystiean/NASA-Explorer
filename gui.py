import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import requests
from io import BytesIO
import random
from datetime import datetime, timedelta

from nasa_api import get_nasa_data
from downloader import download_image


class NASAExplorer:
    def __init__(self, root):
        self.root = root
        self.root.title("NASA Explorer")
        self.root.geometry("900x700")

        self.current_image_url = None
        self.current_title = None

        ttk.Label(root, text="Data (YYYY-MM-DD):").pack(pady=5)

        self.date_entry = ttk.Entry(root, width=20)
        self.date_entry.pack()

        ttk.Button(root, text="Pobierz", command=self.load_data).pack(pady=5)
        ttk.Button(root, text="Dzisiaj", command=self.today).pack(pady=5)
        ttk.Button(root, text="Losowe", command=self.random_date).pack(pady=5)
        ttk.Button(root, text="Zapisz zdjęcie", command=self.save_image).pack(pady=5)

        self.title_label = ttk.Label(root, text="", font=("Arial", 16, "bold"))
        self.title_label.pack(pady=5)

        self.date_label = ttk.Label(root, text="", font=("Arial", 10))
        self.date_label.pack()

        self.image_label = ttk.Label(root)
        self.image_label.pack(pady=10)

        self.description = tk.Text(root, wrap="word", height=15)
        self.description.pack(fill="both", expand=True, padx=10, pady=10)

    def load_data(self):
        date = self.date_entry.get()

        if date == "":
            date = None

        data = get_nasa_data(date)

        if data is None:
            messagebox.showerror("Błąd", "Nie udało się pobrać danych z NASA API.")
            return

        self.title_label.config(text=data["title"])
        self.date_label.config(text=data["date"])

        self.description.delete("1.0", tk.END)
        self.description.insert(tk.END, data["explanation"])

        if data["media_type"] == "image":
            self.current_image_url = data["url"]
            self.current_title = data["title"]

            response = requests.get(data["url"])
            image = Image.open(BytesIO(response.content))
            image.thumbnail((700, 400))

            photo = ImageTk.PhotoImage(image)

            self.image_label.config(image=photo)
            self.image_label.image = photo
        else:
            self.current_image_url = None
            self.current_title = None
            self.image_label.config(image="")
            messagebox.showinfo("Informacja", "To nie jest zdjęcie, tylko inny typ mediów.")

    def today(self):
        self.date_entry.delete(0, tk.END)
        self.load_data()

    def random_date(self):
        start = datetime(1995, 6, 16)
        end = datetime.today()

        days = (end - start).days
        random_day = start + timedelta(days=random.randint(0, days))

        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, random_day.strftime("%Y-%m-%d"))

        self.load_data()

    def save_image(self):
        if self.current_image_url is None:
            messagebox.showwarning("Brak zdjęcia", "Najpierw pobierz zdjęcie.")
            return

        path = download_image(self.current_image_url, self.current_title)
        messagebox.showinfo("Zapisano", f"Zdjęcie zapisano w:\n{path}")