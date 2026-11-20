# Alpha-Bot-Sciandra-Elne



## Struttura presente nel AlphaBot 

--es-mv
  |- comandi
  |- db
  |  |-db-db
  |- Librerie
  -- olds

## cose da cambiare ora:

- spostare tutte le cartelle in modo che alla base ci sia il file del server
- mettere il db_manager.py affiancato al programma del server
deve risultare in questo modo:
--server
  | server.py
  | db_manager.py
  |- db
  |  | utenti.db
  |- Librerie
  |  | libAB.py
  |- olds_programm
  |  | ...


## Ultimo aggiornamento legato alla logica

  La logica di base è di un AlphaBot che controlla due ruote, possiede sensori di prossimità oltre ad una antenna wi-fi
  l'obbiettivo attuale è riuscire a farlo muovere da una tastiera per un client, inoltre per il client accedervi ai comandi 
  deve superare un controllo di login e poi niente non so che altro scrivere


