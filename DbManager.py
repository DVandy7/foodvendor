import csv
import sqlite3
import os
from sqlite3 import Error
from os import path


class DbManager:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = sqlite3.connect(self.db_name)
        
          
#CONNECTION OBJECT AS ATTRIBUTE
    
    def connect(self):    
        self.connection = sqlite3.connect(self.db_name)
    
    def disconnect(self):
        if self.connection:
            self.connection.close()

    def create_menu_table(self):
        self.conn = sqlite3.connect(':memory:')
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS menu (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT,
                item_name TEXT,
                description TEXT,
                price REAL,
                prep_time INTEGER,
                available INTEGER
        """)
        self.cursor.execute("SELECT * FROM menu")
        


        rows = self.cursor.fetchall()
        print(rows)

        conn.commit()
        conn.close()

# USER-RELATED METHODS  
    def insert_user(self, user_name, account, first_name, last_name, email, phone_num, password, emId, card_num, card_date, address, points, history)

    def update_customer_rewards(self, name, value):
        cur = self.connect().cursor()
        cur.execute(
            'UPDATE user SET reward_points = ? WHERE user_name = ?', (value, name))
        self.conn.commit()
        return cur.rowcount

    def update_customer_history(self, name, value):
        cur = self.connect().cursor()
        cur.execute(
            'UPDATE user SET order_history = ? WHERE user_name = ?', (value, name))
        self.conn.commit()
        return cur.rowcount

    def is_user_exist(self, user_name):
        cur = self.connect().cursor()
        cur.execute(
            'SELECT 1 FROM user WHERE user_name = ? LIMIT 1', (user_name,))
        return cur.fetchone() is not None

    def delete_user(self, user_name):
        cur = self.connect().cursor()
        cur.execute('DELETE FROM user WHERE user_name = ?', (user_name,))
        self.conn.commit()
        return cur.rowcount

    def clear_db(self) -> None:
        """Delete all rows from user and menu tables."""
        cur = self.connect().cursor()
        cur.execute('DELETE FROM menu')
        cur.execute('DELETE FROM user')
        self.conn.commit()

# MENU-RELATED METHODS

   # def display_daily_menu(self, category):

    def set_food_price(self, name, price):
        cur = self.connect().cursor()
        cur.execute(
            'UPDATE menu SET price = ? WHERE item_name = ?', (price, name))
        self.conn.commit()
        return cur.rowcount

    def set_food_category(self, name, category):
        cur = self.connect().cursor()
        cur.execute(
            'UPDATE menu SET category = ? WHERE item_name = ?', (category, name))
        self.conn.commit()
        return cur.rowcount

    def set_food_description(self, name, description):
        cur = self.connect().cursor()
        cur.execute(
            'UPDATE menu SET description = ? WHERE item_name = ?', (description, name))
        self.conn.commit()
        return cur.rowcount

    def set_food_availability(self, name, availability):
        val = 1 if availability else 0
        cur = self.connect().cursor()
        cur.execute(
            'UPDATE menu SET available = ? WHERE item_name = ?', (val, name))
        self.conn.commit()
        return cur.rowcount

    def set_food_name(self, old_name, new_name):
        cur = self.connect().cursor()
        cur.execute(
            'UPDATE menu SET item_name = ? WHERE item_name = ?', (new_name, old_name))
        self.conn.commit()
        return cur.rowcount

    def get_food_price(self, name):
        cur = self.connect().cursor()
        cur.execute('SELECT price FROM menu WHERE item_name = ?', (name,))
        row = cur.fetchone()
        return row[0] if row and row[0] is not None else None

    def get_food_time(self, name):
        cur = self.connect().cursor()
        cur.execute('SELECT prep_time FROM menu WHERE item_name = ?', (name,))
        row = cur.fetchone()
        return int(row[0]) if row and row[0] is not None else None

    def is_food_exist(self, name):
        cur = self.connect().cursor()
        cur.execute('SELECT 1 FROM menu WHERE item_name = ? LIMIT 1', (name,))
        return cur.fetchone() is not None

    def is_food_available(self, name):
        cur = self.connect().cursor()
        cur.execute(
            'SELECT available FROM menu WHERE item_name = ? LIMIT 1', (name,))
        row = cur.fetchone()
        return bool(row[0]) if row and row[0] is not None else False