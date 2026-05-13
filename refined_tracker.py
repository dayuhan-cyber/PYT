import os
import json
from tabulate import tabulate  # 使用 tabulate 模組來格式化表格輸出

class DataStorage:
    def __init__(self, filename="records.json"):
        self.filename = filename
        self.data_list = []
        self.load()

    def save(self):
        try:
            with open(self.filename, "w") as f:
                json.dump(self.data_list, f)
        except IOError as e:
            print(f"Error saving data: {e}")

    def load(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as f:
                    self.data_list = json.load(f)
            except (IOError, json.JSONDecodeError) as e:
                print(f"Error loading data: {e}")
                self.data_list = []

class Tracker:
    def __init__(self, storage: DataStorage):
        self.storage = storage

    def parse_entry(self, raw_data):
        try:
            parts = raw_data.split('/')
            if len(parts) != 3:
                raise ValueError("Invalid input format")
            return {"name": parts[0], "price": int(parts[1]), "category": parts[2]}
        except ValueError:
            return None

    def add_entry(self, raw_data):
        entry = self.parse_entry(raw_data)
        if entry:
            self.storage.data_list.append(entry)
            print("Entry added.")
        else:
            print("Invalid input. Please use the format: name/price/category")

    def show_entries(self):
        if not self.storage.data_list:
            print("No entries to show.")
            return
        headers = ["Name", "Price", "Category"]
        table = [[item["name"], item["price"], item["category"]] for item in self.storage.data_list]
        print(tabulate(table, headers=headers, tablefmt="grid"))

    def calculate_totals(self):
        total = sum(item['price'] for item in self.storage.data_list)
        category_totals = {}
        for item in self.storage.data_list:
            category_totals[item['category']] = category_totals.get(item['category'], 0) + item['price']
        return total, category_totals

    def display_totals(self, total, category_totals):
        print(f"\nTotal Spend: {total}")
        headers = ["Category", "Total"]
        table = [[category, total] for category, total in category_totals.items()]
        print("\nCategory Totals:")
        print(tabulate(table, headers=headers, tablefmt="grid"))

    def clear_all(self):
        confirm = input("Are you sure you want to clear all data? Type 'yes' to confirm: ")
        if confirm.lower() == "yes":
            self.storage.data_list.clear()
            if os.path.exists(self.storage.filename):
                os.remove(self.storage.filename)
            print("All data cleared.")
        else:
            print("Operation cancelled.")

def main():
    storage = DataStorage()
    tracker = Tracker(storage)
    print("Welcome to System v0.2 Build 2026")

    while True:
        cmd = input("> ")
        if cmd == "exit":
            storage.save()
            total, category_totals = tracker.calculate_totals()
            tracker.display_totals(total, category_totals)
            break
        elif cmd.startswith("add "):
            raw_data = cmd[4:]
            tracker.add_entry(raw_data)
        elif cmd == "show":
            tracker.show_entries()
        elif cmd == "clear_all":
            tracker.clear_all()

if __name__ == "__main__":
    main()