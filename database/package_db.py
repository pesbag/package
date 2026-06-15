from database.connection_db import ConnectionDb
connection=ConnectionDb()
class PackageDB:
    def __init__(self):
        pass
    def create_package(self,data):
        conn=connection.get_connection()
        cursor=conn.cursor()
        sql="INSERT INTO packages (description,destination_city,package_type,status,messenger_id) VALUES (%s,%s,%s,%s,%s)"
        values=(data["description"],data["destination_city"],data["package_type"],data["status"],data["messenger_id"])
        cursor.execute(sql,values)
        conn.commit()
        new_id=cursor.lastrowid
        cursor.close()
        conn.close()
        return new_id