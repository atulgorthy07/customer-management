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
        customer["name"] = name

    if email is not None:
        if not email.strip():
            raise ValueError("Customer email cannot be empty")

        if "@" not in email or "." not in email:
            raise ValueError("Invalid email format")

        for existing_customer in customers:
            if existing_customer["email"].lower() == email.lower() and existing_customer["id"] != customer_id:
                raise ValueError("Email already exists")

            customer["email"] = email  

    if city is not None:
        if not city.strip():
            raise ValueError("City cannot be empty")

        customer["city"] = city            

    return customer 

def delete_customer(customer_id):
    customer = get_customer(customer_id)
    customers.remove(customer)

    return customer

try:
    create_customer("Atul", "atulgorthy@gmail.com", "Hyderabad")
    create_customer("Ashish", "ashishgorthy@gmail.com", "Seattle")
    create_customer("Appu", "appu@gmail.com", "Denver")

except ValueError as error:
    print("Error:", error)

try:
    print(get_customer(10))

except ValueError as error:
    print("Error:", error)       

try:
    print(update_customer(2, email="atulgorthy@gmail.com"))
except ValueError as error:
    print("Error", error)   

try:
    deleted_customer = delete_customer(10)
    print("Deleted customer:", deleted_customer)
except ValueError as error:
    print("Error", error)

print("Remaining customers:", customers)            


print(customers)