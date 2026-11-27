from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware, 
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
    )

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome to Telusko Trac !!!"

products = [
    Product(id=1, name="laptop", description="Lenovo", price=999.0, quantity=10),
    Product(id=2, name="mobile", description="motorola", price=99.0, quantity=10),
    Product(id=3, name="earpods", description="apple", price=99.9, quantity=10),
    Product(id=4, name="tablet", description="ipad", price=99.9, quantity=10),
    Product(id=5, name="imac", description="apple", price=999.99, quantity=10)
]

def get_db(): # Use of this function is, When someone need to access db, he will simply inject this object 'get_db'.
    db = session()
    try:
        yield db
    finally:
        db.close()


def init_db():
    db = session()
    count = db.query(database_models.Product).count

    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump())) # "**" are used to unpack anything from python, model_dump will give you the dictionary from the object
            db.commit()
            
init_db()


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)): # Dependency injected i.e 'get_db'
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first() # we have used filter to select any one object as we use selection in mysql
    # We ahve used this .first() to select any one or the first one in case you find multiple  
    if db_product:
        return db_product
    return "Product not found"

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
    else:    
        return "Product Not Found" 


@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else:
        return "No Product Found"

