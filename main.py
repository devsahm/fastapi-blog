from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from models import (
    Base,
    Comment,
    CommentIn,
    CommentOut,
    Post,
    PostIn,
    PostOut,
    SessionLocal,
    engine,
)

Base.metadata.create_all(engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def find_post(db: Session, id: int):
    post = db.query(Post).filter(Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


def find_comment(db: Session, id: int):
    comment = db.query(Comment).filter(Comment.id == id).first()
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    return comment


# posts
@app.get("/posts", response_model=list[PostOut])
def get_posts(db: Session = Depends(get_db)):
    return db.query(Post).order_by(Post.id.desc()).all()


@app.get("/posts/{id}", response_model=PostOut)
def get_post(id: int, db: Session = Depends(get_db)):
    return find_post(db, id)


@app.post("/posts", response_model=PostOut, status_code=201)
def create_post(data: PostIn, db: Session = Depends(get_db)):
    post = Post(title=data.title, content=data.content, author=data.author)
    db.add(post)
    db.commit()
    return post


@app.put("/posts/{id}", response_model=PostOut)
def update_post(id: int, data: PostIn, db: Session = Depends(get_db)):
    post = find_post(db, id)
    post.title = data.title
    post.content = data.content
    post.author = data.author
    db.commit()
    return post


@app.delete("/posts/{id}", status_code=204)
def delete_post(id: int, db: Session = Depends(get_db)):
    post = find_post(db, id)
    db.delete(post)
    db.commit()


# comments
@app.get("/posts/{id}/comments", response_model=list[CommentOut])
def get_comments(id: int, db: Session = Depends(get_db)):
    post = find_post(db, id)
    return post.comments


@app.post("/posts/{id}/comments", response_model=CommentOut, status_code=201)
def create_comment(id: int, data: CommentIn, db: Session = Depends(get_db)):
    post = find_post(db, id)
    comment = Comment(post_id=post.id, author=data.author, text=data.text)
    db.add(comment)
    db.commit()
    return comment


@app.get("/comments/{id}", response_model=CommentOut)
def get_comment(id: int, db: Session = Depends(get_db)):
    return find_comment(db, id)


@app.put("/comments/{id}", response_model=CommentOut)
def update_comment(id: int, data: CommentIn, db: Session = Depends(get_db)):
    comment = find_comment(db, id)
    comment.author = data.author
    comment.text = data.text
    db.commit()
    return comment


@app.delete("/comments/{id}", status_code=204)
def delete_comment(id: int, db: Session = Depends(get_db)):
    comment = find_comment(db, id)
    db.delete(comment)
    db.commit()
