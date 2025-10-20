import pymysql
conexao = pymysql.connect(
    host= "localhost",
    user= "root",
    passwd= "",
    database= "fundbd"
)

cursor = conexao.cursor()
cursor.execute("CREATE TABLE notas(pass VARCHAR(255))")
