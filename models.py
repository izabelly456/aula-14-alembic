# models e o arquivo onde fica as classes
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

Base = declarative_base()

engine = create_engine('sqlite:///escola.db')

Session = sessionmaker(bind=engine)

session = Session()

#tabelas curso e alunos (1:n)
class Curso(Base):
    __tablename__ = 'cursos'
    id = Column(Integer, primary_key=True)
    nome = Column(String(100), nullable=False)
    carga_horaria = Column(Integer, nullable=False)
    descricao = Column(String(150))

    alunos = relationship('Aluno', back_populates='curso')

    def __repr__(self):
        return f"<Curso(id={self.id}, nome='{self.nome}', carga_horaria={self.carga_horaria})>"


class Aluno(Base):
    __tablename__ = 'alunos'
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)

    curso_id = Column(Integer, ForeignKey('cursos.id'))
    curso = relationship('Curso', backref='alunos')
    

def __repr__(self):
        return f"<Aluno(id={self.id}, nome='{self.nome}', email='{self.email}')>"