
# Soft Delete for Notes

## 1. Design Decisions

Soft delete functionality is implemented using the `deleted_at` column in the Note model.

- NULL means the note is active.
- A timestamp means the note is deleted.
- Deleted notes are not permanently removed immediately.
- Users can restore notes or permanently delete them.
- All operations check note ownership.

## 2. API Endpoints

- DELETE /notes/{id} - Soft delete a note.
- GET /notes/trash - View deleted notes.
- POST /notes/{id}/restore - Restore a deleted note.
- DELETE /notes/{id}/permanent - Permanently delete a note.
- DELETE /notes/trash - Permanently delete all trashed notes.

## 3. Relationship Data Leaks

Tag.notes and User.notes relationships may load deleted notes because SQLAlchemy relationships do not automatically apply the deleted_at filter.

Normal API queries filter out deleted notes. Relationship-based queries must also check deleted_at before displaying notes.

## 4. Database Migration

An Alembic migration adds a nullable deleted_at column and an index to the notes table. Existing notes remain active.
