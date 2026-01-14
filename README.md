Simple Python RDBMS
A lightweight, from-scratch Relational Database Management System built in Python. 
This project was developed as a technical challenge to demonstrate core database concepts including storage engines, indexing, and SQL parsing.
Features
SQL-like REPL: Interactive command-line interface.

Data Types: Support for Strings and Integers.

Indexing: Hash-based indexing for fast primary key lookups.

Persistence: (Mention if you save to a JSON/CSV file or if it's currently In-Memory).

Operations: Full CRUD (Create, Read, Update, Delete) support.

Joins: Inner join functionality between two tables.

Architecture
I designed the system using a layered approach:

Interface Layer (REPL): Handles user input and displays results.

Parser Layer: Uses Regex to translate string commands into internal function calls.

Engine Layer: Manages the logic for row insertion, table creation, and filtering.

Storage Layer: Data is stored in [Python dictionaries/JSON files] for efficient retrieval.

Why Python?
I chose Python for its high-level data structures (dictionaries and lists), which allowed me to focus on the logic of relational algebra and indexing rather than low-level memory management.

How to Run
Clone the repository:
git clone https://github.com/your-username/your-repo-name.git
Navigate to the directory:
cd your-repo-name
Run the REPL:
python repl.py

Design Trade-offs & LimitationsParser: 
To keep the focus on the engine, the parser is strict. Commands must follow the specific syntax provided in the documentation.
Concurrency: This version is single-threaded and does not support multiple simultaneous users.
Indexing: Currently uses Hash Maps ($O(1)$ complexity), which is great for equality checks but not as efficient as B-Trees for range queries (e.g., WHERE age > 20).
Testing the Web App
The included trivial web app (built with Flask/FastAPI) demonstrates the DB in action.
Run python web_app.py.
Visit http://localhost:5000 to see CRUD operations via a browser.
