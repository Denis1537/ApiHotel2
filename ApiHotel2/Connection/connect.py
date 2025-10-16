from peewee import *
def connect():
    mysql_db = MySQLDatabase('rybin_api_hotel',
                             user='rybin_api_hotel',
                             password='111111',
                             host='10.11.13.118',
                             port=3306)
    return mysql_db


if __name__ == "__main__":
    print(connect().connect())