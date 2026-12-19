
import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("ecommerce.db")

print("Database created successfully!")

# Close connection
connection.close()
