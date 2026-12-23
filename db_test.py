import psycopg
from getpass import getpass


DB_CONFIG = {
    "host": "localhost",
    "dbname": "studenthub",
    "user": "studenthub_app",
    "password": getpass("Enter PostgreSQL password: "),
    "port": 5432
}


def validate_customer(name, email, city=None):

    # Validate name
    if not name or not name.strip():
        raise ValueError("Customer name cannot be empty!")

    name = name.strip()

    # Validate email
    if not email or not email.strip():
        raise ValueError("Email cannot be empty!")

    email = email.strip().lower()

    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError("Please enter a valid email address!")

    # Validate city
    if city is not None:
        if not city.strip():
            raise ValueError("City cannot be blank!")

        city = city.strip()

    return name, email, city


try:
    name = input("Enter customer name: ")
    email = input("Enter customer email: ")
    city = input("Enter customer city (optional): ")

    if not city.strip():
        city = None

    name, email, city = validate_customer(name, email, city)

    with psycopg.connect(**DB_CONFIG) as conn:

        print("\nConnected to PostgreSQL successfully!")

        with conn.cursor() as cur:

            cur.execute(
                """
                INSERT INTO customers (name, email, city)
                VALUES (%s, %s, %s)
                RETURNING id;
                """,
                (name, email, city)
            )

            customer_id = cur.fetchone()[0]

            print(f"Customer created successfully! ID: {customer_id}")

            cur.execute(
                """
                SELECT id, name, email, city
                FROM customers
                ORDER BY id;
                """
            )

            customers = cur.fetchall()

            print("\nCustomer Records:")

            for customer in customers:
                print(customer)


except ValueError as error:
    print("Validation error:", error)

except psycopg.errors.UniqueViolation:
    print("Error: This email already exists!")

except psycopg.OperationalError:
    print("Database connection failed. Check whether PostgreSQL is running.")

except psycopg.Error:
    print("A database error occurred. Please check the database configuration.")