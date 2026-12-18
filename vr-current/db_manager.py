import sqlite3

DB = "./utenti.db"

'''
Idea di base rendere questo file un vero proprio "manager"
che venga richiamato dal server e poi richiama a sua volta altri file 
che portino a termine l'auth e altre cose lavorando sui DB, e magari 
che ci lavori proprio lui? insomma che il tutto abbia una paevenza di 'sicurezza? possibile?

quindi insomma, questo è solo il file che "esegue" per adesso altri file che sono più che specifichi 
ovvero una "libreria" dedicata solo a fare l'autentificazione e alla creazione del db "utenti"
n'altra dedicata solo per fare il controllo degli oggetti riconosciuti grazie ai sensori di prossimità (n'altra possibile idea difficile ma pur sempre possibile)

'''


def init_db():
    conn = sqlite3.connect(DB)
    db = conn.cursor()
    db.execute("""
        CREATE TABLE IF NOT EXISTS "utentiEpsw" (
            "id"          INTEGER NOT NULL,
            "nome_utente" TEXT NOT NULL UNIQUE,
            "password"    TEXT NOT NULL,
            PRIMARY KEY("id")
        );

        CREATE TABLE IF NOT EXISTS log(
            idLog INTEGER NOT NULL,
            data TEXT DEFAULT (datetime('now', 'localtime')) NOT NULL,
            nome TEXT NOT NULL,
            psw TEXT NOT NULL,
            riuscito BLOB NOT NULL,
            idUtente INTEGER,
            PRIMARY KEY(idLog AUTOINCREMENT),
            FOREIGN KEY(idUtente) REFERENCES utentiEpsw(id)
            ON UPDATE CASCADE
            ON DELETE SET NULL
        );
        
        INSERT INTO utentiEpsw (nome_utente, password) VALUES ('nick', '789456123'),('sciolla', 'sciolla1');
        --- inserimento dei due admin predefiniti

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
        id = db.fetchone()
        log_accessi(nome, password, id)
    finally:
        conn.close()
    return id

def log_accessi(nome, password, id):

    conn = sqlite3.connect(DB)
    db = conn.cursor()
    try:
        if id == None:
            db.execute(
                "INSERT INTO log (nome, psw, riuscito, idUtente) VALUES (?, ?, ?, ?)", (nome, password, False, None)
            )
        else:
            db.execute(
                "INSERT INTO log (nome, psw, riuscito, idUtente) VALUES (?, ?, ?, ?)", (nome, password, True, id)
            )
    finally:
        conn.close()


if __name__ == "__main__":     ## se viene eseguito come .py da terminale permette l'aggiunta di nuovi utenti 
    init_db()
    nome = input("Nuovo utente: ")
    pwd = input("Password: ")
    print("Creato" if crea_utente(nome, pwd) else "Utente già esistente")