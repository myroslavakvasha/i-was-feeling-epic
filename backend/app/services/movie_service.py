import math

from sqlalchemy.orm import Session

from app.models.movie import Movie
from app.repositories import movie_repository
from app.schemas.movie import MoviePage, MovieResponse
from app.schemas.subgenre import SubgenreResponse


def _poster_url(poster_path: str | None) -> str | None:
    if poster_path is None:
        return None
    return f"https://image.tmdb.org/t/p/w500{poster_path}"

def _display_title(title: str, original_title: str | None) -> str:
    if not original_title or title.strip().lower() == original_title.strip().lower():
        return title
    return f"{original_title} ({title})"


def _to_movie_response(m: Movie) -> MovieResponse:
    return MovieResponse(
        id=m.id,
        title=_display_title(m.title, m.original_title),
        release_date=m.release_date,
        runtime=m.runtime,
        vote_average=m.vote_average,
        vote_count=m.vote_count,
        poster_url=_poster_url(m.poster_path),
        subgenres=[
            SubgenreResponse.model_validate(l.subgenre) for l in m.subgenre_links
        ],
    )


def get_page(db: Session, subgenre_slug: str | None, page: int, page_size: int) -> MoviePage:

    offset = (page - 1) * page_size

    total_pages = math.ceil(movie_repository.count(db, subgenre_slug) / page_size)
    movies = movie_repository.get_page(db, subgenre_slug, page_size, offset)

    page_movies = [_to_movie_response(m) for m in movies]

    result = MoviePage(
        items=page_movies, page=page, page_size=page_size, total_pages=total_pages
    )

    return result
