from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="section 02")


class Author(BaseModel):
    name: str = Field(min_length=1, max_length=50, examples=["Robert C. Martin"])
    country: str = Field(default="KR", min_length=2, max_length=2, pattern=r"^[A-Z]{2}$")


class AuthorUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=50)
    country: str | None = Field(default=None, min_length=2, max_length=2, pattern=r"^[A-Z]{2}$")


class BookBase(BaseModel):
    title: str = Field(min_length=1, max_length=100, description="도서 제목")
    price: int = Field(ge=0, le=1_000_000, description="정가 (원)")
    tags: list[str] = Field(default_factory=list, max_length=5)
    author: Author


class BookCreate(BookBase):
    internal_memo: str | None = None


class BookUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    price: int | None = Field(default=None, ge=0, le=1_000_000)
    tags: list[str] | None = Field(default=None, max_length=5)
    author: AuthorUpdate | None = None


class BookInDB(BookCreate):
    id: int


class BookResponse(BookBase):
    id: int


books_db: dict[int, BookInDB] = {}


@app.post("/books", status_code=status.HTTP_201_CREATED, response_model=BookResponse)
def create_book(payload: BookCreate) -> BookInDB:
    book_id = max(books_db.keys(), default=0) + 1
    book = BookInDB(id=book_id, **payload.model_dump())
    books_db[book_id] = book
    return book


@app.patch("/books/{book_id}", response_model=BookResponse)
def update_book(book_id: int, payload: BookUpdate) -> BookInDB:
    stored = books_db.get(book_id)
    if stored is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="해당 도서를 찾을 수 없습니다."
        )
    updates = payload.model_dump(exclude_unset=True)
    if payload.author is not None:
        author_updates = payload.author.model_dump(exclude_unset=True)
        updates["author"] = stored.author.model_copy(update=author_updates)
    updated = stored.model_copy(update=updates)
    books_db[book_id] = updated
    return updated
