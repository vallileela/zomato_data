import streamlit as st
import mysql.connector
import pandas as pd

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Zomato Data Insights",
    layout="wide"
)

st.title("🍽️ Zomato Food Delivery Data Insights")

# ---------------------------------------------------
# MYSQL CONNECTION
# ---------------------------------------------------

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="valli@123", 
     database="zomato_db",  
)

cursor = conn.cursor()

# ---------------------------------------------------
# SIDEBAR MENU
# ---------------------------------------------------

menu = st.sidebar.selectbox(
    "Select Menu",
    [
        "Home",
        "Add Customer",
        "View Customers",
        "Update Customer",
        "Delete Customer",
        "Analytics"
    ]
)

# ---------------------------------------------------
# HOME
# ---------------------------------------------------

if menu == "Home":

    st.header("🏠 Home Dashboard")

    # Total Customers
    cursor.execute(
        "SELECT COUNT(*) FROM customers"
    )

    total_customers = cursor.fetchone()[0]

    # Total Orders
    cursor.execute(
        "SELECT COUNT(*) FROM orders_table"
    )

    total_orders = cursor.fetchone()[0]

    # Total Restaurants
    cursor.execute(
        "SELECT COUNT(*) FROM restaurants"
    )

    total_restaurants = cursor.fetchone()[0]

    # Total Revenue
    cursor.execute(
        """
        SELECT SUM(total_amount)
        FROM orders_table
        """
    )

    total_revenue = cursor.fetchone()[0]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Customers",
        total_customers
    )

    col2.metric(
        "Orders",
        total_orders
    )

    col3.metric(
        "Restaurants",
        total_restaurants
    )

    col4.metric(
        "Revenue",
        f"₹ {round(total_revenue,2)}"
    )

# ---------------------------------------------------
# ADD CUSTOMER
# ---------------------------------------------------

elif menu == "Add Customer":

    st.header("➕ Add Customer")

    name = st.text_input("Customer Name")

    email = st.text_input("Email")

    phone = st.text_input("Phone")

    location = st.text_input("Location")

    signup_date = st.date_input("Signup Date")

    is_premium = st.selectbox(
        "Premium User",
        [0, 1]
    )

    preferred_cuisine = st.text_input(
        "Preferred Cuisine"
    )

    total_orders = st.number_input(
        "Total Orders",
        min_value=0
    )

    average_rating = st.number_input(
        "Average Rating",
        min_value=0.0,
        max_value=5.0
    )

    if st.button("Add Customer"):

        query = """
        INSERT INTO customers(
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

        cursor.execute(query, values)

        conn.commit()

        st.success("Customer Added Successfully!")

# ---------------------------------------------------
# VIEW CUSTOMERS
# ---------------------------------------------------

elif menu == "View Customers":

    st.header("📋 Customer Details")

    query = """
    SELECT * FROM customers
    """

    df = pd.read_sql(query, conn)

    st.dataframe(df)

# ---------------------------------------------------
# UPDATE CUSTOMER
# ---------------------------------------------------

elif menu == "Update Customer":

    st.header("✏️ Update Customer Location")

    customer_id = st.number_input(
        "Customer ID",
        min_value=1
    )

    new_location = st.text_input(
        "New Location"
    )

    if st.button("Update"):

        query = """
        UPDATE customers
        SET location = %s
        WHERE customer_id = %s
        """

        values = (
            new_location,
            customer_id
        )

        cursor.execute(query, values)

        conn.commit()

        st.success("Customer Updated!")

# ---------------------------------------------------
# DELETE CUSTOMER
# ---------------------------------------------------

elif menu == "Delete Customer":

    st.header("🗑️ Delete Customer")

    customer_id = st.number_input(
        "Enter Customer ID",
        min_value=1
    )

    if st.button("Delete Customer"):

        try:

            # ---------------------------------
            # DELETE DELIVERIES
            # ---------------------------------

            delete_deliveries = """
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

            cursor.execute(
                delete_deliveries,
                (customer_id,)
            )

            # ---------------------------------
            # DELETE ORDERS
            # ---------------------------------

            delete_orders = """
            DELETE FROM orders_table
            WHERE customer_id = %s
            """

            cursor.execute(
                delete_orders,
                (customer_id,)
            )

            # ---------------------------------
            # DELETE CUSTOMER
            # ---------------------------------

            delete_customer = """
            DELETE FROM customers
            WHERE customer_id = %s
            """

            cursor.execute(
                delete_customer,
                (customer_id,)
            )

            conn.commit()

            st.success(
                "Customer Deleted Successfully!"
            )

        except Exception as e:

            st.error(e)

# ---------------------------------------------------
# ANALYTICS
# ---------------------------------------------------

elif menu == "Analytics":

    st.header("📊 Analytics Dashboard")

    # -----------------------------------------
    # TOP CUSTOMERS
    # -----------------------------------------

    st.subheader("🏆 Top 10 Customers")

    query = """
    SELECT
        name,
        total_orders,
        average_rating
    FROM customers
    ORDER BY total_orders DESC
    LIMIT 10
    """

    df = pd.read_sql(query, conn)

    st.dataframe(df)

    # -----------------------------------------
    # POPULAR CUISINES
    # -----------------------------------------

    st.subheader("🍜 Popular Cuisines")

    cuisine_query = """
    SELECT
        preferred_cuisine,
        COUNT(*) AS total_customers
    FROM customers
    GROUP BY preferred_cuisine
    ORDER BY total_customers DESC
    """

    cuisine_df = pd.read_sql(
        cuisine_query,
        conn
    )

    st.bar_chart(
        cuisine_df.set_index(
            "preferred_cuisine"
        )
    )

    # -----------------------------------------
    # PREMIUM VS NON PREMIUM
    # -----------------------------------------

    st.subheader("👑 Premium vs Non-Premium Users")

    premium_query = """
    SELECT
        is_premium,
        COUNT(*) AS total_users
    FROM customers
    GROUP BY is_premium
    """

    premium_df = pd.read_sql(
        premium_query,
        conn
    )

    st.dataframe(premium_df)

    st.bar_chart(
        premium_df.set_index(
            "is_premium"
        )
    )
    
    # -----------------------------------------
    # TOP RESTAURANTS
    # -----------------------------------------

    st.subheader("🍽️ Top Restaurants by Revenue")

    restaurant_query = """
    SELECT
        r.name AS restaurant_name,
        SUM(o.total_amount) AS revenue
    FROM orders_table o
    JOIN restaurants r
    ON o.restaurant_id = r.restaurant_id
    GROUP BY r.name
    ORDER BY revenue DESC
    LIMIT 10
    """

    restaurant_df = pd.read_sql(
        restaurant_query,
        conn
    )

    st.dataframe(restaurant_df)

    st.bar_chart(
        restaurant_df.set_index(
            "restaurant_name"
        )
    )

# ---------------------------------------------------
# CLOSE CONNECTION
# ---------------------------------------------------

cursor.close()

conn.close()