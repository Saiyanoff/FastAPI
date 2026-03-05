from models import product
from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def greet():
    return {"message":"HEllO"}

@app.get("/products")
def get_all_products():
    return Products
@app.get("/product_by_ID/{id}")
def get_by_product_id(id:int):
    for i in Products:
        if i.id==id:
            return i
    else:
        return "Product not found"
@app.post("/add_product")
def add_product(product:product):
    Products.append(product)
    return "Product added successfully"
@app.put("/product")
def update_product(id:int,product:product):
    for i in Products:
        if i.id==id:
            i=product
            return "Product updated successfully"
    else:
        return "Product not found"
@app.delete("/product")
def delete_product(id:int):
    for i in Products:
        if i.id==id:
            Products.remove(i)
            return "Product deleted successfully"
    else:
        return "Product not found"
@app.get("/dummy_id/{id}")
def dummy(id:int):
    for i in Products:
        if i.id==id:
            return i
    else:
        return "Product not found"
@app.get("/path_id")
def dummy(id:int):
    for i in Products:
        if i.id==id:
            return i
    else:
        return "Product not found"
Products=[
    product(id=1,name="Laptop",description="Dell",price=1000,quantity=10),
    product(id=2,name="Mouse",description="Logitech",price=25,quantity=50),
    product(id=3,name="Keyboard",description="Dell",price=75,quantity=20)
]
