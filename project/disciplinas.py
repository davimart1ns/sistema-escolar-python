import pymysql
conexao = pymysql.connect(
    host= "localhost",
    user= "root",
    passwd= "",
    database= "fundbd"
)

cursor = conexao.cursor()
cursor.execute("CREATE TABLE disciplinas(pass VARCHAR(255))")
