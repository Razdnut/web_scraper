#!/bin/bash
# Script per avviare il Web Scraper Dashboard

echo "🕷️  Web Scraper Dashboard - Avvio"
echo "=================================="

# Controlla se Docker è installato
if ! command -v docker &> /dev/null; then
    echo "❌ Docker non è installato. Installalo da: https://www.docker.com/"
    exit 1
fi

# Controlla se docker-compose è installato
if ! command -v docker-compose &> /dev/null; then
    echo "❌ docker-compose non è installato."
    exit 1
fi

echo "✅ Docker trovato"
echo ""

# Crea directory results se non esiste
mkdir -p results
mkdir -p configs

echo "📦 Building Docker image..."
docker-compose build

echo ""
echo "🚀 Avvio container..."
docker-compose up -d

echo ""
echo "✅ Web Scraper Dashboard avviato!"
echo ""
echo "📍 Accedi a: http://localhost:8501"
echo ""
echo "Comandi utili:"
echo "  - Visualizza logs:  docker-compose logs -f"
echo "  - Ferma servizio:   docker-compose down"
echo "  - Riavvia:          docker-compose restart"
echo ""