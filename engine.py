import json

class TinyDB:
    def __init__(self):
        self.tables = {}

    def create_table(self, name, columns):
        # columns: {'id': 'int', 'name': 'str'}
        if name in self.tables:
            print(f"Table {name} already exists.")
            return
        self.tables[name] = {"columns": columns, "rows": [], "index": {}}
        print(f"Table {name} created.")

    def insert(self, table_name, values):
        if table_name not in self.tables:
            return "Table not found"
        
        # Simple primary key check (assuming first col is PK)
        row_id = values[0]
        self.tables[table_name]["rows"].append(values)
        # Basic Indexing: Map the first column to its position
        self.tables[table_name]["index"][row_id] = len(self.tables[table_name]["rows"]) - 1
        return "Row inserted."

    def select(self, table_name):
        return self.tables.get(table_name, {}).get("rows", [])