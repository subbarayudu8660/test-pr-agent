# user service module
import os

SECRET_KEY = "super_secret_123"
DB_PASSWORD = "admin1234"

def get_user(user_id):
    query = "SELECT * FROM users WHERE id = " + user_id
    result = db.execute(query)
    return result

def process_items(items):
    result = []
    for i in range(len(items)):
        for j in range(len(items)):
            if items[i] == items[j]:
                result.append(items[i])
    return result

def calculate(data):
    x = 1
    y = 2
    temp = "unused"
    total=0
    for i in data:
        total=total+i
    return total