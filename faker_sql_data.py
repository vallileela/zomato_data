import mysql.connector
from faker import Faker
import random
from datetime import timedelta

# -----------------------------------
# MYSQL CONNECTION
# -----------------------------------

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="valli@123",
    
)

cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS zomato_db")

cursor.execute("USE zomato_db")
print("Database connected successfully!")

fake = Faker()

# -----------------------------------
# CREATE TABLES
# -----------------------------------

# CUSTOMERS TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(50),
    location VARCHAR(255),
    signup_date DATE,
    is_premium BOOLEAN,
    preferred_cuisine VARCHAR(100),
    total_orders INT,
    average_rating FLOAT
)
""")

# RESTAURANTS TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS restaurants (
    restaurant_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255),
    cuisine_type VARCHAR(100),
    location VARCHAR(255),
    owner_name VARCHAR(255),
    average_delivery_time INT,
    contact_number VARCHAR(50),
    rating FLOAT,
    total_orders INT,
    is_active BOOLEAN
)
""")

# DELIVERY PERSONS TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS delivery_persons (
    delivery_person_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255),
    contact_number VARCHAR(50),
    vehicle_type VARCHAR(100),
    total_deliveries INT,
    average_rating FLOAT,
    location VARCHAR(255)
)
""")

# ORDERS TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders_table (
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT,
    restaurant_id INT,
    order_date DATETIME,
    delivery_time DATETIME,
    status VARCHAR(100),
    total_amount FLOAT,
    payment_mode VARCHAR(100),
    discount_applied FLOAT,
    feedback_rating INT,

    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id),

    FOREIGN KEY (restaurant_id)
    REFERENCES restaurants(restaurant_id)
)
""")

# DELIVERIES TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS deliveries (
    delivery_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT,
    delivery_person_id INT,
    delivery_status VARCHAR(100),
    distance FLOAT,
    delivery_time INT,
    estimated_time INT,
    delivery_fee FLOAT,
    vehicle_type VARCHAR(100),

    FOREIGN KEY (order_id)
    REFERENCES orders_table(order_id),

    FOREIGN KEY (delivery_person_id)
    REFERENCES delivery_persons(delivery_person_id)
)
""")

print("Tables created successfully!")

# -----------------------------------
# INSERT CUSTOMERS
# -----------------------------------

cuisines = [
    "Indian",
    "Chinese",
    "Italian",
    "Mexican",
    "Thai"
]

for _ in range(100):

    query = """
    INSERT INTO customers (
        name,
        email,
        phone,
        location,
        signup_date,
        is_premium,
        preferred_cuisine,
        total_orders,
        average_rating
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        fake.name(),
        fake.email(),
        fake.phone_number(),
        fake.city(),
        fake.date_between(start_date="-2y", end_date="today"),
        random.choice([True, False]),
        random.choice(cuisines),
        random.randint(1, 50),
        round(random.uniform(1, 5), 1)
    )

    cursor.execute(query, values)

print("Customers inserted!")

# -----------------------------------
# INSERT RESTAURANTS
# -----------------------------------

for _ in range(30):

    query = """
    INSERT INTO restaurants (
        name,
        cuisine_type,
        location,
        owner_name,
        average_delivery_time,
        contact_number,
        rating,
        total_orders,
        is_active
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        fake.company(),
        random.choice(cuisines),
        fake.city(),
        fake.name(),
        random.randint(20, 60),
        fake.phone_number(),
        round(random.uniform(1, 5), 1),
        random.randint(50, 1000),
        random.choice([True, False])
    )

    cursor.execute(query, values)

print("Restaurants inserted!")

# -----------------------------------
# INSERT DELIVERY PERSONS
# -----------------------------------

vehicles = ["Bike", "Scooter", "Car"]

for _ in range(20):

    query = """
    INSERT INTO delivery_persons (
        name,
        contact_number,
        vehicle_type,
        total_deliveries,
        average_rating,
        location
    )
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (
        fake.name(),
        fake.phone_number(),
        random.choice(vehicles),
        random.randint(50, 500),
        round(random.uniform(1, 5), 1),
        fake.city()
    )

    cursor.execute(query, values)

print("Delivery persons inserted!")

# -----------------------------------
# INSERT ORDERS
# -----------------------------------

payment_modes = [
    "Cash",
    "UPI",
    "Credit Card",
    "Debit Card"
]

statuses = [
    "Pending",
    "Delivered",
    "Cancelled"
]

for _ in range(500):

    order_date = fake.date_time_between(
        start_date="-6months",
        end_date="now"
    )

    delivery_datetime = (
        order_date +
        timedelta(minutes=random.randint(20, 90))
    )

    query = """
    INSERT INTO orders_table (
        customer_id,
        restaurant_id,
        order_date,
        delivery_time,
        status,
        total_amount,
        payment_mode,
        discount_applied,
        feedback_rating
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        random.randint(1, 100),
        random.randint(1, 30),
        order_date,
        delivery_datetime,
        random.choice(statuses),
        round(random.uniform(100, 2000), 2),
        random.choice(payment_modes),
        round(random.uniform(0, 300), 2),
        random.randint(1, 5)
    )

    cursor.execute(query, values)

print("Orders inserted!")

# -----------------------------------
# INSERT DELIVERIES
# -----------------------------------

delivery_statuses = [
    "On the way",
    "Delivered",
    "Delayed"
]

for order_id in range(1, 501):

    query = """
    INSERT INTO deliveries (
        order_id,
        delivery_person_id,
        delivery_status,
        distance,
        delivery_time,
        estimated_time,
        delivery_fee,
        vehicle_type
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        order_id,
        random.randint(1, 20),
        random.choice(delivery_statuses),
        round(random.uniform(1, 20), 2),
        random.randint(15, 90),
        random.randint(20, 60),
        round(random.uniform(20, 150), 2),
        random.choice(vehicles)
    )

    cursor.execute(query, values)

print("Deliveries inserted!")

# -----------------------------------
# COMMIT CHANGES
# -----------------------------------

conn.commit()

print("All fake data inserted successfully!")

# -----------------------------------
# CLOSE CONNECTION
# -----------------------------------

cursor.close()
conn.close()

print("MySQL connection closed.")