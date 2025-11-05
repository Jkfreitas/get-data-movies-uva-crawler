import logging
from celery import Celery
from services.omdb_client import get_movie_data_omdb
from services.metacritic_crawler import get_movie_data_metacritic
from utils.excel import append_to_excel

app = Celery(
    "movie_crawler_pipeline",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)


@app.task(name="tasks.process_movie")
def process_movie(movie_name: str):
    """
    Fetches movie data from both OMDb API and Metacritic,
    merges results and appends to the output Excel file.
    """
    try:
        print('\n')
        logger.info(f"Processing movie: {movie_name}")

        omdb_data = get_movie_data_omdb(movie_name)
        if not isinstance(omdb_data, dict):
            omdb_data = {}

        metacritic_score = get_movie_data_metacritic(movie_name)

        result = {
            "input_title": movie_name,
            "metacritic_Score": metacritic_score,
            **omdb_data,
            
        }

        append_to_excel(result)
        print('\n')
        logger.info(f"✅ Completed movie: {movie_name}")
        return result

    except Exception as e:
        logger.error(f"❌ Error processing {movie_name}: {e}")
        return None
