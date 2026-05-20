import tkinter as tk
from tkinter import messagebox
import random
from datetime import datetime
from google_sheets import GoogleSheets

# === ТРЕБОВАНИЯ ДЗ: КОНФИГУРАЦИЯ ===
CRED_PATH = "credentials.json" 
# ID твоей таблицы вставлен:
SPREADSHEET_ID = "1L_HR-7BGUgjd3fWTzK6zauZCapJJS7-CKA7sTE2rxzQ" 

class VibeCoderSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("VibeCoder ДЗ: Автоматизация")
        self.root.geometry("450x350")
        self.root.configure(bg="#f8f9fa")

        print("[LOG] Симулятор: Приложение Tkinter запущено.")

        # Заголовок интерфейса
        tk.Label(root, text="Генератор отчетов VibeCoder", 
                 font=("Helvetica", 16, "bold"), bg="#f8f9fa", pady=20).pack()
        
        # Кнопка запуска
        self.btn = tk.Button(root, text="ЗАПУСТИТЬ АВТОМАТИЗАЦИЮ", 
                             command=self.execute_homework_logic, 
                             bg="#4bd58f", fg="white", font=("Arial", 10, "bold"),
                             padx=25, pady=12, relief="flat", cursor="hand2")
        self.btn.pack(pady=15)

        # Поле статуса для логирования в GUI
        self.status = tk.Label(root, text="Статус: Ожидание команды...", bg="#f8f9fa", fg="#6c757d")
        self.status.pack(pady=20)

    def execute_homework_logic(self):
        try:
            print("\n" + "="*40)
            print("[LOG] НАЧАЛО ВЫПОЛНЕНИЯ ЗАДАНИЯ")
            self.status.config(text="Статус: Выполнение ТЗ...", fg="#007bff")
            self.root.update()

            # 1. Использование ООП-модуля
            gs = GoogleSheets(CRED_PATH, SPREADSHEET_ID)

            # 2. Генерация СЛУЧАЙНЫХ данных (Требование 4)
            print("[LOG] СИМУЛЯЦИЯ: Генерация случайных строк...")
            title_row = [["СВОДНЫЙ ОТЧЕТ ПО ПРОДАЖАМ VIBECODER", "", "", ""]]
            table_header = [["Дата", "Услуга", "Стоимость", "Статус"]]
            
            services = ["Разработка бота", "Настройка GetCourse", "Сайт на WordPress", "Автоматизация n8n"]
            statuses = ["Выполнено", "Оплачено", "В работе"]
            
            random_rows = []
            for _ in range(5):
                random_rows.append([
                    datetime.now().strftime("%d.%m.%Y"),
                    random.choice(services),
                    f"{random.randint(20000, 100000)} руб.",
                    random.choice(statuses)
                ])

            full_report_data = title_row + table_header + random_rows

            # 3. CRUD: UPDATE (Запись в таблицу)
            gs.write_range("Лист1!A1:D7", full_report_data)

            # 4. ФОРМАТИРОВАНИЕ (Цвета, Шрифты, Объединение)
            gs.apply_report_style = gs.apply_full_formatting(0)

            print("[LOG] КОНЕЦ ВЫПОЛНЕНИЯ ЗАДАНИЯ")
            print("="*40 + "\n")

            self.status.config(text="Статус: Все требования ТЗ соблюдены!", fg="#28a745")
            messagebox.showinfo("ДЗ Выполнено", "Отчет создан!\nЛогирование в терминале подтверждает соблюдение ТЗ.")

        except Exception as e:
            print(f"[ERROR] Ошибка при выполнении: {e}")
            self.status.config(text="Статус: Ошибка!", fg="#dc3545")
            messagebox.showerror("Ошибка", f"Произошла ошибка: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = VibeCoderSimulator(root)
    root.mainloop()