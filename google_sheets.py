import os
from google.oauth2 import service_account
from googleapiclient.discovery import build

class GoogleSheets:
    """
    Класс для управления Google Таблицами.
    Реализует требования ТЗ по ООП и CRUD-операциям.
    """
    
    def __init__(self, credentials_path, spreadsheet_id):
        print(f"[LOG] Инициализация объекта класса GoogleSheets...")
        self.scopes = ['https://www.googleapis.com/auth/spreadsheets']
        try:
            self.credentials = service_account.Credentials.from_service_account_file(
                credentials_path, scopes=self.scopes)
            self.service = build('sheets', 'v4', credentials=self.credentials)
            self.spreadsheet_id = spreadsheet_id
            print(f"[LOG] ООП: Экземпляр класса создан. Авторизация успешна.")
        except Exception as e:
            print(f"[ERROR] Ошибка инициализации: {e}")
            raise

    def write_range(self, range_name, values):
        """CRUD: UPDATE / CREATE — Запись данных в диапазон"""
        print(f"[LOG] CRUD Вызов: Запись данных в {range_name}...")
        body = {'values': values}
        result = self.service.spreadsheets().values().update(
            spreadsheetId=self.spreadsheet_id,
            range=range_name,
            valueInputOption='USER_ENTERED',
            body=body
        ).execute()
        print(f"[LOG] CRUD Успех: Данные обновлены.")
        return result

    def read_range(self, range_name):
        """CRUD: READ — Чтение данных из таблицы"""
        print(f"[LOG] CRUD Вызов: Чтение данных из {range_name}...")
        result = self.service.spreadsheets().values().get(
            spreadsheetId=self.spreadsheet_id, range=range_name).execute()
        return result.get('values', [])

    def clear_data(self, range_name):
        """CRUD: DELETE — Очистка указанного диапазона"""
        print(f"[LOG] CRUD Вызов: Удаление данных из {range_name}...")
        return self.service.spreadsheets().values().clear(
            spreadsheetId=self.spreadsheet_id, range=range_name).execute()

    def apply_full_formatting(self, sheet_id=0):
        """
        ТРЕБОВАНИЕ ТЗ: Автоматическое форматирование.
        Реализовано: Цвета, Шрифты, Объединение ячеек.
        """
        print(f"[LOG] ФОРМАТИРОВАНИЕ: Начало процесса оформления отчета...")
        requests = [
            # 1. ОБЪЕДИНЕНИЕ ячеек для главного заголовка (A1:D1)
            {
                "mergeCells": {
                    "range": {"sheetId": sheet_id, "startRowIndex": 0, "endRowIndex": 1, "startColumnIndex": 0, "endColumnIndex": 4},
                    "mergeType": "MERGE_ALL"
                }
            },
            # 2. СТИЛЬ (Цвет фона и Шрифты) для главного заголовка
            {
                "repeatCell": {
                    "range": {"sheetId": sheet_id, "startRowIndex": 0, "endRowIndex": 1},
                    "cell": {
                        "userEnteredFormat": {
                            "backgroundColor": {"red": 0.0, "green": 0.0, "blue": 0.0}, # Черный
                            "horizontalAlignment": "CENTER",
                            "textFormat": {"foregroundColor": {"red": 1.0, "green": 1.0, "blue": 1.0}, "bold": True, "fontSize": 14}
                        }
                    },
                    "fields": "userEnteredFormat(backgroundColor,textFormat,horizontalAlignment)"
                }
            },
            # 3. СТИЛЬ (Цвет фона и Шрифты) для шапки таблицы
            {
                "repeatCell": {
                    "range": {"sheetId": sheet_id, "startRowIndex": 1, "endRowIndex": 2},
                    "cell": {
                        "userEnteredFormat": {
                            "backgroundColor": {"red": 0.1, "green": 0.4, "blue": 0.8}, # Синий
                            "horizontalAlignment": "CENTER",
                            "textFormat": {"foregroundColor": {"red": 1.0, "green": 1.0, "blue": 1.0}, "bold": True}
                        }
                    },
                    "fields": "userEnteredFormat(backgroundColor,textFormat,horizontalAlignment)"
                }
            }
        ]
        self.service.spreadsheets().batchUpdate(
            spreadsheetId=self.spreadsheet_id, body={'requests': requests}).execute()
        print(f"[LOG] ФОРМАТИРОВАНИЕ: Стили (цвета, шрифты, объединение) применены успешно.")