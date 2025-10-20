# importando a biblioteca pymysql
import pymysql

# criando a conexão com o servidor

conexao = pymysql.connect(
    host='localhost',
    user='root',
    password='',
    database='fundbd'
)
cursor = conexao.cursor()


# função para cadastrar aluno
def cadastrar_aluno(nome, matricula, nascimento):
    cursor.execute('''
    INSERT INTO alunos (nome, matricula, nascimento)
    VALUES (%s, %s, %s)
    ''', (nome, matricula, nascimento))
    conexao.commit()
    print('Aluno cadastrado com êxito!')


# função para cadastrar disciplina
def cadastrar_disciplina(nome, codigo):
    cursor.execute('''
    INSERT INTO disciplinas (nome, codigo)
    VALUES (%s, %s)
    ''', (nome, codigo))
    conexao.commit()
    print('Disciplina cadastrada com êxito!')


# função para registrar nota
def registra_nota(id_aluno, id_disciplina, p1, p2, p3):
    cursor.execute('''
    INSERT INTO notas (id_aluno, id_disciplina, p1, p2, p3)
    VALUES (%s, %s, %s, %s, %s)
    ''', (id_aluno, id_disciplina, p1, p2, p3))
    conexao.commit()
    print('Nota registrada com êxito!')


# função para mostrar o boletim do aluno
def gera_boletim(id_aluno):
    cursor.execute('''
    SELECT disciplinas.nome, notas.p1, notas.p2, notas.p3
    FROM notas
    JOIN disciplinas ON notas.id_disciplina = disciplinas.id
    WHERE notas.id_aluno = %s
    ''', (id_aluno,))
    boletim = cursor.fetchall()
    if boletim:
        print(f'\nBoletim do Aluno (ID: {id_aluno}): ')
        print(f"{'-'*25}+{'-'*6}+{'-'*6}+{'-'*6}+{'-'*7}+")
        print(f'|{"DISCIPLINA":^24}| {"P1":^5}| {"P2":^5}| {"P3":^5}| {"Média":^6}|')
        for disciplina, p1, p2, p3 in boletim:
            media = (p1+ p2+ p3) / 3
            print(f"{'-' * 25}+{'-' * 6}+{'-' * 6}+{'-' * 6}+{'-' * 7}+")
            print(f'|{disciplina:^24}| {p1:^5}| {p2:^5}| {p3:^5}| {media:^6.2f}|')
        print(f"{'-' * 25}+{'-' * 6}+{'-' * 6}+{'-' * 6}+{'-' * 7}+")
    else:
        print('Nenhuma nota encontrada para este aluno')


# função para listar alunos
def listar_alunos():
    cursor.execute('SELECT * FROM alunos')
    alunos = cursor.fetchall()
    if not alunos:
        print('Nenhum aluno cadastrado.')
    else:
        print("\nLista de Alunos: ")
        print(f'+----+{"-"*25}+{"-"*20}+{"-"*25}+')
        print(f'|{"ID":^4}| {"Nome":^24}| {"Matrícula":^19}| {"Data de Nascimento":^24}|')
        for aluno in alunos:
            print(f'+----+{"-" * 25}+{"-" * 20}+{"-" * 25}+')
            print(f"|{aluno[3]:^4}| {aluno[0]:^24}| {aluno[1]:^19}| {aluno[2]:^24}|")
        print(f'+----+{"-" * 25}+{"-" * 20}+{"-" * 25}+')


# função para listar disciplinas
def listar_disciplinas():
    cursor.execute('SELECT * FROM disciplinas')
    disciplinas = cursor.fetchall()
    if not disciplinas:
        print('Nenhuma Disciplina cadastrada.')
    else:
        print("\nLista de Disciplinas: ")
        print(f'+----+{"-" * 25}+{"-" * 20}+')
        print(f'|{"ID":^4}| {"Nome":^24}| {"Codigo":^19}|')
        for disciplina in disciplinas:
            print(f'+----+{"-" * 25}+{"-" * 20}+')
            print(f"|{disciplina[2]:^4}| {disciplina[0]:^24}| {disciplina[1]:^19}|")
        print(f'+----+{"-" * 25}+{"-" * 20}+')

# função para listar notas de um aluno
def listar_nota(id_aluno):
    cursor.execute('''
    SELECT disciplinas.nome, notas.p1, notas.p2, notas.p3
    FROM notas 
    JOIN disciplinas ON notas.id_disciplina = disciplinas.id
    WHERE notas.id_aluno = %s
    ''', (id_aluno,))
    notas = cursor.fetchall()
    if not notas:
        print('Nenhuma nota cadastrada.')
    else:
        print(f'\nNotas do Aluno (ID: {id_aluno}): ')
        for nota in notas:
            print(f'Disciplina: {nota[0]}, P1: {nota[1]}, P2: {nota[2]}, P3: {nota[3]}')


