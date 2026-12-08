# Python Keyword Ranking Prototype

[English](#english) | [Italiano](#italiano)

## English

A historical Python command-line exercise for managing SEO keywords, developed while following an exercise by [J2Logo (Juanjo Lozano)](https://j2logo.com/). It explores text files, SQLite with SQLAlchemy and HTML parsing. This repository contains Jean Carlo's exercise, separated from [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Proyecto%20J2Logo); the separate reference solution is not included.

### Features and limitations

- Add and list keywords in a local `keywords.txt` file and import them into SQLite without duplicating database entries.
- An experimental search option attempts to interpret a historical Google results format. Google can change that format or block requests, and results vary by location and other factors. **It is not a validated SEO rank tracker** and may not work. The app reports an unavailable result if it cannot interpret the page instead of inventing a position.
- The database and keyword file are created locally and are excluded from Git. No original data is included.

### Run

Python 3 and internet access are needed for the experimental search. The interface is in Spanish.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python ejer01.py
```

On Windows PowerShell, activate the environment using `.venv\Scripts\Activate.ps1`. The keyword and database files are created in the current working directory. Search parsing was checked with simulated HTML; a current live Google result has not been verified.

## Italiano

Un esercizio storico Python da riga di comando per la gestione di parole chiave SEO, sviluppato seguendo un esercizio di [J2Logo (Juanjo Lozano)](https://j2logo.com/). Esplora file di testo, SQLite con SQLAlchemy e analisi HTML. Questo repository contiene l'esercizio di Jean Carlo, separato da [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Proyecto%20J2Logo); la soluzione di riferimento separata non è inclusa.

### Funzionalità e limiti

- Aggiunta e visualizzazione delle parole chiave in `keywords.txt` e importazione in SQLite senza duplicare i record.
- Una funzione sperimentale prova a interpretare un formato storico dei risultati Google. Il formato può cambiare, le richieste possono essere bloccate e i risultati variano in base alla posizione e ad altri fattori. **Non è uno strumento di monitoraggio SEO validato** e potrebbe non funzionare. Se la pagina non è interpretabile, l'app segnala che il risultato non è disponibile senza inventare una posizione.
- Il database e il file delle parole chiave sono creati in locale ed esclusi da Git. Non sono inclusi dati originali.

### Avvio

Sono necessari Python 3 e una connessione internet per la ricerca sperimentale. L'interfaccia è in spagnolo.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python ejer01.py
```

Su Windows PowerShell, attivare l'ambiente con `.venv\Scripts\Activate.ps1`. I file delle parole chiave e del database vengono creati nella cartella di lavoro corrente. L'analisi dei risultati è stata verificata con HTML simulato; non è stato verificato un risultato Google attuale in tempo reale.
