"""
Web Scraper Avanzato
Utilizza Selenium per siti con JavaScript e contenuti dinamici
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from bs4 import BeautifulSoup
import json
import time
from typing import List, Dict, Optional
from datetime import datetime


class WebScraperAvanzato:
    """Scraper avanzato con supporto JavaScript usando Selenium"""
    
    def __init__(self, headless: bool = True, wait_time: int = 10):
        """
        Inizializza lo scraper con Selenium
        
        Args:
            headless: Se True, esegue il browser in modalità headless
            wait_time: Tempo massimo di attesa per gli elementi (secondi)
        """
        self.wait_time = wait_time
        self.driver = self._setup_driver(headless)
        self.wait = WebDriverWait(self.driver, wait_time)
    
    def _setup_driver(self, headless: bool) -> webdriver.Chrome:
        """Configura il driver Chrome"""
        options = Options()
        
        if headless:
            options.add_argument('--headless')
        
        # Opzioni per migliorare le prestazioni e evitare il rilevamento
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        driver = webdriver.Chrome(options=options)
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        return driver
    
    def get_page(self, url: str, wait_for_selector: Optional[str] = None) -> bool:
        """
        Carica una pagina e attende il caricamento
        
        Args:
            url: URL della pagina
            wait_for_selector: Selettore CSS da attendere (opzionale)
            
        Returns:
            True se il caricamento è riuscito, False altrimenti
        """
        try:
            self.driver.get(url)
            
            if wait_for_selector:
                self.wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, wait_for_selector))
                )
            else:
                time.sleep(2)  # Attesa di default
            
            return True
        except TimeoutException:
            print(f"Timeout nel caricamento di {url}")
            return False
        except Exception as e:
            print(f"Errore nel caricamento di {url}: {e}")
            return False
    
    def scroll_to_bottom(self, pause_time: float = 1.0, max_scrolls: int = 10):
        """
        Scrolla fino in fondo alla pagina (utile per contenuti infiniti)
        
        Args:
            pause_time: Pausa tra uno scroll e l'altro
            max_scrolls: Numero massimo di scroll
        """
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        scrolls = 0
        
        while scrolls < max_scrolls:
            # Scrolla in fondo
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(pause_time)
            
            # Calcola la nuova altezza
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            
            if new_height == last_height:
                break
            
            last_height = new_height
            scrolls += 1
    
    def click_element(self, selector: str, by: By = By.CSS_SELECTOR) -> bool:
        """
        Clicca su un elemento
        
        Args:
            selector: Selettore dell'elemento
            by: Tipo di selettore (default CSS_SELECTOR)
            
        Returns:
            True se il click è riuscito, False altrimenti
        """
        try:
            element = self.wait.until(EC.element_to_be_clickable((by, selector)))
            element.click()
            return True
        except Exception as e:
            print(f"Errore nel click su {selector}: {e}")
            return False
    
    def fill_input(self, selector: str, text: str, by: By = By.CSS_SELECTOR) -> bool:
        """
        Riempie un campo input
        
        Args:
            selector: Selettore del campo
            text: Testo da inserire
            by: Tipo di selettore
            
        Returns:
            True se l'operazione è riuscita, False altrimenti
        """
        try:
            element = self.wait.until(EC.presence_of_element_located((by, selector)))
            element.clear()
            element.send_keys(text)
            return True
        except Exception as e:
            print(f"Errore nel riempimento di {selector}: {e}")
            return False
    
    def get_elements_text(self, selector: str, by: By = By.CSS_SELECTOR) -> List[str]:
        """
        Estrae il testo da tutti gli elementi che corrispondono al selettore
        
        Args:
            selector: Selettore CSS
            by: Tipo di selettore
            
        Returns:
            Lista di testi
        """
        try:
            elements = self.driver.find_elements(by, selector)
            return [elem.text for elem in elements if elem.text]
        except Exception as e:
            print(f"Errore nell'estrazione del testo da {selector}: {e}")
            return []
    
    def get_elements_attribute(self, selector: str, attribute: str, 
                               by: By = By.CSS_SELECTOR) -> List[str]:
        """
        Estrae un attributo da tutti gli elementi
        
        Args:
            selector: Selettore
            attribute: Nome dell'attributo
            by: Tipo di selettore
            
        Returns:
            Lista di valori dell'attributo
        """
        try:
            elements = self.driver.find_elements(by, selector)
            return [elem.get_attribute(attribute) for elem in elements]
        except Exception as e:
            print(f"Errore nell'estrazione dell'attributo {attribute}: {e}")
            return []
    
    def get_page_source(self) -> BeautifulSoup:
        """
        Ottiene il sorgente della pagina corrente come BeautifulSoup
        
        Returns:
            Oggetto BeautifulSoup
        """
        return BeautifulSoup(self.driver.page_source, 'html.parser')
    
    def take_screenshot(self, filename: str):
        """Salva uno screenshot della pagina corrente"""
        self.driver.save_screenshot(filename)
        print(f"Screenshot salvato in {filename}")
    
    def execute_script(self, script: str):
        """Esegue JavaScript personalizzato"""
        return self.driver.execute_script(script)
    
    def wait_for_ajax(self, timeout: int = 10):
        """Attende il completamento delle richieste AJAX"""
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.execute_script('return jQuery.active == 0')
            )
        except:
            # Se jQuery non è disponibile, attende semplicemente
            time.sleep(2)
    
    def extract_structured_data(self, selectors: Dict[str, str]) -> List[Dict]:
        """
        Estrae dati strutturati usando selettori multipli
        
        Args:
            selectors: Dizionario {campo: selettore_css}
            
        Returns:
            Lista di dizionari con i dati
        """
        data = []
        max_items = 0
        extracted = {}
        
        for field, selector in selectors.items():
            texts = self.get_elements_text(selector)
            extracted[field] = texts
            max_items = max(max_items, len(texts))
        
        for i in range(max_items):
            item = {}
            for field, texts in extracted.items():
                item[field] = texts[i] if i < len(texts) else None
            data.append(item)
        
        return data
    
    def save_to_json(self, data: List[Dict], filename: str):
        """Salva i dati in formato JSON"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Dati salvati in {filename}")
    
    def close(self):
        """Chiude il browser"""
        if self.driver:
            self.driver.quit()
    
    def __enter__(self):
        """Context manager entry"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()


# Esempio di utilizzo
if __name__ == "__main__":
    # Usa il context manager per chiudere automaticamente il browser
    with WebScraperAvanzato(headless=False) as scraper:
        # Esempio: scraping di una pagina con contenuti dinamici
        url = "https://example.com"
        
        if scraper.get_page(url, wait_for_selector="h1"):
            # Scrolla per caricare contenuti dinamici
            scraper.scroll_to_bottom(pause_time=1.0, max_scrolls=5)
            
            # Estrae dati strutturati
            selectors = {
                'title': 'h2.article-title',
                'author': 'span.author-name',
                'date': 'time.publish-date'
            }
            
            data = scraper.extract_structured_data(selectors)
            
            # Salva i risultati
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            scraper.save_to_json(data, f'scraped_data_advanced_{timestamp}.json')
            
            # Salva uno screenshot
            scraper.take_screenshot(f'screenshot_{timestamp}.png')
            
            print(f"Estratti {len(data)} elementi")