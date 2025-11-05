import logging
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC

logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s - %(filename)s:%(lineno)d',
    handlers=[logging.StreamHandler()]
)

class MetacriticUtils:  

    def __init__(self, movie_name:str=None):
        try:
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service)
            self.driver.maximize_window()
            self.url = 'https://www.metacritic.com/'
            self.movie_name = movie_name
            
            if not movie_name:
                raise Exception()
            self.driver.get(self.url)
                
        except Exception as e:
            logging.error(f"erro na inicializacao do driver: {e}")
            self.driver = None

    def close_driver(self)->None:
        """Fecha o navegador."""
        if not self.driver:
            return None
        self.driver.quit()

    def _get_elements(self, css_selector:str)->list:
        try: 
            if not css_selector:
                logging.error('o parametro css_selector não pode ser vazio.')
                raise Exception()

            if not self._wait_for_element(css_selector='input[placeholder="Search"]'):
                raise Exception()
            
            elements = self.driver.find_elements(By.CSS_SELECTOR, css_selector)
            if not elements:
                raise Exception()
            return elements
        
        except Exception as e:
            logging.error(f'nao foi encontrado nenhum elemento para o seletor {css_selector}.')
            return []

    def _get_visible_elements(self, list_elements:list):
        try:
            if not list_elements:
                logging.error('o parametro list_elements não pode ser uma lista vazia')
                raise Exception()
    
            for element in list_elements:
                if not element.is_displayed():
                    continue
                return element
        except Exception as e:
            logging.error('nao foi encontrado nenhum elemento visivel.')
            return None
    
    def _wait_for_element(self, css_selector:str, timeout:int=10)->bool:
        try: 
            if not css_selector:
                logging.error('o parametro css_selector não pode ser vazio.')
                raise Exception()

            wait = WebDriverWait(self.driver, timeout)
            element = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, css_selector)))
            if not element:
                raise Exception()
            return True

        except Exception as e:
            logging.error(f'nao foi encontrado nenhum elemento para o seletor {css_selector}.')
            return False

    def search_movie_data_in_website(self)->list:
        try:
            area_text_input_elements = self._get_elements(css_selector='input[placeholder="Search"]')
            visible_area_text_input_element = self._get_visible_elements(list_elements=area_text_input_elements)
            
            if not visible_area_text_input_element:
                raise Exception()
            visible_area_text_input_element.send_keys(self.movie_name)
            time.sleep(2)
            visible_area_text_input_element.submit()

            # alterando a url para a categoria de filmes
            time.sleep(4)
            movies_url = f'{self.driver.current_url}?page=1&category=2'
            self.driver.get(movies_url)
            time.sleep(2)

            # capturando dados do primeiro filme da lista de resultados da categoria 'movies'
            list_results = self._get_elements(css_selector='div[class="g-grid-container u-grid-columns"]')
            if not list_results:
                raise Exception()
            first_movie_result = list_results[0].text.split('\n')
            return first_movie_result
        
        except Exception as e:
            logging.error(f'error in _search_movie_data_in_website: {e}')
            return []

    def get_data_movie_result(self, list_data_movie)->dict:
        try:
            if not list_data_movie:
                raise Exception()
            first_movie_data = {'title': list_data_movie[0],
                            'score': list_data_movie[-1]}
            return first_movie_data
        except Exception as e:
            logging.error(f'error in _search_movie_in_website: {e}')
            return {}

def get_movie_data_metacritic(movie_name:str)->str|None:
    try:
        logging.info(f'searching data for: {movie_name}')
        api_client = MetacriticUtils(movie_name=movie_name)
        driver = api_client.driver
        if not driver:
            raise Exception()
        
        result_search = api_client.search_movie_data_in_website()
        if not result_search:
            raise Exception()
        
        data_movie = api_client.get_data_movie_result(list_data_movie=result_search)
        if not data_movie:
            raise Exception()
        logging.info(f'result: {data_movie}')
        score = data_movie.get('score', None)
        return score
    
    except Exception as e:
        logging.error(f'error in get_movie_data_metacritic: {e}')
        None
    finally:
        api_client.close_driver()
        time.sleep(2)