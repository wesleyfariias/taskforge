"""Popular o banco com alguns dados."""
from .db import SessionLocal, Base, engine
from .models import Task

def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Task).count() == 0:
            db.add_all([
                Task(title="Configurar ambiente", description="Criar venv e instalar dependências"),
                Task(title="Ler README", description="Entender endpoints e rodar testes"),
                Task(title="Primeiro endpoint novo", description="Virá como task do tech lead"),
            ])
            db.commit()
            print("Banco populado com sucesso!")
        else:
            print("Já existem tasks no banco; nada a fazer.")
    finally:
        db.close()

if __name__ == "__main__":
    seed()
