import mysql.connector
import config

def get_db_connection():
    return mysql.connector.connect(
        host=config.host, 
        user=config.user,
        password=config.password, 
        database=config.db_name
    )

# Отримання всіх бронювань з деталями (JOIN 3 таблиць)
def get_all_bookings():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT b.booking_id, c.last_name, c.first_name, t.title as tour_title, 
           m.full_name as manager_name, b.booking_date, b.total_price, b.status
    FROM Bookings b
    JOIN Clients c ON b.client_id = c.client_id
    JOIN Tours t ON b.tour_id = t.tour_id
    JOIN Managers m ON b.manager_id = m.manager_id
    ORDER BY b.booking_date DESC
    """
    cursor.execute(query)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Отримання списку клієнтів з їхнім громадянством
def get_all_clients():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT c.*, cn.name as country_name 
    FROM Clients c 
    JOIN Countries cn ON c.citizenship_id = cn.country_id
    """
    cursor.execute(query)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Отримання статистики менеджерів
def get_managers_performance():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT m.full_name, m.position, COUNT(b.booking_id) as total_tours, 
           SUM(b.total_price) as total_sales
    FROM Managers m
    LEFT JOIN Bookings b ON m.manager_id = b.manager_id
    GROUP BY m.manager_id
    """
    cursor.execute(query)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Статистика для головної (як була раніше)
def get_stats():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT COUNT(*) as count FROM Bookings")
    b_count = cursor.fetchone()['count']
    cursor.execute("SELECT SUM(amount) as total FROM Payments")
    rev = cursor.fetchone()['total'] or 0
    cursor.close()
    conn.close()
    return {"bookings": b_count, "revenue": rev}

# Отримання детальної інформації про клієнта
def get_client_by_id(client_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT c.*, cn.name as country_name 
    FROM Clients c 
    JOIN Countries cn ON c.citizenship_id = cn.country_id
    WHERE c.client_id = %s
    """
    cursor.execute(query, (client_id,))
    client = cursor.fetchone()
    cursor.close()
    conn.close()
    return client

