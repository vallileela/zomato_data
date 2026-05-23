from db_connection import DatabaseConnection


class CRUDOperations:

    def __init__(self):

        # Create DB connection object
        self.db = DatabaseConnection()

        # Get cursor and connection
        self.cursor = self.db.get_cursor()
        self.conn = self.db.get_connection()

    # -----------------------------------
    # INSERT CUSTOMER
    # -----------------------------------

    def add_customer(
        self,
        name,
        email,
        phone,
        location,
        signup_date,
        is_premium,
        preferred_cuisine,
        total_orders,
        average_rating
    ):

        try:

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

            self.cursor.execute(query, values)

            self.conn.commit()

            print("Customer added successfully!")

        except Exception as e:
            print("Error while inserting customer:", e)

    # -----------------------------------
    # VIEW CUSTOMERS
    # -----------------------------------

    def view_customers(self):

        try:

            query = "SELECT * FROM customers"

            self.cursor.execute(query)

            rows = self.cursor.fetchall()

            for row in rows:
                print(row)

        except Exception as e:
            print("Error while fetching customers:", e)

    # -----------------------------------
    # UPDATE CUSTOMER
    # -----------------------------------

    def update_customer_location(
        self,
        customer_id,
        new_location
    ):

        try:

            query = """
            UPDATE customers
            SET location = %s
            WHERE customer_id = %s
            """

            values = (
                new_location,
                customer_id
            )

            self.cursor.execute(query, values)

            self.conn.commit()

            print("Customer updated successfully!")

        except Exception as e:
            print("Error while updating customer:", e)

    # -----------------------------------
    # DELETE CUSTOMER
    # -----------------------------------

    def delete_customer(self, customer_id):

        try:

            # -----------------------------------
            # DELETE DELIVERIES FIRST
            # -----------------------------------

            delete_deliveries_query = """
            DELETE FROM deliveries
            WHERE order_id IN (
                SELECT order_id
                FROM (
                    SELECT order_id
                    FROM orders_table
                    WHERE customer_id = %s
                ) AS temp_table
            )
            """

            self.cursor.execute(
                delete_deliveries_query,
                (customer_id,)
            )

            # -----------------------------------
            # DELETE ORDERS
            # -----------------------------------

            delete_orders_query = """
            DELETE FROM orders_table
            WHERE customer_id = %s
            """

            self.cursor.execute(
                delete_orders_query,
                (customer_id,)
            )

            # -----------------------------------
            # DELETE CUSTOMER
            # -----------------------------------

            delete_customer_query = """
            DELETE FROM customers
            WHERE customer_id = %s
            """

            self.cursor.execute(
                delete_customer_query,
                (customer_id,)
            )

            # -----------------------------------
            # COMMIT
            # -----------------------------------

            self.conn.commit()

            print("Customer deleted successfully!")

        except Exception as e:

            print("Error while deleting customer:", e)

    # -----------------------------------
    # SEARCH CUSTOMER
    # -----------------------------------

    def search_customer(self, customer_id):

        try:

            query = """
            SELECT * FROM customers
            WHERE customer_id = %s
            """

            values = (customer_id,)

            self.cursor.execute(query, values)

            row = self.cursor.fetchone()

            print(row)

        except Exception as e:
            print("Error while searching customer:", e)

    # -----------------------------------
    # CLOSE CONNECTION
    # -----------------------------------

    def close_connection(self):

        self.db.close()