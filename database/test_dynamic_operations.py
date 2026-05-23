from dynamic_operations import DynamicOperations

dynamic = DynamicOperations()

# -----------------------------------
# SHOW TABLES
# -----------------------------------

dynamic.show_tables()

# -----------------------------------
# ADD COLUMN
# -----------------------------------

dynamic.add_column(
    "customers",
    "loyalty_points",
    "INT"
)

# -----------------------------------
# DESCRIBE TABLE
# -----------------------------------

dynamic.describe_table("customers")

# -----------------------------------
# CREATE NEW TABLE
# -----------------------------------

dynamic.create_table(
    "offers",
    """
    offer_id INT PRIMARY KEY AUTO_INCREMENT,
    offer_name VARCHAR(100),
    discount_percentage FLOAT
    """
)

# -----------------------------------
# SHOW TABLES AGAIN
# -----------------------------------

dynamic.show_tables()

# -----------------------------------
# CLOSE CONNECTION
# -----------------------------------

dynamic.close_connection()