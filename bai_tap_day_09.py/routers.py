from fastapi import APIRouter,HTTPException,Depends
from schemas import BookResponse
from services import *
from model import BookModel
from database import get_db

router = APIRouter()

@router.get(
    "/books",
    response_model=list[BookResponse]
)
def get_books(
    db: Session = Depends(get_db)
):
    return db.query(BookModel).all()


@router.put(
    "/books/{book_id}",
    response_model=BookResponse
)
def update_book_api(
    book_id: int,
    book_in: BookUpdate,
    db: Session = Depends(get_db)
):
    book = update_book(db, book_id, book_in)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Sách không tồn tại trong hệ thống"
        )

    return book


@router.delete("/books/{book_id}")
def delete_book_api(
    book_id: int,
    db: Session = Depends(get_db)
):
    deleted = delete_book(db, book_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Sách không tồn tại trong hệ thống"
        )

    return {
        "message": f"Đã xóa thành công sách ID {book_id}"
    }