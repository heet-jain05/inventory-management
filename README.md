# Inventory Management System

A Python-based Inventory Management System that allows efficient product management, stock tracking, and low stock monitoring using PostgreSQL.

## Features

- Add new products to inventory
- View all available products
- Update product information
- Delete products from inventory
- PostgreSQL database integration
- Automatic low stock report generation
- Environment variable support using `.env`
- Modular project structure

## Technologies Used

- Python 3
- PostgreSQL
- SQL
- UV Package Manager
- Environment Variables (.env)

## Project Structure

```
inventory-management-system/
│
├── db.py
├── main.py
├── products.py
├── seed.py
├── pyproject.toml
├── uv.lock
├── .env
├── README.md
└── .venv/
```

## Low Stock Report

The system automatically identifies products whose quantity falls below the predefined threshold and generates a low stock report for inventory management.

## Database

This project uses PostgreSQL for storing product information including:

- Product Name
- Quantity
- Price
- Category
- Stock Availability

## Learning Outcomes

- PostgreSQL Integration with Python
- Database CRUD Operations
- Environment Variable Management
- Modular Programming
- Inventory Tracking Concepts

## Author

**Heet Jain**