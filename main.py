from fastapi import FastAPI 
from fastapi.params import Body 
from pydantic import BaseModel 
from customer import Customer 

app = FastAPI()

# List of Customers' info 
customers = [
    Customer(id=1, name="John Doe", email="john@example.com"),
    Customer(id=2, name="Jane Smith", email="jane@example.com"),
] 

# Item model 
class Item(BaseModel):
    name: str
    price: float

items = [] 


"""
Start of trying get func
"""
@app.get("/") 
def root():
    return "Hello World. Welcome to FastAPI"
    # return {"message": "Hello World"}
    # return [1,2,3,4]
    # return 123

@app.get("/plus")
def add():
    return f"2 + 2 = {2 + 2}"

@app.get("/customers")
def get_customers():
    return customers 

@app.get("/customer/{id}") 
def get_customer_info(id: int): 
    for customer in customers: 
        if customer.id == id: 
            return customer  
    return "Customer does not exist" 

@app.get("/print_items") 
def print_items():
    return {"items": items} 
# end of trying get func 


"""
start of trying POST func 
"""
@app.post("/customer") 
def add_customer(customer: Customer):
    if len(customers) == 0:
        customer.id = 1
    else:
        customer.id = customers[-1].id + 1
    customers.append(customer)
    return f"Customer '{customer.name}' added successfully! The email is {customer.email}"

@app.post("/items") 
def create_item(item: Item):
    items.append(item)
    return f"Item '{item.name}' created successfully! The amount is {item.price}"
# end of trying POST func


"""
start of trying put func
"""
@app.put("/")
def update_item(item: Item):
    for i in range(len(items)):
        if items[i].name == item.name:
            items[i] = item
            return f"Item '{item.name}' updated successfully! The amount is {item.price}"
    return f"Item '{item.name}' not found."
# end of trying put func 


# """
# start of trying PATCH func
# """

# end of trying PATCH func


# """
# start of trying DELETE func
# """

# end of trying DELETE func

# before push to github