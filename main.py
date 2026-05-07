from fastapi import FastAPI
from models import Product

app = FastAPI()

@app.get("/")
def greet():
    return "Welcome"

products = [

 
    Product(id=1, name= 'Phone', description = 'Budget Phone', price= 99,quantity= 100),
    Product(id=2, name='lao', description= 'Budget lap', price= 9000,quantity=200)
    ]

@app.get("/products")
def get_all_products():
    return products

@app.get("/product/{id}")
def get_product_by_id(id:int):
    for product in products:
        if product.id == id:
            return product
    return "product Not found"

@app.post("/product")
def add_product(product:Product):
    products.append(product)
    return product



           
            




