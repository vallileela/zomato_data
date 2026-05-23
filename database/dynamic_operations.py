from db_connection import DatabaseConnection


class DynamicOperations:

    def __init__(self):

        self.db = DatabaseConnection()

        self.cursor = self.db.get_cursor()

        self.conn = self.db.get_connection()

    # -----------------------------------
    # CREATE NEW TABLE
    # -----------------------------------

    def create_table(self, table_name, columns):

        try:

            query = f"""
            CREATE TABLE IF NOT EXISTS {table_name} (
                {columns}
            )
            """

            self.cursor.execute(query)

            self.conn.commit()

            print(f"Table '{table_name}' created successfully!")

        except Exception as e:

            print("Error creating table:", e)

    # -----------------------------------
    # ADD NEW COLUMN
    # -----------------------------------

    def add_column(
        self,
        table_name,
        column_name,
        datatype
    ):

        try:

            query = f"""
            ALTER TABLE {table_name}
            ADD COLUMN {column_name} {datatype}
            """

            self.cursor.execute(query)

            self.conn.commit()

            print(
                f"Column '{column_name}' added successfully!"
            )

        except Exception as e:

            print("Error adding column:", e)

    # -----------------------------------
    # DROP COLUMN
    # -----------------------------------

    def drop_column(
        self,
        table_name,
        column_name
    ):

        try:

            query = f"""
            ALTER TABLE {table_name}
            DROP COLUMN {column_name}
            """

            self.cursor.execute(query)

            self.conn.commit()

            print(
                f"Column '{column_name}' deleted successfully!"
            )

        except Exception as e:

            print("Error deleting column:", e)

    # -----------------------------------
    # SHOW TABLES
    # -----------------------------------

    def show_tables(self):

        try:

            self.cursor.execute("SHOW TABLES")

            tables = self.cursor.fetchall()

            print("\nTables in Database:\n")

            for table in tables:
                print(table[0])

        except Exception as e:

            print("Error fetching tables:", e)

    # -----------------------------------
    # DESCRIBE TABLE
    # -----------------------------------

    def describe_table(self, table_name):

        try:

            query = f"DESCRIBE {table_name}"

            self.cursor.execute(query)

            rows = self.cursor.fetchall()

            print(f"\nSchema of {table_name}:\n")

            for row in rows:
                print(row)

        except Exception as e:

            print("Error describing table:", e)

    # -----------------------------------
    # CLOSE CONNECTION
    # -----------------------------------

    def close_connection(self):

        self.db.close()