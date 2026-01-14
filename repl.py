from engine import TinyDB

db = TinyDB()

print("Welcome to PythonDB REPL. Type 'exit' to quit.")
while True:
    cmd = input("sql> ").strip()
    if cmd == "exit":
        break
    
    # Very basic parser
    parts = cmd.split()
    if not parts: continue

    if parts[0].upper() == "CREATE":
        # Simplified: CREATE TABLE users id name
        db.create_table(parts[2], parts[3:])
    elif parts[0].upper() == "SELECT":
        # Simplified: SELECT * FROM users
        print(db.select(parts[3]))