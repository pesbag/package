import mysql.connector
class ConnectionDb:
    def __init__(self):
        self.host = "localhost",
        self.port = 3306,
        self.user = "root",
        self.password = "secret"

    def setup(self):
        conn=mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password="secret"
        )
        cursor=conn.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS package_db")
        cursor.execute("USE package_db")
        cursor.close()
        conn.close()

    def get_connection(self):
        conn = mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password="secret",
            database="package_db"
        )
        return conn

    def create_table(self):
        conn=self.get_connection()
        cursor=conn.cursor()
        sql="""CREATE TABLE IF NOT EXISTS packages(
               id INT PRIMARY KEY AUTO_INCREMENT,
               description VARCHAR(100) NOT NULL,
               destination_city VARCHAR(50) NOT NULL,
               package_type VARCHAR(50) NOT NULL,
               status ENUM('regular','heavy','document','express'),
               messenger_id INT DEFAULT NULL
        )"""
        cursor.execute(sql)
        print("Tabel packages created successfully")
        conn.commit()
        sql="""CREATE TABLE IF NOT EXISTS couriers(
               id INT PRIMARY KEY AUTO_INCREMENT,
               name VARCHAR(50) NOT NULL,
               phone VARCHAR(20) UNIQUE NOT NULL,
               is_active BOOLEAN DEFAULT True,
               total_deliveries INT DEFAULT 0  
        )"""
        cursor.execute(sql)
        print("Tabel couriers created successfully")
        conn.commit()
        cursor.close()
        conn.close()