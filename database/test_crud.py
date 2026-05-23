from crud_operations import CRUDOperations

crud = CRUDOperations()

# -----------------------------------
# INSERT CUSTOMER
# -----------------------------------

crud.add_customer(
    "Arun",
    "arun@gmail.com",
    "9876543210",
    "Chennai",
    "2025-05-20",
    True,
    "Indian",
    10,
    4.5
)

# -----------------------------------
# VIEW CUSTOMERS
# -----------------------------------

crud.view_customers()

# -----------------------------------
# SEARCH CUSTOMER
# -----------------------------------

crud.search_customer(1)

# -----------------------------------
# UPDATE CUSTOMER
# -----------------------------------

crud.update_customer_location(
    1,
    "Bangalore"
)

# -----------------------------------
# DELETE CUSTOMER
# -----------------------------------

crud.delete_customer(2)

# -----------------------------------
# CLOSE CONNECTION
# -----------------------------------

crud.close_connection()