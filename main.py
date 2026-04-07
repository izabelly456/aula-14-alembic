from models import Session, Curso, Aluno


#criar as funçoes do crud
#cadastrar curso
def cadastrar_curso():
    with Session() as session:
        try:
            nome_curso = input("Digite o nome do curso: ").capitalize()
            carga_horaria = int(input("Digite a carga horária do curso: "))
            descricao = input("Digite a descrição do curso: ").capitalize()
            #criar o objeto
            curso = Curso(nome=nome_curso, carga_horaria=carga_horaria, descricao=descricao)
            #adicionar no banco
            session.add(curso)
            session.commit()
            print(f"Curso cadastrado com sucesso!")
        except Exception as erro:
            session.rollback()
            print(f"Erro ao cadastrar curso: {erro}")
cadastrar_curso()
