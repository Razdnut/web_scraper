"""
Esempi pratici di web scraping per diversi casi d'uso
"""

from scraper_base import WebScraperBase
from scraper_avanzato import WebScraperAvanzato
from datetime import datetime
import time


class ScraperNotizie(WebScraperBase):
    """Esempio: Scraper per siti di notizie"""
    
    def scrape_articoli(self, url: str, max_pages: int = 5):
        """
        Scrape articoli da un sito di notizie
        
        Args:
            url: URL della pagina principale
            max_pages: Numero massimo di pagine da scrapare
        """
        tutti_articoli = []
        
        for page in range(1, max_pages + 1):
            print(f"\n=== Scraping pagina {page}/{max_pages} ===")
            
            # Costruisci URL con paginazione
            page_url = f"{url}?page={page}"
            soup = self.get_page(page_url)
            
            if not soup:
                break
            
            # Selettori per articoli (da adattare al sito specifico)
            selectors = {
                'titolo': 'h2.article-title',
                'sommario': 'p.article-summary',
                'autore': 'span.author',
                'data': 'time.publish-date',
                'categoria': 'span.category',
                'link': 'a.article-link'
            }
            
            articoli = self.extract_data(soup, selectors)
            
            # Estrai anche i link degli articoli
            links = self.extract_links(soup, 'a.article-link')
            for i, articolo in enumerate(articoli):
                if i < len(links):
                    articolo['url'] = links[i]
            
            tutti_articoli.extend(articoli)
            print(f"Trovati {len(articoli)} articoli")
            
            time.sleep(2)  # Pausa tra le richieste
        
        return tutti_articoli


class ScraperEcommerce(WebScraperAvanzato):
    """Esempio: Scraper per siti e-commerce"""
    
    def scrape_prodotti(self, url: str, categoria: str):
        """
        Scrape prodotti da un sito e-commerce
        
        Args:
            url: URL della categoria
            categoria: Nome della categoria
        """
        print(f"\n=== Scraping categoria: {categoria} ===")
        
        if not self.get_page(url, wait_for_selector='.product-card'):
            return []
        
        # Scrolla per caricare tutti i prodotti
        self.scroll_to_bottom(pause_time=1.5, max_scrolls=10)
        
        # Selettori per prodotti
        selectors = {
            'nome': 'h3.product-name',
            'prezzo': 'span.product-price',
            'prezzo_originale': 'span.original-price',
            'sconto': 'span.discount-badge',
            'valutazione': 'span.rating',
            'recensioni': 'span.review-count'
        }
        
        prodotti = self.extract_structured_data(selectors)
        
        # Estrai anche le immagini
        immagini = self.get_elements_attribute('img.product-image', 'src')
        links = self.get_elements_attribute('a.product-link', 'href')
        
        for i, prodotto in enumerate(prodotti):
            prodotto['categoria'] = categoria
            if i < len(immagini):
                prodotto['immagine'] = immagini[i]
            if i < len(links):
                prodotto['link'] = links[i]
        
        print(f"Trovati {len(prodotti)} prodotti")
        return prodotti


class ScraperSocialMedia(WebScraperAvanzato):
    """Esempio: Scraper per social media (con autenticazione)"""
    
    def login(self, url_login: str, username: str, password: str):
        """
        Effettua il login
        
        Args:
            url_login: URL della pagina di login
            username: Nome utente
            password: Password
        """
        print("\n=== Effettuando login ===")
        
        if not self.get_page(url_login):
            return False
        
        # Compila il form di login
        self.fill_input('input[name="username"]', username)
        self.fill_input('input[name="password"]', password)
        
        # Clicca sul pulsante di login
        if self.click_element('button[type="submit"]'):
            time.sleep(3)  # Attendi il completamento del login
            print("Login effettuato con successo")
            return True
        
        return False
    
    def scrape_posts(self, url_profilo: str, num_posts: int = 20):
        """
        Scrape post da un profilo
        
        Args:
            url_profilo: URL del profilo
            num_posts: Numero di post da scrapare
        """
        print(f"\n=== Scraping profilo: {url_profilo} ===")
        
        if not self.get_page(url_profilo, wait_for_selector='.post'):
            return []
        
        # Scrolla per caricare più post
        posts_caricati = 0
        while posts_caricati < num_posts:
            self.scroll_to_bottom(pause_time=2, max_scrolls=3)
            posts_caricati = len(self.driver.find_elements('css selector', '.post'))
            print(f"Post caricati: {posts_caricati}")
            
            if posts_caricati >= num_posts:
                break
        
        # Estrai i dati dei post
        selectors = {
            'testo': '.post-text',
            'data': '.post-date',
            'likes': '.like-count',
            'commenti': '.comment-count',
            'condivisioni': '.share-count'
        }
        
        posts = self.extract_structured_data(selectors)
        
        # Limita al numero richiesto
        return posts[:num_posts]


