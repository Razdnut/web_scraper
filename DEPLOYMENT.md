# 🚀 Guida al Deployment - Web Scraper Dashboard

Questa guida spiega come deployare il Web Scraper Dashboard usando Docker.

## 📋 Prerequisiti

### 1. Installa Docker

**Windows:**
- Scarica [Docker Desktop per Windows](https://www.docker.com/products/docker-desktop)
- Installa e riavvia il computer
- Verifica l'installazione: `docker --version`

**Linux:**
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install docker.io docker-compose

# Avvia Docker
sudo systemctl start docker
sudo systemctl enable docker

# Aggiungi il tuo utente al gruppo docker
sudo usermod -aG docker $USER
```

**Mac:**
- Scarica [Docker Desktop per Mac](https://www.docker.com/products/docker-desktop)
- Installa e avvia Docker Desktop

## 🚀 Avvio Rapido

### Metodo 1: Script Automatico

**Windows:**
```cmd
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

### Metodo 2: Comandi Manuali

```bash
# 1. Crea le directory necessarie
mkdir -p results configs

# 2. Build dell'immagine Docker
docker-compose build

# 3. Avvia il container
docker-compose up -d

# 4. Verifica che sia in esecuzione
docker-compose ps
```

## 🌐 Accesso all'Applicazione

Dopo l'avvio, accedi a:
```
http://localhost:8501
```

## 📊 Gestione del Container

### Visualizza i Log
```bash
# Log in tempo reale
docker-compose logs -f

# Ultimi 100 log
docker-compose logs --tail=100
```

### Ferma il Servizio
```bash
docker-compose down
```

### Riavvia il Servizio
```bash
docker-compose restart
```

### Aggiorna l'Applicazione
```bash
# Ferma il container
docker-compose down

# Ricostruisci l'immagine
docker-compose build --no-cache

# Riavvia
docker-compose up -d
```

## 🔧 Configurazione Avanzata

### Modifica la Porta

Modifica `docker-compose.yml`:
```yaml
ports:
  - "8080:8501"  # Cambia 8080 con la porta desiderata
```

### Limiti di Risorse

Modifica `docker-compose.yml`:
```yaml
deploy:
  resources:
    limits:
      cpus: '4'      # Numero di CPU
      memory: 4G     # Memoria RAM
```

### Variabili d'Ambiente

Crea un file `.env`:
```env
# Porta dell'applicazione
PORT=8501

# Configurazioni Chrome
CHROME_HEADLESS=true

# Timeout (secondi)
SCRAPER_TIMEOUT=30
```

## 📁 Struttura Directory

```
web_scraper/
├── app.py                    # Applicazione Streamlit
├── scraper_base.py          # Scraper base
├── scraper_avanzato.py      # Scraper avanzato
├── esempi_pratici.py        # Esempi
├── requirements.txt         # Dipendenze Python
├── requirements-web.txt     # Dipendenze web
├── Dockerfile              # Configurazione Docker
├── docker-compose.yml      # Orchestrazione Docker
├── start.sh               # Script avvio Linux/Mac
├── start.bat              # Script avvio Windows
├── results/               # Risultati scraping (persistente)
└── configs/               # Configurazioni salvate
```

## 🐛 Risoluzione Problemi

### Container non si avvia

**Problema:** Porta già in uso
```bash
# Verifica quale processo usa la porta 8501
# Windows
netstat -ano | findstr :8501

# Linux/Mac
lsof -i :8501

# Cambia porta in docker-compose.yml
```

**Problema:** Errori di build
```bash
# Pulisci tutto e ricostruisci
docker-compose down -v
docker system prune -a
docker-compose build --no-cache
docker-compose up -d
```

### ChromeDriver non funziona

Il Dockerfile include già ChromeDriver. Se hai problemi:

```bash
# Entra nel container
docker exec -it web-scraper-dashboard bash

# Verifica Chrome
google-chrome --version

# Verifica ChromeDriver
chromedriver --version
```

### Memoria insufficiente

Aumenta i limiti in `docker-compose.yml`:
```yaml
deploy:
  resources:
    limits:
      memory: 4G  # Aumenta questo valore
```

### Permessi file su Linux

```bash
# Dai permessi alla directory results
sudo chown -R $USER:$USER results/
chmod -R 755 results/
```

## 🔒 Sicurezza

### Esposizione Pubblica

**NON esporre direttamente su Internet senza protezione!**

Per uso pubblico, usa un reverse proxy con HTTPS:

```yaml
# docker-compose.yml con Nginx
services:
  nginx:
    image: nginx:alpine
    ports:
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - web-scraper

  web-scraper:
    # ... configurazione esistente
    expose:
      - "8501"
```

### Autenticazione

Aggiungi autenticazione modificando `app.py`:

```python
import streamlit as st

def check_password():
    def password_entered():
        if st.session_state["password"] == "tua_password_sicura":
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        st.text_input("Password", type="password", 
                     on_change=password_entered, key="password")
        return False
    elif not st.session_state["password_correct"]:
        st.text_input("Password", type="password", 
                     on_change=password_entered, key="password")
        st.error("😕 Password errata")
        return False
    else:
        return True

if check_password():
    # ... resto dell'applicazione
```

## 📈 Monitoraggio

### Statistiche Container

```bash
# Uso risorse in tempo reale
docker stats web-scraper-dashboard

# Informazioni dettagliate
docker inspect web-scraper-dashboard
```

### Health Check

Il container include un health check automatico:

```bash
# Verifica stato
docker-compose ps

# Dettagli health check
docker inspect --format='{{.State.Health.Status}}' web-scraper-dashboard
```

## 🔄 Backup e Restore

### Backup Risultati

```bash
# Backup directory results
tar -czf backup_$(date +%Y%m%d).tar.gz results/

# Backup su cloud (esempio con rclone)
rclone copy results/ remote:backup/web-scraper/
```

### Restore

```bash
# Estrai backup
tar -xzf backup_20231112.tar.gz

# Riavvia container
docker-compose restart
```

## 🌍 Deploy su Server Cloud

### Deploy su VPS (DigitalOcean, AWS, etc.)

```bash
# 1. Connettiti al server
ssh user@your-server-ip

# 2. Installa Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# 3. Clona il repository o carica i file
git clone your-repo-url
cd web_scraper

# 4. Avvia
docker-compose up -d

# 5. Configura firewall
sudo ufw allow 8501/tcp
```

### Deploy con Docker Hub

```bash
# 1. Build e tag
docker build -t your-username/web-scraper:latest .

# 2. Push su Docker Hub
docker push your-username/web-scraper:latest

# 3. Sul server
docker pull your-username/web-scraper:latest
docker run -d -p 8501:8501 your-username/web-scraper:latest
```

## 📞 Supporto

Per problemi o domande:
1. Controlla i log: `docker-compose logs -f`
2. Verifica lo stato: `docker-compose ps`
3. Consulta la documentazione Docker
4. Verifica i requisiti di sistema

## 🎯 Checklist Pre-Produzione

- [ ] Docker e docker-compose installati
- [ ] Porte disponibili (8501)
- [ ] Spazio disco sufficiente (min 2GB)
- [ ] RAM disponibile (min 2GB)
- [ ] Firewall configurato
- [ ] Backup configurato
- [ ] Monitoraggio attivo
- [ ] Autenticazione abilitata (se pubblico)
- [ ] HTTPS configurato (se pubblico)
- [ ] Limiti di risorse impostati

## 📝 Note Finali

- I risultati sono salvati in `./results` e persistono tra i riavvii
- Le configurazioni sono salvate in memoria (session state)
- Per uso in produzione, considera l'aggiunta di un database
- Monitora l'uso delle risorse regolarmente
- Mantieni Docker aggiornato

---

**Buon scraping! 🕷️**