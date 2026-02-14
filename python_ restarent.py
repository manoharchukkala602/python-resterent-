import json
from datetime import datetime
FILE_NAME ="data.json"
def load_data():
    try:
        with open(FILE_NAME ,"r") as f:
            return json.load(f)
    except FileNotFoundError:
        return{
            
            "menu":[
                {"id" :1, "name":"burgger" ,"price":290},
                {"id" :2, "name": "egg puff" ,"price":40},
                {"id" :3,"name": "cuury puff", "price":35},
                {"id" :4,"name" :"chilli chicken","price":240},
                {"id":5,"name":"chicken lolipop", "price":170},
                {"id":6,"name":"chicken biriyani","price":180},
                {"id":7,"name" :"pizza","price":190},
                {"id":8,"name":"chicken chips","price":160},
                {"id" :9,"name" :"dum biriyani","price":230},
                 ],
                 
        "orders": []
                 
            
            }
def save_data(data):
    with open(FILE_NAME,"w") as f:
        json.dump(data,f,indent =4)
data = load_data()
cart =[]
def view_menu():
    print("_____food menu____")
    data =load_data()
    
    for food in data["menu"]:
        print(food["id"],food["name"],food["price"])

def add_to_cart():
    try:
        fid =int(input("Enter food token id :"))
        for item in data["menu"]:
            if fid == data.get("id",0):
                print(item["id"],":",item["name"], ":",item["price"])
        qty =int(input("Enter your quantity:"))
        if qty <=0:
            print("not available this type of food")
            return
        food ={
            "name":item["name"],
            "id":item["id"],
            "price":item["price"],
            "qty":qty,
            "total":item["price"] *qty
            }
        cart.append(food)
        print("__your food is select in cart so will get ready few minutes___")
    except ValueError:
        print("invalid")

def view_cart():
    if not cart:
        print("no item is not found in cart")
        return
    total =0
    for item in cart:
        print(item["name"],":",item["id"],":",item["price"])
        print("___your bill is generated total:",item["total"])
def order_place():
    if not cart:
        print("no order ")
        return
    customer = input("Enter the customer name:")
    total = sum(item["total"] for item in cart)
    oreder ={
        "customer name" :customer,
        "itme":cart.copy(),
        "total": total,
        "date": datetime.now().strftime("%Y-%m-%d:%H:%M"),
        }
    data["orders"].append(oreder)
    save_data(data)
    
def view_order():
    if not data["orders"]:
        print("orders are not foound")
        return
    print("____order history___")
    for o in data["orders"]:
        print(o["name"],":",o["id"],":",o["price"],":",o["total"])

        print("_____total bill___",o["total"])

while True:
    print("______welcome to python restarent______")
    print("1.view_menu")
    print("2. add to cart")
    print("3. order place")
    print("4. order hisory")
    print("5 .view cart or draw cart")
    choice = input("____Enter your food choice which you want___:")
    if choice == "1":
        view_menu()
    elif choice == "2":
        add_to_cart()
    elif choice =="3":
        order_place()
    elif choice == "4":
        view_order()
    elif choice == "5":
        view_cart()
        break
    else:
        print("thank you for visit")
        
    

        
        
        
    
        

        
    
            

        
        
        
