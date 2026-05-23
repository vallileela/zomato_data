### Zomato Food Delivery Data Insights
A complete end-to-end data analytics and database management project built using:
    Python
    MySQL
    Streamlit
    Faker
    Pandas
This project simulates a real-world Zomato-like food delivery platform and provides:
    database management
    CRUD operations
    dynamic schema modification
    analytical dashboards
    business insights
📌 Project Features
✅ Faker Data Generation
    Synthetic customer data
    Restaurant details
    Orders and deliveries
    Randomized realistic datasets
✅ MySQL Database Integration
    MySQL database creation
    Table relationships
    Foreign key constraints
    Data population
✅ CRUD Operations
    Add customers
    View customer details
    Update customer information
    Delete customers safely
✅ Dynamic Database Operations
    Add columns dynamically
    Create tables dynamically
    View schema details
✅ Analytics Dashboard
    Top customers
    Popular cuisines
    Revenue analysis
    Delivery performance
    Order status insights
    Premium vs non-premium users
## Technologies Used
| Technology | Purpose               |
| ---------- | --------------------- |
| Python     | Backend Logic         |
| MySQL      | Database              |
| Streamlit  | Frontend UI           |
| Faker      | Dummy Data Generation |
| Pandas     | Data Analysis         |
| SQL        | Querying & Analytics  |
## 📂 Project Structure
zomata_data/
│
├── zomato_app.py
├── faker_sql_data.py
├── requirements.txt
├── database/
│   ├── db_connection.py
│   ├── crud_operations.py
│   ├── dynamic_operations.py
│
└── zomato_env/
## 🚀 Run Streamlit Application
streamlit run zomato_app.py
## 📊 Analytics Included
## Customer Insights
    Top customers
    Highly rated customers
    Premium users
    Restaurant Insights
    Top restaurants by revenue
    Cuisine analysis
## Order Insights
    Order status analysis
    Average order value
    Revenue by payment method
## Delivery Insights
    Delivery performance
    Completed vs pending deliveries
## SQL Concepts Used
    JOINS
    GROUP BY
    ORDER BY
    Aggregate Functions
    Foreign Keys
    Referential Integrity
    Nested Queries
## Dashboard Features
    Interactive sidebar navigation
    KPI metrics
    Dynamic charts
    Data tables
    CRUD forms
## Database Relationships
customers
   ↓
orders_table
   ↓
deliveries

Foreign key constraints are implemented to maintain data consistency.

## Future Enhancements
    User authentication
    Restaurant recommendation system
    Machine learning predictions
    Interactive Plotly dashboards
    Export reports to CSV/PDF
