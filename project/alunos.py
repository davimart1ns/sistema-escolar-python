import pymysql
conexao = pymysql.connect(
    host= "localhost",
    user= "root",
    passwd= "",
    database= "fundbd"
)

cursor = conexao.cursor()
cursor.execute("ALTER TABLE notas ADD CONSTRAINT fk_aluno FOREIGN KEY (id_aluno) REFERENCES alunos(id) ON DELETE CASCADE")