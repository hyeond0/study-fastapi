from typing import Annotated

from fastapi import FastAPI, Header, HTTPException, Path, Query, status

app = FastAPI(title="FastAPI basics", version="0.1.0")

items_db: dict[int, dict[str, str]] = {
    1: {"name": "Keyboard"},
}


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Hello, FastAPI!"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/info")
def read_info() -> dict[str, str]:
    return {"info": "인포"}


@app.get("/users/me")
def read_current_user() -> dict[str, str]:
    return {"user_id": "current_user"}


@app.get("/users/{user_id}")
def read_user(
    user_id: Annotated[int, Path(ge=1, description="조회할 유저 ID")],
) -> dict[str, int]:
    return {"user_id": user_id}


@app.get("/items")
def list_items(
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
    q: Annotated[str | None, Query(min_length=2, max_length=50)] = None,
    published: bool = True,
) -> dict[str, int | str | bool | None]:
    return {"skip": skip, "limit": limit, "q": q, "published": published}


@app.get("/headers")
def read_headers(
    user_agent: Annotated[str | None, Header()] = None,
    x_request_id: Annotated[str | None, Header()] = None,
) -> dict[str, str | None]:
    return {"user_agent": user_agent, "x_request_id": x_request_id}


@app.post("/items", status_code=status.HTTP_201_CREATED)
def create_item(name: str) -> dict[str, int | str]:
    new_id = max(items_db.keys(), default=0) + 1
    items_db[new_id] = {"name": name}
    return {"id": new_id, "name": name}


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int) -> None:
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Item {item_id} not found"
        )
    del items_db[item_id]
