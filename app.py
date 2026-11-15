import json

customers = []
next_customer_id = 1

def create_customer(name, email, city = None):
    global next_customer_id

    if not name or not name.strip():
        raise ValueError("Customer name cannot be empty")

    if not email or not email.strip():
        raise ValueError("Customer email cannot be empty")

    if "@" not in email or "." not in email:
        raise ValueError("Invalid email format")

    for existing_customer in customers:
        if existing_customer["email"].lower() == email.lower():
            raise ValueError("Email already exists")

    if city is not None and not city.strip():
        raise ValueError("City cannot be empty")
    
    customer = {
        "id" : next_customer_id,
        "name" : name,
        "email" : email,
        "city" : city
    }
    
    customers.append(customer)
    next_customer_id += 1

    save_customers()
    
    return customer

def get_customer(customer_id):
    for customer in customers:
        if customer["id"] == customer_id:
            return customer

    raise ValueError("Customer not found")

def update_customer(customer_id, name=None, email=None, city=None):
    customer = get_customer(customer_id)
    if name is not None:
        if not name.strip():
            raise ValueError("Customer name cannot be empty")
        

    if email is not None:
        if not email.strip():
            raise ValueError("Customer email cannot be empty")

        if "@" not in email or "." not in email:
            raise ValueError("Invalid email format")

        for existing_customer in customers:
            if existing_customer["email"].lower() == email.lower() and existing_customer["id"] != customer_id:
                raise ValueError("Email already exists")

             

    if city is not None:
        if not city.strip():
            raise ValueError("City cannot be empty")

    if name is not None:
            customer["name"] = name

    if email is not None:
            customer["email"] = email

    if city is not None:
            customer["city"] = city   

    save_customers()             

    return customer 

def delete_customer(customer_id):
    customer = get_customer(customer_id)
    customers.remove(customer)

    save_customers()

    return customer

def list_customers():
    if not customers:
        print("No customers found.")
        return

    for customer in customers:
        print(customer)

def save_customers():
    data = {

        "customers" : customers,
        "next_customer_id" : next_customer_id
    }


    with open("customers.json", "w") as file:
        json.dump(data, file, indent = 4)  

def load_customers():
    global customers, next_customer_id

    try:
        with open("customers.json", "r") as file:
            data = json.load(file)

            customers = data["customers"]
            next_customer_id = data["next_customer_id"]

    except FileNotFoundError:
        customers = []
        next_customer_id = 1
        
load_customers()   

print("loaded customers:", customers)
print("Next customer ID:", next_customer_id)

try:
    create_customer("Test User", "invalid-email", "Hyderabad")
except ValueError as error:
    print("Error:", error)

print("Customers after invalid creation:", customers)

try:
    create_customer("Another User", "ASHISHGORTHY18@GMAIL.COM")
except ValueError as error:
    print("Error;", error)    

# try:
    # deleted_customer = delete_customer(5)
    # print("Deleted cusomer:", deleted_customer)
# except ValueError as error:
    # print("Error:", error)    

# try:
    # print(get_customer(100))
# except ValueError as error:
    # print("Error:", error)   

# try:
    # update_customer(100, name = "Test User")
# except ValueError as error:
    # print("Error:", error)  

# try:
    # delete_customer(100)
# except ValueError as error:
    # print("Error:", error)              

# update_customer(7, city = "Chennai")

# update_customer(
    # 7,
    # name = "Madhu Reddy",
    # email = "innvalid-email"
# )

# print("Updated customer:", get_customer(7))

# create_customer(
    # "Test User",
    # "testuser@gmail.com",
    # "    "
# )

# create_customer(
    # "Test User",
    # "Invalid-email",
    # Hyderabad"
# )

# create_customer(
    # "",
    # "testuser@gmail.com",
    # "Hyderabad"
# )

# create_customer(
    # "Test User",
    # "madhu@gmail.com",
    # "Hyderabad"
# )

# new_customer = create_customer(
    # "Madhu",
    # "madhu@gmail.com",
    # "Chennai"
# )

# print("New customer:", new_customer)

# deleted_customer = delete_customer(6)

# print("Deleted customer:", deleted_customer)
# print("Next customer ID:", next_customer_id)


# new_customer = create_customer(
    # "Preethi",
    # "preethireddy@gmail.com",
    # "Canada"
# )

# print("New_customer:", new_customer)
# try:
    # create_customer("Atul", "atulgorthy@gmail.com", "Hyderabad")
    # create_customer("Ashish", "ashishgorthy@gmail.com", "Seattle")
    # create_customer("Appu", "appu@gmail.com", "Denver")
    # create_customer("Sai", "atulgorthy@gamil.com","Texas")
    # create_customer("    ","random@gmail.com", "UK")

# except ValueError as error:
    # print("Error:", error)

# try:
    # print(get_customer(10))

# except ValueError as error:
    # print("Error:", error)       

# try:
    # print(update_customer(2, name = "Ashish Gorthy", email = "ashishgorthy17@gmail.com"))
# except ValueError as error:
    # print("Error", error)

# try:
    # update_customer(2, name = "Ashish Gorthy", email = "invalid-email")
# except ValueError as error:
    # print("Error:", error)

# print("Ashish after invalid email update:", get_customer(2))            

# try:
    # deleted_customer = delete_customer(1)
    # print("Deleted customer:", deleted_customer)
# except ValueError as error:
    # print("Error", error)

# try:
    # new_customer = create_customer("Mohana", "mohana@gmail.com","Arizona")
    # print("New customer:",new_customer)
# except ValueError as error:
    # print("Error:",error)        

# print("Remaining customers:", customers)            


# print(customers)

# print("All customers:")
# list_customers()

# try:
    # update_customer(2, name = "    ")
# except ValueError as error:
    # print("Error:", error)

# print("Ashish after invalid update:", get_customer(2))

print("All customers:")
list_customers()



