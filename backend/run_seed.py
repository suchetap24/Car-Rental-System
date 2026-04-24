import sqlite3

# Connect to your DB
conn = sqlite3.connect("E:\\car_rental_system\\backend\\car_rental.db")

# Read SQL file
with open("seed_data.sql", "r") as f:
    sql_script = f.read()

# Execute script
conn.executescript(sql_script)

conn.commit()
conn.close()

print("Seed data inserted successfully!")