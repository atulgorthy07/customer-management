# Customer Management System

A beginner-friendly command-line application built using Python to manage customer records.

This project supports the five basic customer management operations:

- Create a customer
- Retrieve a customer by ID
- List all customers
- Update customer details
- Delete a customer

Customer records are initially managed in Python memory and are persisted in a local JSON file (`customers.json`) so that data remains available after restarting the application.

## Technologies Used

- **Programming Language:** Python 3.14
- **Data Storage:** JSON
- **Version Control:** Git
- **Remote Repository:** GitHub
- **Code Editor:** Visual Studio Code

## Installation and Setup

### Prerequisites

- Python 3.14 or later
- Git (optional, for version control)

### Run the Application

1. Clone the repository:

   ```bash
   git clone https://github.com/atulgorthy07/customer-management.git
   ```

2. Navigate to the project folder:

   ```bash
   cd customer-management
   ```

3. Run the application:

   ```bash
   python app.py
   ```

## Data Storage

The application uses a local JSON file (`customers.json`) to store customer records.

- Customer records are loaded from the JSON file when the application starts.
- If the file does not exist, the application starts with an empty customer list.
- Successful create, update, and delete operations are saved to the JSON file.
- The next customer ID is stored separately to prevent deleted IDs from being reused.

## Validation Rules

- Customer name is required and cannot be blank.
- Email is required and must follow a basic email format.
- Email addresses must be unique, regardless of letter casing.
- City is optional, but cannot be blank when provided.
- Invalid create and update operations must not modify existing customer records.
- Requests involving nonexistent customer IDs return a clear error.

## Project Structure

```text
customer-management/
│
├── app.py
├── customers.json
├── README.md
└── .gitignore
```

## Resetting Demo Data

To start with fresh customer records:

1. Close the running application.
2. Open `customers.json`.
3. Reset its contents to an empty customer list and set the next ID to 1:

   ```json
   {
     "customers": [],
     "next_customer_id": 1
   }
   ```

4. Save the file and run the application again.

**Note:** Resetting the JSON file permanently removes the existing demo customer records.
