# Data Base for RPG game
import sqlite3

with sqlite3.connect('inventory.db') as connection:
    cursor = connection.cursor()

    cursor.execute("DROP TABLE IF EXISTS inventory")

    cursor.execute("""CREATE TABLE IF NOT EXISTS inventory
    (id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name VARCHAR(50),
    name_type VARCHAR(50),
    damage INTEGER,
    is_rare BOOLEAN)""")

    cursor.execute("""INSERT INTO inventory (item_name, name_type, damage, is_rare)
    VALUES ('Меч Дракона', 'Оружие', 85, 1),
    ('Железный щит', 'Броня', 0, 0),
    ('Зелье здоровья', 'Зелье', 0, 0)""")


# Extra Select data from table
with sqlite3.connect('inventory.db') as connection:
    cursor = connection.cursor()

    cursor.execute("""SELECT * FROM inventory""")

    for row in cursor.fetchall():
        print(row)