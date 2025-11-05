import requests
import logging

from env.env import API_OMDB_KEY


logging.basicConfig(level=logging.INFO)

def get_movie_data_omdb(title: str) -> dict | None:
    """
    Busca informações de um filme na OMDb API.
    """
    try:
        api_key = API_OMDB_KEY
        url = f"http://www.omdbapi.com/?t={title}&apikey={api_key}&plot=full"

        response = requests.get(url)
        if response.status_code != 200:
            logging.error(f"Erro na requisição OMDb: {response.status_code}")
            return None

        data = response.json()
        if data.get("Response") == "False":
            logging.warning(f"Filme não encontrado: {title}")
            return None

        # retornando só os campos que vamos usar
        return {
            "omdb_title": data.get("Title"),
            "omdb_year": data.get("Year"),
            "omdb_director": data.get("Director"),
            "omdb_cast": data.get("Actors"),
            "omdb_genre": data.get("Genre"),
            "omdb_synopsis": data.get("Plot"),
        }

    except Exception as e:
        logging.error(f"Erro ao buscar dados da OMDb: {e}")
        return None
