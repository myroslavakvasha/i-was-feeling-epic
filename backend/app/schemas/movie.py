from datetime import date

from pydantic import BaseModel

from app.schemas.subgenre import SubgenreResponse


class MovieResponse(BaseModel):
    id: int
    title: str
    release_date: date | None
    runtime: int | None
    vote_average: float
    vote_count: int
    poster_url: str | None
    subgenres: list[SubgenreResponse]


class MoviePage(BaseModel):
    items: list[MovieResponse]
    page: int  # current page
    page_size: int  # page size (can change in ui - 20, 50, 100)
    total_pages: int
