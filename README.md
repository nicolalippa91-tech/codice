1. Requisiti software
- Python 3.x
- MySQL (ad esempio tramite XAMPP)
- pip
- Ambiente Windows
2. Struttura del repository
Il repository GitHub contiene le seguenti cartelle e file principali:

- src/: backend Flask (API REST, modelli ORM, sicurezza)
- frontend/: interfaccia web (HTML, CSS, JavaScript)
- db/: dump del database MySQL (.sql)
- run.py: avvio dell'applicazione
- requirements.txt: dipendenze Python
- simulatore_entrata.py: script di test webhook
3. Preparazione del database
  1. Avviare MySQL.
  2. Creare un database denominato 'marsica_bank'.
  3. Importare il file SQL presente nella cartella 'db/'.

  Il file SQL crea le tabelle necessarie e inserisce dati di esempio.
4. Configurazione ambiente (.env)
Nella root del progetto è presente un file '.env.example'.
creare un file '.env' partendo da '.env.example' e compilare i valori.

Esempio di configurazione:
APP_SECRET=dev-secret
DATABASE_URL=mysql+pymysql://root:@127.0.0.1:3306/marsica_bank
Il file '.env' contiene configurazioni locali e non è incluso nel repository GitHub.
5. Setup ambiente Python
Dalla root del progetto, eseguire i seguenti comandi:
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
6. Avvio dell'applicazione
Per avviare il backend Flask eseguire:
python run.py
L'applicazione viene avviata sulla porta 5501 ed è raggiungibile all'indirizzo:
http://127.0.0.1:5501/index.html

