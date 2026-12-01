# 🛒 GroceryPOS — Point of Sale & Inventory Management System

**From learning Python to building something real.**

GroceryPOS is a desktop-based Point of Sale and Inventory Management System built with Python and CustomTkinter. It is designed to help manage everyday grocery store operations, from handling products and stock to processing sales and tracking revenue.

This is an independent portfolio project I built to put my Python knowledge into practice after completing two learning milestones:

- 🎓 **Python Programming — CodeWithHarry:** Completed a 10-hour Python course on YouTube.
- 🏆 **freeCodeCamp Python Certification:** Successfully completed the Python certification.

Rather than stopping at course exercises, I wanted to challenge myself by building a complete application, working through its database structure, business logic, user interface, and integration myself.

**GroceryPOS is hands-on development, not a vibe-coded project.** I built it step by step to strengthen my understanding of Python and practical software development.

---

## 📸 Application Preview

### Dashboard
Get an overview of store activity, including low-stock products, inventory count, today's revenue, transactions, and recent sales.

![Dashboard](screenshots/dashboard.png)

### Point of Sale
Select products, manage the shopping cart, apply discounts, and process customer transactions.

![Point of Sale](screenshots/pos.png)

### Inventory Management
Add new products, update product information, restock inventory, and monitor low-stock items.

![Inventory Management](screenshots/inventory.png)

### Sales History
Review previous transactions, search by sale ID or date, and monitor revenue statistics.

![Sales History](screenshots/sales.png)

### Transaction Details
View individual transaction receipts with product details, quantities, subtotal, discount, and final amount.

![Transaction Details](screenshots/transaction.png)

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 📊 Dashboard | Sales overview, inventory statistics, and recent transactions |
| 🛍️ Point of Sale | Product selection and interactive shopping cart |
| 💰 Discount System | Percentage-based discounts and automatic total calculations |
| 📦 Inventory Management | Add, edit, delete, and restock products |
| ⚠️ Low Stock Alerts | Identify products that need restocking |
| 🧾 Transaction Records | Save and review completed sales |
| 🔎 Sales Search | Search transactions by sale ID or date |
| 🗄️ SQLite Database | Persistent local storage for products and sales |

---

## 🛠️ Built With

- **Python** — Application logic and backend operations
- **CustomTkinter** — Desktop graphical user interface
- **SQLite** — Local database management
- **Git & GitHub** — Version control and project publishing

---

## 🧠 What I Learned Building This Project

This project helped me move beyond basic Python exercises and apply programming concepts in a practical application.

Some of the concepts I worked with include:

- Object-Oriented Programming (OOP)
- Classes, methods, and modular code organization
- CRUD operations and database integration
- SQL queries and relational database concepts
- Input validation and error handling
- Event-driven GUI programming
- Managing application state and communication between pages
- Git version control and GitHub publishing

One of the biggest learning experiences was connecting multiple parts of an application so that inventory changes, sales transactions, and dashboard statistics stay synchronized.

---

## 🚀 Getting Started

### Requirements

- Python 3.10 or newer
- pip

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/muhammadsaleem12/GroceryPOS.git
```

**2. Navigate to the project directory**

```bash
cd GroceryPOS
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the environment (Windows)**

```bash
.venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
python main.py
```

The SQLite database is created locally when the application initializes.

---

## 📁 Project Structure

```text
GroceryPOS/
│
├── main.py
├── database.py
│
├── pages/
│   ├── dashboard.py
│   ├── pos.py
│   ├── inventory.py
│   └── sales.py
│
├── data/
│   └── grocerypos.db
│
├── screenshots/
│
├── requirements.txt
└── README.md
```

---

## 🎯 Project Purpose

GroceryPOS is an independent learning and portfolio project developed to turn foundational Python knowledge into practical software development experience.

It represents an important step in my journey toward becoming a Python developer, with a growing interest in backend development, APIs, and building useful software products.

**Learning the fundamentals was the beginning. Building with them was the next step.**

---

⭐ If you find this project interesting, feel free to explore the repository!

**Developer:** Muhammad Saleem  
**GitHub:** [@muhammadsaleem12](https://github.com/muhammadsaleem12)