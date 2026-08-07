from sqlalchemy.orm import Session
from schemas import BookCreate,BookUpdate
from model import BookModel

def add_book(db:Session, book_create: BookCreate):
    new_book = BookModel(**book_create.model_dump())

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book


def update_book(db: Session, book_id: int, book_in: BookUpdate):
    db_book = (
        db.query(BookModel)
        .filter(BookModel.id == book_id)
        .first()
    )

    if db_book is None:
        return None

    update_data = book_in.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_book, key, value)

    db.commit()
    db.refresh(db_book)

    return db_book


def delete_book(db: Session, book_id: int) -> bool:
    db_book = (
        db.query(BookModel)
        .filter(BookModel.id == book_id)
        .first()
    )

    if db_book is None:
        return False

    db.delete(db_book)
    db.commit()

    return True