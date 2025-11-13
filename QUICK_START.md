# 🚀 Quick Start - Web Scraper Dashboard

## Problema con Docker Build?

Se hai ricevuto l'errore durante il build di Docker, ecco le soluzioni:

### Soluzione 1: Usa il Dockerfile Semplificato (CONSIGLIATO per iniziare)

Se non hai bisogno dello scraper avanzato con JavaScript, usa la versione semplificata:

```bash
# Rinomina i Dockerfile
mv Dockerfile Dockerfile.full
mv Dockerfile.simple Dockerfile

# Build e avvia
docker-compose build
docker-compose up -d
```

**Vantaggi:**
- ✅ Build veloce (< 2 minuti)
- ✅ Immagine leggera (~500MB vs ~2GB)
- ✅ Nessun problema con Chrome/ChromeDriver
- ✅ Perfetto per siti HTML statici

**Limitazioni:**
- ❌ Non supporta siti con JavaScript
- ❌ Non può scrollare pagine dinamiche
- ❌ Non può interagire con elementi (click, form)

### Soluzione 2: Usa Streamlit Localmente (ALTERNATIVA SEMPLICE)

Salta Docker e usa Python direttamente:

```bash
# 1. Installa le dipendenze
pip install -r requirements.txt
pip install -r requirements-web.txt

# 2. Avvia l'applicazione
streamlit run app.py
```

Apri il browser su: `http://localhost:8501`

**Vantaggi:**
- ✅ Setup immediato
- ✅ Facile da debuggare
- ✅ Supporta tutto (base + avanzato)

**Requisiti:**
- Python 3.8+
- ChromeDriver (solo per scraper avanzato)

### Soluzione 3: Riprova il Dockerfile Completo

Il Dockerfile è stato aggiornato con il metodo moderno di installazione Chrome:

```bash
# Pulisci tutto
docker-compose down -v
docker system prune -a

# Ricostruisci
docker-compose build --no-cache
docker-compose up -d
```

## 📝 Installazione ChromeDriver (per uso locale)

### Windows
```powershell
# Con Chocolatey
choco install chromedriver

# Manuale
# 1. Scarica da: https://googlechromelabs.github.io/chrome-for-testing/
# 2. Estrai chromedriver.exe
# 3. Aggiungi al PATH
```

### Linux
```bash
# Ubuntu/Debian
sudo apt-get install chromium-chromedriver

# O scarica manualmente
wget https://chromedriver.storage.googleapis.com/LATEST_RELEASE
# Segui le istruzioni sul sito
```

### Mac
```bash
brew install chromedriver
```

## 🎯 Quale Metodo Scegliere?

| Scenario | Metodo Consigliato |
|----------|-------------------|
| Primi test, siti semplici | **Streamlit Locale** |
| Solo siti HTML statici | **Dockerfile.simple** |
| Siti con JavaScript | **Streamlit Locale** o **Dockerfile completo** |
| Deploy produzione | **Dockerfile completo** |
| Sviluppo rapido | **Streamlit Locale** |

## ✅ Verifica Installazione

### Test Scraper Base
```python
from scraper_base import WebScraperBase

scraper = WebScraperBase("https://example.com")
soup = scraper.get_page("https://example.com")
print("✅ Scraper base funziona!" if soup else "❌ Errore")
```

### Test Scraper Avanzato
```python
from scraper_avanzato import WebScraperAvanzato

with WebScraperAvanzato(headless=True) as scraper:
    success = scraper.get_page("https://example.com")
    print("✅ Scraper avanzato funziona!" if success else "❌ Errore")
```

## 🆘 Problemi Comuni

### "ModuleNotFoundError: No module named 'streamlit'"
```bash
pip install streamlit
```

### "selenium.common.exceptions.WebDriverException"
```bash
# Installa ChromeDriver (vedi sopra)
# Oppure usa solo lo scraper base
```

### "Port 8501 already in use"
```bash
# Cambia porta in docker-compose.yml
ports:
  - "8080:8501"  # Usa 8080 invece di 8501
```

### Docker build troppo lento
```bash
# Usa Dockerfile.simple
mv Dockerfile Dockerfile.full
mv Dockerfile.simple Dockerfile
docker-compose build
```

## 📚 Prossimi Passi

1. ✅ Avvia l'applicazione (uno dei metodi sopra)
2. 📖 Leggi il README.md per la guida completa
3. 🎓 Prova gli esempi in esempi_pratici.py
4. 🚀 Inizia a scrapare!

## 💡 Suggerimenti

- Inizia con lo **scraper base** per siti semplici
- Usa lo **scraper avanzato** solo se necessario
- Testa sempre i selettori CSS nel browser (F12)
- Rispetta i robots.txt e i termini di servizio
- Usa delay tra le richieste per non sovraccaricare i server

---

**Hai ancora problemi?** Controlla i log:
```bash
# Docker
docker-compose logs -f

# Locale
# Gli errori appariranno nel terminale