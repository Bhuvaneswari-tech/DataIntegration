import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users(id INT, name TEXT)")
conn.execute("INSERT INTO users VALUES(1, 'Anita')")
for row in conn.execute("SELECT * FROM users"):
    print(row)
