from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import UniqueConstraint
from app.database  import Base
from app.models.note_tags import note_tags

class Tag(Base):
    __tablename__ = "tags"
    __table_args__ = (UniqueConstraint("user_id", "name", name = "uq_tags_user_name"),)
    id : Mapped[int] = mapped_column(primary_key = True)
    name : Mapped[str] = mapped_column(String(100))
    user_id : Mapped[int] = mapped_column(ForeignKey("users.id", ondelete = "CASCADE"), index = True)

    user : Mapped["User"] = relationship(back_populates = "tags")
    notes : Mapped[list["Note"]] = relationship(secondary = note_tags, back_populates = "tags")

    def __repr__(self)-> str:
        return f"<Tag id = {self.id} Name = {self.name!r}>"
