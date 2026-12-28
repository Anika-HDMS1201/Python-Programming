user_table_create = """
CREATE TABLE IF NOT EXISTS Users(
user_id integer primary key autoincrement,
username text,
email text,
phone text,
balance real,
password text)
"""
insert_user_table_data = """
INSERT INTO Users(username, email, phone, balance, password) VALUES (?, ?, ?, ?, ?)
"""