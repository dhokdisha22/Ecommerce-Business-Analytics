
import sqlite3
from pathlib import Path

# Connect to the database
connection = sqlite3.connect("ecommerce.db")
cursor = connection.cursor()

# SQL query folder
query_folder = Path("sql/queries")

# Get all SQL files in order
sql_files = sorted(query_folder.glob("*.sql"))

# Run each SQL file
for sql_file in sql_files:

    print("\n" + "=" * 60)
    print(f"FILE: {sql_file.name}")
    print("=" * 60)

    with open(sql_file, "r", encoding="utf-8") as file:
        sql_code = file.read()

    statement = ""

    for line in sql_code.splitlines():
        statement += line + "\n"

        if sqlite3.complete_statement(statement):
            if statement.strip():
                cursor.execute(statement)

                if cursor.description:
                    columns = [column[0] for column in cursor.description]
                    print("\n", columns)

                    for row in cursor.fetchall():
                        print(row)

            statement = ""

connection.close()

print("\nAll SQL files executed successfully!")
