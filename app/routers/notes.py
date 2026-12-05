from fastapi import APIRouter, status

from app.core.deps import CurrentUser
from app.database import SessionDep
from app.schemas import NoteCreate, NoteRead, NoteUpdate, NoteTrashRead
from app.services import note_service


# BaseURL/notes
router = APIRouter(prefix = "/notes", tags = ["notes"])



@router.get("", response_model = list[NoteRead])
def list_notes(db : SessionDep, user : CurrentUser):
    return note_service.list_notes(db, user)


@router.post("", response_model = NoteRead, status_code = status.HTTP_201_CREATED)
def create_note(db : SessionDep, user : CurrentUser, payload : NoteCreate):
    return note_service.create_note(db, user, payload)

@router.get("/trash", response_model = list[NoteTrashRead])
def get_trash(db : SessionDep, user: CurrentUser):
    return note_service.list_trash(db, user)

@router.delete("/trash", status_code = status.HTTP_204_NO_CONTENT)
def delete_all_trash(db : SessionDep, user: CurrentUser)-> None:
    note_service.empty_trash(db, user)

@router.post("/{note_id}/restore", response_model = NoteRead)
def restore_note(db: SessionDep,user: CurrentUser, note_id: int):
    return note_service.restore_trashed_notes(db, user, note_id)

@router.delete("/{note_id}/permanent", status_code = status.HTTP_204_NO_CONTENT)
def permanent_delete_notes(db : SessionDep, user : CurrentUser, note_id : int)-> None:
    note_service.permanent_delete_note(db, user, note_id)

@router.get("/{note_id}", response_model = NoteRead)
def get_note(note_id: int, db : SessionDep, user : CurrentUser):
    return note_service.get_owned_note(db, user, note_id)

@router.patch("/{note_id}", response_model = NoteRead)
def update_note(note_id : int, db : SessionDep, user : CurrentUser, payload : NoteUpdate):
    return note_service.update_note(db, user, note_id, payload)

@router.delete("/{note_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_note(note_id : int, db : SessionDep, user : CurrentUser) -> None:
    return note_service.soft_delete(db, user, note_id)
