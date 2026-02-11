import snowflake.connector

#Configure the connections
conn = snowflake.connector.connect(
    user = "Sabin",
    password = "Letmelearn123$",
    account = "zb93741.ap-southeast-2",
    warehouse = "COMPUTE_WH",
    database = "HOTEL_DB",
    schema = "PUBLIC"
)

cursor = conn.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXIST order_test(
    order_id interger,
    amount interger,
    country string
    )
    """
)
cursor.close()
conn.close()
