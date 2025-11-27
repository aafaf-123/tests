from peewee import *

def connect():
    mysql_db = MySQLDatabase(
        'tesst',
        user='root',
        password='',
        host='localhost',
        port=3306,
        charset='utf8',
        use_unicode=True,
        collation='utf8_general_ci'
    )
    return mysql_db