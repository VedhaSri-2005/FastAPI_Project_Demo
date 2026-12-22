from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session,engine
import database_modls
from sqlalchemy.orm import Session

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
database_modls.Base.metadata.create_all(bind=engine)

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


# @app.get("/")
# def greet():
#     return "Welcome To Home Page"

products=[
    Product (id=1, name="Phone", description="A smartphone", price=699.99, quantity=50),
    Product (id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=38),
    Product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
    Product (id=4, name="Table", description="A wooden table", price=199.99, quantity=20),
]

def db_init():
    db=session()
    count=db.query(database_modls.Product).count()
    if count == 0:
        for product in products:
            db.add(database_modls.Product(**product.model_dump()))
        db.commit()
        print("Database initialized with sample products.")
    db.close()
db_init()
@app.get("/products/")
def get_product_details(db: Session = Depends(get_db)):
    #db connect
    # db = session()
    # db.query()
    db_products = db.query(database_modls.Product).all()
    return db_products


@app.get("/products/{id}")
def get_product_by_id(id: int,db: Session = Depends(get_db)):
    product = db.query(database_modls.Product).filter(database_modls.Product.id == id).first()
    if product:
        return product
    return {"error": "Product not found"}  

@app.post("/products/")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_modls.Product(**product.model_dump()))
    db.commit()
    # db.refresh(database_modls.Product)
    return {"message": "Product created successfully", "product": product}

@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_modls.Product).filter(database_modls.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return {"message": "Product updated successfully", "product": db_product}
    return {"error": "Product not found"}

@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_modls.Product).filter(database_modls.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "Product deleted successfully"}
    return {"error": "Product not found"}
 


 