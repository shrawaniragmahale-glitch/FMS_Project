import oracledb

oracledb.init_oracle_client(
    lib_dir=r"C:\oracle\instantclient_19\instantclient_19_30"
)

connection = oracledb.connect(
    user="fms_user",
    password="fms123",
    dsn="localhost/XE"
)

cursor = connection.cursor()
cursor.execute("SELECT * FROM farmers")

for row in cursor:
    print(row)

cursor.close()
connection.close()