class ScraperTabelle(WebScraperBase):
    """Esempio: Scraper per tabelle HTML"""
    
    def scrape_tabella(self, url: str, table_selector: str = 'table'):
        """
        Estrae dati da una tabella HTML
        
        Args:
            url: URL della pagina
            table_selector: Selettore CSS della tabella
        """
        print(f"\n=== Scraping tabella da: {url} ===")
        
        soup = self.get_page(url)
        if not soup:
            return []
        
        table = soup.select_one(table_selector)
        if not table:
            print("Tabella non trovata")
            return []
        
        # Estrai intestazioni
        headers = []
        header_row = table.select_one('thead tr') or table.select_one('tr')
        if header_row:
            headers = [th.get_text(strip=True) for th in header_row.select('th, td')]
        
        # Estrai righe
        data = []
        rows = table.select('tbody tr') if table.select_one('tbody') else table.select('tr')[1:]
        
        for row in rows:
            cells = [td.get_text(strip=True) for td in row.select('td')]
            if cells:
                if headers:
                    row_data = dict(zip(headers, cells))
                else:
                    row_data = {f'colonna_{i}': cell for i, cell in enumerate(cells)}
                data.append(row_data)
        
        print(f"Estratte {len(data)} righe")
        return data


class ScraperAPI(WebScraperBase):
    """Esempio: Scraper che utilizza API nascoste"""
    
    def scrape_api(self, api_url: str, params: dict = None):
        """
        Scrape dati da un'API
        
        Args:
            api_url: URL dell'API
            params: Parametri della richiesta
        """
        print(f"\n=== Chiamata API: {api_url} ===")
        
        try:
            response = self.session.get(api_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            print(f"Ricevuti dati dall'API")
            return data
        
        except Exception as e:
            print(f"Errore nella chiamata API: {e}")
            return None


# ============================================
# ESEMPI DI UTILIZZO
# ============================================

def esempio_notizie():
    """Esempio completo: scraping di notizie"""
    scraper = ScraperNotizie("https://example-news.com")
    
    articoli = scraper.scrape_articoli(
        url="https://example-news.com/tecnologia",
        max_pages=3
    )
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    scraper.save_to_json(articoli, f'notizie_{timestamp}.json')
    scraper.save_to_csv(articoli, f'notizie_{timestamp}.csv')
    
    print(f"\n✓ Scraping completato: {len(articoli)} articoli salvati")


def esempio_ecommerce():
    """Esempio completo: scraping di prodotti e-commerce"""
    with ScraperEcommerce(headless=True) as scraper:
        categorie = [
            ('https://example-shop.com/elettronica', 'Elettronica'),
            ('https://example-shop.com/libri', 'Libri'),
            ('https://example-shop.com/abbigliamento', 'Abbigliamento')
        ]
        
        tutti_prodotti = []
        
        for url, categoria in categorie:
            prodotti = scraper.scrape_prodotti(url, categoria)
            tutti_prodotti.extend(prodotti)
            time.sleep(3)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        scraper.save_to_json(tutti_prodotti, f'prodotti_{timestamp}.json')
        
        print(f"\n✓ Scraping completato: {len(tutti_prodotti)} prodotti salvati")


def esempio_tabelle():
    """Esempio completo: scraping di tabelle"""
    scraper = ScraperTabelle("https://example.com")
    
    dati = scraper.scrape_tabella(
        url="https://example.com/statistiche",
        table_selector='table.data-table'
    )
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    scraper.save_to_json(dati, f'tabella_{timestamp}.json')
    
    print(f"\n✓ Scraping completato: {len(dati)} righe salvate")


if __name__ == "__main__":
    print("=" * 60)
    print("ESEMPI DI WEB SCRAPING")
    print("=" * 60)
    
    # Decommentare l'esempio che si vuole eseguire:
    
    # esempio_notizie()
    # esempio_ecommerce()
    # esempio_tabelle()
    
    print("\n" + "=" * 60)
    print("Per utilizzare gli esempi, decommentare la funzione desiderata")
    print("e modificare gli URL e i selettori CSS secondo il sito target")
    print("=" * 60)