import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

DATA_FILE = 'movies.json'

# Загрузка данных из файла
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

# Сохранение данных в файл
def save_data():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(movies, f, ensure_ascii=False, indent=4)

# Проверка корректности ввода
def validate_input():
    name = entry_name.get().strip()
    genre = entry_genre.get().strip()
    year = entry_year.get().strip()
    rating = entry_rating.get().strip()

    if not name or not genre or not year or not rating:
        messagebox.showwarning("Ошибка", "Заполните все поля")
        return None

    # Проверка года
    if not year.isdigit():
        messagebox.showwarning("Ошибка", "Год должен быть числом")
        return None

    # Проверка рейтинга
    try:
        rating_value = float(rating)
        if not (0 <= rating_value <= 10):
            messagebox.showwarning("Ошибка", "Рейтинг должен быть от 0 до 10")
            return None
    except ValueError:
        messagebox.showwarning("Ошибка", "Рейтинг должен быть числом")
        return None

    return {
        "name": name,
        "genre": genre,
        "year": int(year),
        "rating": rating_value
    }

# Добавление фильма
def add_movie():
    movie = validate_input()
    if movie:
        movies.append(movie)
        tree.insert('', tk.END, values=(movie['name'], movie['genre'], movie['year'], movie['rating']))
        clear_entries()
        save_data()

# Очистка полей ввода
def clear_entries():
    entry_name.delete(0, tk.END)
    entry_genre.delete(0, tk.END)
    entry_year.delete(0, tk.END)
    entry_rating.delete(0, tk.END)

# Загрузка данных при запуске
movies = load_data()

# Создание основного окна
root = tk.Tk()
root.title("Movie Library")

# Поля ввода
frame_form = tk.Frame(root)
frame_form.pack(padx=10, pady=10)

tk.Label(frame_form, text="Название:").grid(row=0, column=0, padx=5, pady=5)
entry_name = tk.Entry(frame_form)
entry_name.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Жанр:").grid(row=0, column=2, padx=5, pady=5)
entry_genre = tk.Entry(frame_form)
entry_genre.grid(row=0, column=3, padx=5, pady=5)

tk.Label(frame_form, text="Год выпуска:").grid(row=1, column=0, padx=5, pady=5)
entry_year = tk.Entry(frame_form)
entry_year.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Рейтинг:").grid(row=1, column=2, padx=5, pady=5)
entry_rating = tk.Entry(frame_form)
entry_rating.grid(row=1, column=3, padx=5, pady=5)

# Кнопка добавления
btn_add = tk.Button(root, text="Добавить фильм", command=add_movie)
btn_add.pack(pady=5)

# Фильтрация
frame_filter = tk.Frame(root)
frame_filter.pack(padx=10, pady=10)

tk.Label(frame_filter, text="Фильтр по жанру:").grid(row=0, column=0, padx=5)
entry_filter_genre = tk.Entry(frame_filter)
entry_filter_genre.grid(row=0, column=1, padx=5)

tk.Label(frame_filter, text="по году:").grid(row=0, column=2, padx=5)
entry_filter_year = tk.Entry(frame_filter)
entry_filter_year.grid(row=0, column=3, padx=5)

def apply_filter():
    genre_filter = entry_filter_genre.get().strip().lower()
    year_filter = entry_filter_year.get().strip()

    # Очистить таблицу
    for item in tree.get_children():
        tree.delete(item)

    for movie in movies:
        if genre_filter and genre_filter not in movie['genre'].lower():
            continue
        if year_filter and str(movie['year']) != year_filter:
            continue
        tree.insert('', tk.END, values=(movie['name'], movie['genre'], movie['year'], movie['rating']))

btn_filter = tk.Button(frame_filter, text="Применить фильтр", command=apply_filter)
btn_filter.grid(row=0, column=4, padx=5)

# Таблица для отображения фильмов
columns = ('Название', 'Жанр', 'Год', 'Рейтинг')
tree = ttk.Treeview(root, columns=columns, show='headings')
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)

tree.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Загрузка существующих данных
for movie in movies:
    tree.insert('', tk.END, values=(movie['name'], movie['genre'], movie['year'], movie['rating']))

# Обработка закрытия окна — сохранение данных
def on_closing():
    save_data()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)

root.mainloop()
