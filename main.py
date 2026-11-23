from fastapi import FastAPI, Depends, status, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_
import models
import schemas
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blogging Platform API")

@app.get("/")
def root():
    return {"message": "Blog API is working!"}

@app.post("/posts",response_model=schemas.PostResponse, status_code=status.HTTP_201_CREATED)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):
    new_post = models.Post(**post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@app.get("/posts", response_model=list[schemas.PostResponse])
def get_posts(term: str | None = None, db: Session = Depends(get_db)):
    if term:
            posts = db.query(models.Post).filter(
                or_(
                    models.Post.title.ilike(f"%{term}%"),
                    models.Post.content.ilike(f"%{term}%"),
                    models.Post.category.ilike(f"%{term}%")
                )
            ).all()
            return posts
    
    posts = db.query(models.Post).all()
    return posts

@app.get("/posts/{post_id}", response_model=schemas.PostResponse)
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail=f"Post with id {post_id} not found"
    )
    return post

@app.put("/posts/{post_id}", response_model=schemas.PostResponse)
def update_post(
    post_id: int, 
    updated_post: schemas.PostUpdate, 
    db: Session = Depends(get_db)
    ):

    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Post with id {post_id} not found"
        )

    post.title = updated_post.title
    post.content = updated_post.content 
    post.category = updated_post.category
    post.tags = updated_post.tags   

    db.commit()
    db.refresh(post)
    return post

@app.delete("/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Post with id {post_id} not found"
        )
    
    db.delete(post)
    db.commit()
    return None