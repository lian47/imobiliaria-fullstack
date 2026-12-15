import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent.parent / "iniciais" / "data" / "imobiliaria.db"

# print(DATABASE_PATH)
# print(DATABASE_PATH.exists())

def get_connection():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def create_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
            CREATE TABLE IF NOT EXISTS imoveis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                descricao TEXT,
                tipo_negocio TEXT NOT NULL,
                tipo_imovel TEXT NOT NULL,
                cidade TEXT NOT NULL,
                endereco TEXT,
                preco REAL NOT NULL,
                quartos INTEGER,
                banheiros INTEGER,
                area REAL,
                imagem TEXT
            )
        """)

    cursor.execute("""
            CREATE TABLE IF NOT EXISTS leads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL,
                telefone TEXT NOT NULL,
                mensagem TEXT,
                imovel_id INTEGER,
                data_contato TEXT NOT NULL
            )
        """)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_database()