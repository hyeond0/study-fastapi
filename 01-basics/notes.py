from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, Query, status

app = FastAPI(title="메모 기본 API 실습 과제")

notes_db: dict[int, dict[str, str]] = {}
# title, content


@app.post("/notes", status_code=status.HTTP_201_CREATED)
def create_notes(
    title: Annotated[str, Query(min_length=1, max_length=50)],
    content: Annotated[str, Query(min_length=1)],
) -> dict[str, int | str]:
    note_id = max(notes_db.keys(), default=0) + 1
    notes_db[note_id] = {"title": title, "content": content}
    return {"id": note_id, "title": title, "content": content}


@app.get("/notes/{note_id}")
def find_note(
    note_id: Annotated[int, Path(ge=1, description="메모 ID")],
) -> dict[str, int | str]:
    note = notes_db.get(note_id)
    if note is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="해당 메모를 찾을 수 없습니다."
        )
    return {"id": note_id, **note}


@app.get("/notes")
def find_notes(
    q: Annotated[str | None, Query(description="제목 및 내용 검색 키워드")] = None,
) -> list[dict[str, int | str]]:
    result: list[dict[str, int | str]] = []
    if q is None or q == "":
        for note_id, note in notes_db.items():
            result.append({"id": note_id, **note})
        return result

    for note_id, note in notes_db.items():
        if q.lower() in note["title"].lower() or q.lower() in note["content"].lower():
            result.append({"id": note_id, **note})
    return result


@app.patch("/notes/{note_id}")
def modify_note(
    note_id: Annotated[int, Path(ge=1, description="메모 ID")],
    title: Annotated[str | None, Query(min_length=1, max_length=50)] = None,
    content: Annotated[str | None, Query(min_length=1)] = None,
) -> dict[str, int | str]:
    note = notes_db.get(note_id)
    if note is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="해당 메모를 찾을 수 없습니다."
        )
    if title is not None:
        note["title"] = title
    if content is not None:
        note["content"] = content
    return {"id": note_id, **note}


@app.delete("/notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(
    note_id: Annotated[int, Path(ge=1, description="메모 ID")],
) -> None:
    note = notes_db.get(note_id)
    if note is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="해당 메모를 찾을 수 없습니다."
        )
    del notes_db[note_id]