# Отримання історії турів конкретного клієнта
def get_client_booking_history(client_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT b.booking_id, t.title as tour_title, b.travel_date, b.total_price, b.status
    FROM Bookings b
    JOIN Tours t ON b.tour_id = t.tour_id
    WHERE b.client_id = %s
    ORDER BY b.travel_date DESC
    """
    cursor.execute(query, (client_id,))
    history = cursor.fetchall()
    cursor.close()
    conn.close()
    return history

def get_all_tours_detailed():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # З’єднуємо 4 таблиці: Тури, Готелі, Країни та Типи турів
    query = """
    SELECT t.tour_id, t.title, h.name AS hotel_name, h.stars, 
           cn.name AS country_name, tt.name AS type_name, 
           t.departure_city, t.duration_nights, t.base_price
    FROM Tours t
    JOIN Hotels h ON t.hotel_id = h.hotel_id
    JOIN Countries cn ON h.country_id = cn.country_id
    JOIN Tour_Types tt ON t.tour_type_id = tt.type_id
    ORDER BY t.base_price ASC
    """
    cursor.execute(query)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Отримання всіх відгуків
def get_all_reviews():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT r.*, c.last_name, c.first_name, t.title as tour_title 
    FROM Reviews r
    JOIN Clients c ON r.client_id = c.client_id
    JOIN Tours t ON r.tour_id = t.tour_id
    ORDER BY r.review_id DESC
    """
    cursor.execute(query)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Отримання всіх платежіль
def get_all_payments():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT p.*, c.last_name, c.first_name, b.total_price
    FROM Payments p
    JOIN Bookings b ON p.booking_id = b.booking_id
    JOIN Clients c ON b.client_id = c.client_id
    ORDER BY p.payment_date DESC
    """
    cursor.execute(query)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Отримання списку готелів
def get_all_hotels():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT h.*, cn.name as country_name 
    FROM Hotels h
    JOIN Countries cn ON h.country_id = cn.country_id
    """
    cursor.execute(query)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Отримання списку транспорту
def get_all_transport():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Transport")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Отримання списку готелів з назвою країни
def get_all_hotels():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT h.*, cn.name as country_name 
    FROM Hotels h
    JOIN Countries cn ON h.country_id = cn.country_id
    ORDER BY h.stars DESC
    """
    cursor.execute(query)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Отримання всього транспорту
def get_all_transport():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Transport")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

def get_extended_stats():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # 1. Кількість бронювань
    cursor.execute("SELECT COUNT(*) as count FROM Bookings")
    bookings_count = cursor.fetchone()['count']

    # 2. Дохід
    cursor.execute("SELECT SUM(amount) as total FROM Payments")
    revenue = cursor.fetchone()['total'] or 0

    # 3. Кількість клієнтів (НОВЕ)
    cursor.execute("SELECT COUNT(*) as count FROM Clients")
    clients_count = cursor.fetchone()['count']

    # 4. Кількість відгуків
    cursor.execute("SELECT COUNT(*) as count FROM Reviews")
    reviews_count = cursor.fetchone()['count']

    # 5. Середня оцінка
    cursor.execute("SELECT AVG(rating) as avg_rating FROM Reviews")
    avg_rating = cursor.fetchone()['avg_rating'] or 0

    # 6. Найкращий менеджер
    query_best_manager = """
        SELECT m.full_name FROM Managers m
        JOIN Bookings b ON m.manager_id = b.manager_id
        GROUP BY m.manager_id ORDER BY SUM(b.total_price) DESC LIMIT 1
    """
    cursor.execute(query_best_manager)
    res_manager = cursor.fetchone()
    best_manager = res_manager['full_name'] if res_manager else "Немає даних"

    cursor.close()
    conn.close()
    
    return {
        "bookings": bookings_count,
        "revenue": revenue,
        "clients": clients_count, # Додано
        "reviews": reviews_count,
        "avg_rating": round(avg_rating, 1),
        "best_manager": best_manager
    }

def get_countries_list():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT country_id, name FROM Countries")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

def generic_add(table, data):
    """Додає запис: data - це словник {стовпець: значення}"""
    conn = get_db_connection()
    cursor = conn.cursor()
    columns = ", ".join(data.keys())
    placeholders = ", ".join(["%s"] * len(data))
    query = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
    cursor.execute(query, list(data.values()))
    conn.commit()
    cursor.close()
    conn.close()

def generic_update(table, id_column, id_value, data):
    """Оновлює запис"""
    conn = get_db_connection()
    cursor = conn.cursor()
    set_clause = ", ".join([f"{key} = %s" for key in data.keys()])
    query = f"UPDATE {table} SET {set_clause} WHERE {id_column} = %s"
    values = list(data.values()) + [id_value]
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()

def generic_delete(table, id_column, id_value):
    """Видаляє запис"""
    conn = get_db_connection()
    cursor = conn.cursor()
    query = f"DELETE FROM {table} WHERE {id_column} = %s"
    cursor.execute(query, (id_value,))
    conn.commit()
    cursor.close()
    conn.close()

# Допоміжна функція для отримання одного запису для форми редагування
def get_record_by_id(table, id_column, id_value):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = f"SELECT * FROM {table} WHERE {id_column} = %s"
    cursor.execute(query, (id_value,))
    res = cursor.fetchone()
    cursor.close()
    conn.close()
    return res

# Отримання спрощених списків для випадаючих меню
def get_clients_list():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT client_id, first_name, last_name FROM Clients")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

def get_tours_list():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT tour_id, title, base_price FROM Tours")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

def get_managers_list():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT manager_id, full_name FROM Managers")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

def get_hotels_list():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT hotel_id, name FROM Hotels")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Для випадаючого списку типів турів
def get_tour_types_list():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT type_id, name FROM Tour_Types")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data
