import sqlite3
con=sqlite3.connect("inventory.db")
cur=con.execute(''' create table if not exists users(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fullname varchar(20)  not null,
                password varchar(20)  not null,
                email varchar(20) unique not null,
                contact varchar(20)  not null,
                address varchar(20)  not null,
                remark varchar(20)  not null
                )''')