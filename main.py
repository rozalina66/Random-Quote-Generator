import tkinter as tk
from tkinter import messagebox, ttk
import json
import random
import os

class QuoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.load_quotes()
        self.create_widgets()

    def load_quotes(self):
        if os.path.exists('quotes.json'):
            with open('quotes.json', 'r', encoding='utf-8') as f:
                self.data = json.load(f)
        else:
            self.data = {"quotes": [], "history": []}
            self.save_quotes()

    def save_quotes(self):
        with open('quotes.json', 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def create_widgets(self):
        # ... (создание виджетов: кнопки, поля вывода, фильтры, список истории)
        # Кнопка генерации
        self.generate_btn = tk.Button(self.root, text="Сгенерировать цитату", command=self.generate_quote)
        self.generate_btn.pack(pady=10)

        # Поле вывода цитаты
        self.quote_label = tk.Label(self.root, text="", wraplength=400, justify="center")
        self.quote_label.pack(pady=10)

        # Фильтры (автор, тема)
        # ...

        # Список истории
        self.history_list = tk.Listbox(self.root, width=60, height=10)
        self.history_list.pack(pady=10)

    def generate_quote(self):
        if not self.data["quotes"]:
            messagebox.showwarning("Нет цитат", "Добавьте цитаты в список!")
            return
        quote = random.choice(self.data["quotes"])
        self.quote_label.config(text=f'"{quote["text"]}"\n— {quote["author"]}')
        self.data["history"].append(quote)
        self.update_history_list()
        self.save_quotes()

    def update_history_list(self):
        self.history_list.delete(0, tk.END)
        for q in self.data["history"]:
            self.history_list.insert(tk.END, f'"{q["text"]}" — {q["author"]}')

    # Методы для фильтрации, добавления новых цитат с проверкой на пустые строки и т.д.
    # ...

if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteApp(root)
    root.mainloop()