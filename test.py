from models import product
Products=[
    product(id=1,name="Laptop",description="Dell",price=1000,quantity=10),
    product(id=2,name="Mouse",description="Logitech",price=25,quantity=50),
    product(id=3,name="Keyboard",description="Dell",price=75,quantity=20)
]
for i in Products:
    print(Products[i])