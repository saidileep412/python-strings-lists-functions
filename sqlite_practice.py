import sqlite3

conn = sqlite3.connect("practice.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS employees(
id INTEGER PRIMARY KEY,name TEXT,department TEXT,salary REAL
)
""")

conn.execute("""
INSERT OR IGNORE INTO employees(id,name, department,salary)
VALUES(101, 'nani', 'it', 20000)
""")

conn.execute("""
INSERT OR IGNORE INTO employees(id,name ,department,salary)
VALUES(102, 'ravi', 'hr', 30000)
""")
conn.execute("""
INSERT OR IGNORE INTO employees(id,name, department,salary)
VALUES(103, 'mani', 'cam', 40000)
""")

print("employee reocrd inserted sucessfully")
cursor = conn.execute("SELECT * FROM employees")

records = cursor.fetchall()

print("\nEmployee Records:")

for employee in records:
    print(employee)
try:
    conn.execute("""
    INSERT INTO employees VALUES (?, ?, ?, ?)
    """, ("101", "kiran", "it", 25000))

    conn.commit()

except sqlite3.IntegrityError:
    print("\nError: Employee ID already exists.")

conn.commit()

conn.close()