import os
import base64
import sqlite3
import hashlib
import hmac

# database
database = sqlite3.connect("database.db")
cur = database.cursor()

# create table adress table
cur.execute("""CREATE TABLE IF NOT EXISTS adress_table(
             id int Primary key,
             title varchar, 
             IP_adress INT, 
             port INT)""")

# create table users
cur.execute("""CREATE TABLE IF NOT EXISTS users(
             id int Primary key,
             username varchar(255),
             password varchar(255)
            )
 """)

# Commands tables
# cur.execute("INSERT INTO users(username, password) VALUES(?, ?)", ('admin', 'root'))
# cur.execute("INSERT INTO users(id, username, password) VALUES(2, 'user', 'user')")
# cur.execute('DELETE FROM users(id, username, password)', ('NULL', 'admin', 'root'))

database.commit()
database.close()

# functions
def hash_password(password: str) -> tuple[bytes, bytes]:
    salt = os.urandom(16)
    hash_ = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        200_000
    )
    return hash_, salt

def verify_password(password: str, hash_: bytes, salt: bytes) -> bool:
    new_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        200_000
    )
    return hmac.compare_digest(new_hash, hash_)