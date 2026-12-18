# Alpha Bot – Sciandra Elne

Controllo remoto di un **AlphaBot** (robot basato su Raspberry Pi) da PC, con connessione TCP e login con nome utente e password. Il robot si ferma da solo quando i sensori a infrarossi frontali rilevano un ostacolo.

## Funzionalità

- Movimento del robot: avanti, indietro, sinistra, destra, stop
- Regolazione della velocità
- Server TCP sul robot e client sul PC, comandi con i tasti WASD
- Login con database SQLite (massimo 3 tentativi)
- Blocco di sicurezza: con un ostacolo davanti il robot non va avanti né arrota

## Struttura del progetto

```
Alpha-Bot-Sciandra-Elne/
├── Librerie/
│   └── libAB.py          # classe AlphaBot (motori e sensori)
├── Essenziali/
│   └── movimento2.py     # test: percorso fisso
├── vr-current/
│   ├── server.py         # server TCP (sul robot)
│   ├── client.py         # client TCP (sul PC)
│   └── db_manager.py     # creazione DB e utenti
├── db/
│   └── utenti.db         # database degli utenti
├── LICENSE
└── README.md
```

**Sull'AlphaBot** i file utili stanno tutti nella stessa cartella, senza sottocartelle:

```
Directory/
├──libAB.py
├──db_manager.py
├──utenti.db
└──server.py

```

## utilizzo

### 1. creazione di un utente

Sul robot, nella Directory con i file:

```bash
python3 db_manager.py
```

Crea il database, se manca, e chiede nome utente e password del nuovo utente.

### 2. Avviare il server

```bash
python3 server.py
```

Il server ascolta sulla porta `12000` e accetta un solo client alla volta.

### 3. Avviare il client

```bash
python3 client.py
```

Il client si collega al robot con il nome `AB43`. Se il nome non viene riconosciuto dalla rete, il valore `IP` in `client.py` deve essere cambiato con l'indirizzo IP del robot della suddetta rete.

inseriti nome utente e password (3 tentativi), si avvia la console per comandare il robot.

### Comandi

| Tasto | Azione |
|-------|--------|
| `W` | Avanti |
| `S` | Indietro |
| `A` | Sinistra |
| `D` | Destra |
| `+` | Aumenta la velocità |
| `-` | Diminuisce la velocità |
| `X` | Esce dal programma |

I pulsanti sono a presssione non on-off

## Licenza

Distribuito con licenza MIT, vedi il file [LICENSE](LICENSE).