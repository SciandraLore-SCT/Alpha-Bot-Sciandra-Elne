import sqlite3

DB = "./db/utenti.db"


def init_db():
    conn = sqlite3.connect(DB)
    db = conn.cursor()
    db.execute("""
        CREATE TABLE IF NOT EXISTS "utentiEpsw" (
            "id"          INTEGER NOT NULL,
            "nome_utente" TEXT NOT NULL UNIQUE,
            "password"    TEXT NOT NULL,
            PRIMARY KEY("id")
        )
    """)
    conn.commit()
    conn.close()


def crea_utente(nome, password):
    conn = sqlite3.connect(DB)
    db = conn.cursor()
    try:
        db.execute(
            "INSERT INTO utentiEpsw (nome_utente, password) VALUES (?, ?)",
            (nome, password)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:   
        return False
    finally:
        conn.close()


def verifica(nome, password):
    conn = sqlite3.connect(DB)
    db = conn.cursor()
    try:
        db.execute(
            "SELECT id FROM utentiEpsw WHERE nome_utente = ? AND password = ?",
            (nome, password)
        )
        riga = db.fetchone()
    finally:
        conn.close()
    return riga is not None


if __name__ == "__main__":     ## se viene eseguito come .py da terminale permette l'aggiunta di nuovi utenti 
    init_db()
    nome = input("Nuovo utente: ")
    pwd = input("Password: ")
    print("Creato" if crea_utente(nome, pwd) else "Utente già esistente")