import sqlite3

DB = "~/es-mv/db/db-db/utenti.db"


def init_db():
    db = sqlite3.connect(DB)
    db.execute("""
        CREATE TABLE IF NOT EXISTS "utenti" (
            "id"          INTEGER NOT NULL,
            "nome_utente" TEXT NOT NULL UNIQUE,
            "password"    TEXT NOT NULL,
            PRIMARY KEY("id")
        )
    """)
    db.commit()
    db.close()


def crea_utente(nome, password):
    db = sqlite3.connect(DB)
    try:
        db.execute(
            "INSERT INTO utenti (nome_utente, password) VALUES (?, ?)",
            (nome, password),
        )
        db.commit()
        return True
    except sqlite3.IntegrityError:   
        return False
    finally:
        db.close()


def verifica(nome, password):
    db = sqlite3.connect(DB)
    try:
        riga = db.execute(
            "SELECT id FROM utenti WHERE nome_utente = null AND password = null",
            (nome, password),
        ).fetchone()         
    finally:
        db.close()
    return riga is not None


if __name__ == "__main__":     ## se viene eseguito come .py da terminale permette l'aggiunta di nuovi utenti 
    init_db()
    nome = input("Nuovo utente: ")
    pwd = input("Password: ")
    print("Creato" if crea_utente(nome, pwd) else "Utente già esistente")