import mysql.connector


class DatabaseConnection:

    def __init__(self):

        try:

            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="valli@123",   
                database="zomato_db"
            )

            self.cursor = self.conn.cursor()

            print("MySQL Database Connected Successfully!")

        except mysql.connector.Error as e:

            print("Error while connecting to MySQL:", e)

    # -----------------------------------
    # GET CURSOR
    # -----------------------------------

    def get_cursor(self):
        return self.cursor

    # -----------------------------------
    # GET CONNECTION
    # -----------------------------------

    def get_connection(self):
        return self.conn

    # -----------------------------------
    # COMMIT CHANGES
    # -----------------------------------

    def commit(self):
        self.conn.commit()

    # -----------------------------------
    # CLOSE CONNECTION
    # -----------------------------------

    def close(self):

        if self.cursor:
            self.cursor.close()

        if self.conn:
            self.conn.close()

        print("MySQL Connection Closed")