# função para pesquisar aluno por ID
def pesquisar_aluno(id_aluno):
    cursor.execute('SELECT * FROM alunos WHERE id = %s', (id_aluno,))
    aluno = cursor.fetchone()
    if aluno:
        print(f'\nAluno encontrado: ')
        print(f'ID: {aluno[3]}, Nome: {aluno[0]}, Matrícula: {aluno[1]}, Data de nascimento: {aluno[2]}')
    else:
        print('Aluno não encontrado.')


# função para alterar aluno
def alterar_aluno(id_aluno, nome, matricula, nascimento):
    cursor.execute('SELECT * FROM alunos WHERE id = %s', (id_aluno,))
    aluno = cursor.fetchone()
    if not aluno:
        print('Aluno não encontrado.')

    else:
        cursor.execute('''
        UPDATE alunos 
        SET nome = %s, matricula = %s, nascimento = %s 
        WHERE id = %s
        ''', (nome, matricula, nascimento, id_aluno))
        conexao.commit()
        print('Dados do alunos atualizados com êxito!')


# função para deletar aluno
def deletar_aluno(id_aluno):
    try:
        #verificar se o ID do aluno é valido
        if not isinstance(id_aluno, int) or id_aluno <= 0:
            print('ID do aluno é inválido. Deve ser um número inteiro positivo.')
            return
        #verificar se o aluno existe
        cursor.execute('SELECT * FROM alunos WHERE id = %s', (id_aluno,))
        if not cursor.fetchone():
            print('Aluno não encontrado.')
            return

        # excluir o aluno (as notas serão excluidas automaticamente devido ao ON DELETE CASCADE)
        cursor.execute('DELETE FROM alunos WHERE id = %s', (id_aluno,))
        conexao.commit()
        print('Aluno deletado com êxito!')
    except pymysql.Error as e:
        print(f'Erro no banco de dados: {e}')
    except Exception as e:
        print(f'Erro ao deletar aluno: {e}')


def menu():
    while True:
        print(
            '''
    ************************************
    *               MENU               *
    ************************************
    * 1.    Cadastrar Aluno            *
    * 2.    Cadastrar Disciplina       *
    * 3.    Registrar Nota             *
    * 4.    Boletim                    *
    * 5.    Listar Alunos              *
    * 6.    Listar Disciplinas         *
    * 7.    Listar Notas de um Aluno   *
    * 8.    Pesquisar Aluno por ID     *
    * 9.    Alterar Aluno              *
    * 10.   Deletar Aluno              *
    * 11.   Quit                       *

    ************************************
            ''')
        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            nome = input(str('Nome do aluno: '))
            matricula = input('Matrícula: ')
            nascimento = input('Data de Nascimento (AAAA-MM-DD): ')
            cadastrar_aluno(nome, matricula, nascimento)

        elif opcao == '2':
            nome = input('Nome da disciplina: ')
            codigo = input('Código da disciplina: ')
            cadastrar_disciplina(nome, codigo)

        elif opcao == '3':
            id_aluno = int(input('ID do aluno: '))
            id_disciplina = input('ID da disciplina: ')
            p1 = float(input('Nota p1: '))
            p2 = float(input('Nota p2: '))
            p3 = float(input('Nota p2: '))
            registra_nota(id_aluno, id_disciplina, p1, p2, p3)

        elif opcao == '4':
            id_aluno = int(input('ID do aluno: '))
            gera_boletim(id_aluno)

        elif opcao == '5':
            listar_alunos()

        elif opcao == '6':
            listar_disciplinas()

        elif opcao == '7':
            id_aluno = int(input('ID do aluno: '))
            listar_nota(id_aluno)

        elif opcao == '8':
            id_aluno = int(input('ID do aluno: '))
            pesquisar_aluno(id_aluno)

        elif opcao == '9':
            id_aluno = int(input('ID do aluno: '))
            nome = input('Novo nome: ')
            matricula = input('Nova matricula: ')
            nascimento = input('Nova data de nascimento (AAAA-MM-DD): ')
            alterar_aluno(id_aluno, nome, matricula, nascimento)

        elif opcao == '10':
            id_aluno = int(input('ID do aluno: '))
            deletar_aluno(id_aluno)

        elif opcao == '11':
            print('Finalizando o sistema...')
            break
        else:
            print('Opção inválida. Tente novamente.')


# executar o menu
menu()

# fechar conexão
conexao.close()























