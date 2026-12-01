# GroceryPOS

A desktop-based Point of Sale and Inventory Management System built with Python and CustomTkinter.

GroceryPOS helps manage grocery store operations, including product inventory, sales transactions, discounts, stock management, and sales tracking.

## Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Point of Sale
![POS](screenshots/pos.png)

### Inventory Management
![Inventory](screenshots/inventory.png)

### Sales History
![Sales History](screenshots/sales.png)

### Transaction Details
![Transaction Details](screenshots/transaction.png)

## Features

- **Dashboard:** Overview of inventory, low-stock products, today's revenue, transactions, and recent sales.
- **Point of Sale:** Product selection, shopping cart, quantity management, discounts, and checkout.
- **Inventory Management:** Add, edit, delete, and restock products.
- **Low Stock Alerts:** Identify products that need restocking.
- **Sales History:** View transactions, search by sale ID or date, and review transaction details.
- **SQLite Database:** Store product and sales records locally.

## Technologies Used

- Python
- CustomTkinter
- SQLite
- Git and GitHub

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/muhammadsaleem12/GroceryPOS.git
   ```

2. Navigate to the project directory:

   ```bash
   cd GroceryPOS
   ```

3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate the virtual environment (Windows):

   ```bash
   .venv\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the Application

```bash
python main.py
```

## Database

GroceryPOS uses SQLite for local data storage. Product and sales records are stored in a local database.

## License

This project is currently available for learning and portfolio purposes.