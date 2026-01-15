import mysql.connector
def get_connection():
    return mysql.connector.connect(
        host='localhost',
        port=3306,
        user='root',
        password='navn33t@123',
        database='semantic_search',
        auth_plugin='mysql_native_password'

    )