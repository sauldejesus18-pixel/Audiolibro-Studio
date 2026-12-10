# 🎧 Audiolibro Studio — PDF to Audiobook

<p align="center">
  <img src="assets/app-icon.jpg" alt="Icona Audiolibro Studio" width="140" />
</p>

Un progetto completo e open-source per trasformare documenti PDF e testi in audiolibri in **lingua italiana**, dotato sia di **Web App con Galleria Offline** che di **Script Python Neurale (MP3)** per l'ascolto a schermo bloccato.

## 📁 Struttura del Repository

```text
audiolibro-studio/
├── assets/
│   └── app-icon.jpg         # Icona ufficiale dell'applicazione
├── web/
│   ├── index.html           # Web App (Galleria Offline, Lettore Pulito, Impostazioni)
│   ├── manifest.json        # Configurazione PWA per installazione su telefono
│   └── icon.jpg             # Icona per schermata Home
├── python/
│   ├── app.py               # Convertitore Python espressivo PDF -> MP3 (Voci it-IT)
│   └── requirements.txt     # Dipendenze Python (PyMuPDF, edge-tts)
├── .gitignore
└── README.md
```

## ✨ Funzionalità Principali

1. **Solo Voci Italiane (`it-IT`):**
   - Nella **Web App** vengono filtrate e ordinate automaticamente solo le voci italiane installate sul dispositivo, con regolazione di tono, velocità e test vocale.
   - Nello **Script Python** sono integrate le voci neurali italiane `Giuseppe`, `Isabella`, `Elsa` e `Diego`.
2. **Galleria Offline & Lettore Essenziale:**
   - Salvataggio locale dei libri e ripresa automatica dall'ultima frase ascoltata.
   - Finestra **Impostazioni** separata dal **Lettore** per mantenere l'interfaccia pulita.
3. **Lettura Dinamica ed Espressiva:**
   - Pulizia intelligente dei PDF (rimozione intestazioni, piè di pagina e ricongiungimento delle parole spezzate a capo).
   - Regia prosodica automatica su domande, esclamazioni, dialoghi e pause tra paragrafi.

## 🚀 Come Usarlo

### Opzione A: Web App (Browser / GitHub Pages)
Apri `web/index.html` in un browser moderno (Chrome, Safari, Edge) oppure pubblica la cartella `web/` su **GitHub Pages** per installarla come app sul telefono.

### Opzione B: Generatore MP3 Python (Ascolto Offline e Blocco Schermo)
```bash
cd python
pip install -r requirements.txt
python app.py
```
Il file `.mp3` generato può essere trasferito sul telefono e ascoltato completamente offline anche a schermo bloccato.
