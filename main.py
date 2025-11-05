import logging
from utils.excel import read_movie_list
from tasks import process_movie

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    movies = read_movie_list("data/input.xlsx")
    logger.info(f"Found {len(movies)} movies in spreadsheet")

    for movie in movies:
        logger.info(f"Dispatching task for: {movie}")
        process_movie.delay(movie)

    logger.info("All Celery tasks have been dispatched ✅")
