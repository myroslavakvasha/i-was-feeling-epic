from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.models.movie import Movie
from app.models.movie_subgenre import MovieSubgenre


def get_by_tmdb_id(db: Session, tmdb_id: int) -> Movie | None:
    return db.scalar(select(Movie).where(Movie.tmdb_id == tmdb_id))


def add(db: Session, movie: Movie) -> Movie:
    db.add(movie)
    return movie


def list_unclassified(db: Session, limit: int, exclude_ids: set[int]) -> list[Movie]:
    query = (
        select(Movie)
        .where(Movie.classified_at.is_(None))
        .where(Movie.id.not_in(exclude_ids))
        .order_by(Movie.id)
        .limit(limit)
    )
    return list(db.scalars(query).all())  # cause returns Sequence


# getting movies to show on a specific page
def get_page(
    db: Session, q: str, subgenre_slug: str, sort: str, limit: int, offset: int
) -> list[Movie]:
    query = (
        select(Movie)
        .where(Movie.subgenre_links.any())
        .order_by(Movie.popularity.desc(), Movie.id)
        .limit(limit)
        .offset(offset)
        .options(
            selectinload(Movie.subgenre_links).selectinload(MovieSubgenre.subgenre)
        )
    )
    return list(db.scalars(query).all())


def count(db: Session) -> int:
    query = select(func.count()).select_from(Movie).where(Movie.subgenre_links.any())
    return db.scalar(query)
