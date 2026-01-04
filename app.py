from flask import Flask, render_template, request, redirect, url_for
import database

app = Flask(__name__)

# --- ГОЛОВНА ТА СТАТИСТИКА ---
@app.route('/')
def index():
    # Використовуємо оновлену функцію статистики
    stats_data = database.get_extended_stats()
    return render_template('index.html', stats=stats_data)

# --- ТУРИ ---
@app.route('/tours')
def tours_catalog_page():
    return render_template('tours.html', 
                           tours=database.get_all_tours_detailed(),
                           hotels=database.get_hotels_list(),
                           types=database.get_tour_types_list())

@app.route('/tours/add', methods=['POST'])
def add_tour():
    data = {
        'title': request.form['title'],
        'hotel_id': request.form['hotel_id'],
        'tour_type_id': request.form['tour_type_id'],
        'departure_city': request.form['departure_city'],
        'duration_nights': request.form['duration_nights'],
        'base_price': request.form['base_price']
    }
    database.generic_add('Tours', data)
    return redirect(url_for('tours_catalog_page'))

@app.route('/tours/delete/<int:id>')
def delete_tour(id):
    database.generic_delete('Tours', 'tour_id', id)
    return redirect(url_for('tours_catalog_page'))

@app.route('/tours/edit/<int:id>', methods=['GET', 'POST'])
def edit_tour(id):
    if request.method == 'POST':
        data = {
            'title': request.form['title'],
            'base_price': request.form['base_price'],
            'duration_nights': request.form['duration_nights']
        }
        database.generic_update('Tours', 'tour_id', id, data)
        return redirect(url_for('tours_catalog_page'))
    
    tour = database.get_record_by_id('Tours', 'tour_id', id)
    return render_template('edit_tour.html', tour=tour)

# --- КЛІЄНТИ ---
@app.route('/clients')
def clients_page():
    return render_template('clients.html', clients=database.get_all_clients())

@app.route('/client/<int:client_id>')
def client_card(client_id):
    client = database.get_client_by_id(client_id)
    if not client:
        return "Клієнта не знайдено", 404
    history = database.get_client_booking_history(client_id)
    return render_template('client_card.html', client=client, history=history)

# --- МЕНЕДЖЕРИ ---
@app.route('/managers')
def managers_page():
    return render_template('managers.html', managers=database.get_managers_performance())

# --- ПЛАТЕЖІ ---
@app.route('/payments')
def payments_page():
    return render_template('payments.html', payments=database.get_all_payments())

# --- ГУТЕЛІ ---
@app.route('/hotels')
def hotels_main_page():
    return render_template('hotels.html', 
                           hotels=database.get_all_hotels(),
                           countries=database.get_countries_list())

# --- ВІДГУКИ ---
@app.route('/reviews')
def reviews_page():
    return render_template('reviews.html', reviews=database.get_all_reviews())

@app.route('/clients/add', methods=['POST'])
def add_client():
    # Отримуємо дані з форми
    data = {
        'first_name': request.form['first_name'],
        'last_name': request.form['last_name'],
        'phone': request.form['phone'],
        'email': request.form['email'],
        'passport_number': request.form['passport_number'],
        'citizenship_id': request.form['citizenship_id']
    }
    database.generic_add('Clients', data)
    return redirect(url_for('clients_page'))

@app.route('/clients/delete/<int:id>')
def delete_client(id):
    database.generic_delete('Clients', 'client_id', id)
    return redirect(url_for('clients_page'))

@app.route('/clients/edit/<int:id>', methods=['GET', 'POST'])
def edit_client(id):
    if request.method == 'POST':
        data = {
            'first_name': request.form['first_name'],
            'last_name': request.form['last_name'],
            'phone': request.form['phone'],
            'email': request.form['email']
        }
        database.generic_update('Clients', 'client_id', id, data)
        return redirect(url_for('clients_page'))
    
    # Якщо GET - показуємо форму з існуючими даними
    client = database.get_record_by_id('Clients', 'client_id', id)
    countries = database.get_db_connection() # (Потрібен список країн для селекту)
    return render_template('edit_client.html', client=client)

@app.route('/bookings')
def bookings_page():
    return render_template('bookings.html', 
                           bookings=database.get_all_bookings(),
                           clients=database.get_clients_list(),
                           tours=database.get_tours_list(),
                           managers=database.get_managers_list())

# ДОДАВАННЯ
@app.route('/bookings/add', methods=['POST'])
def add_booking():
    data = {
        'client_id': request.form['client_id'],
        'tour_id': request.form['tour_id'],
        'manager_id': request.form['manager_id'],
        'travel_date': request.form['travel_date'],
        'total_price': request.form['total_price'],
        'status': request.form['status']
    }
    database.generic_add('Bookings', data)
    return redirect(url_for('bookings_page'))

# ВИДАЛЕННЯ
@app.route('/bookings/delete/<int:id>')
def delete_booking(id):
    database.generic_delete('Bookings', 'booking_id', id)
    return redirect(url_for('bookings_page'))

# РЕДАГУВАННЯ (окрема сторінка для зручності)
@app.route('/bookings/edit/<int:id>', methods=['GET', 'POST'])
def edit_booking(id):
    if request.method == 'POST':
        data = {
            'status': request.form['status'],
            'total_price': request.form['total_price'],
            'travel_date': request.form['travel_date']
        }
        database.generic_update('Bookings', 'booking_id', id, data)
        return redirect(url_for('bookings_page'))
    
    booking = database.get_record_by_id('Bookings', 'booking_id', id)
    return render_template('edit_booking.html', booking=booking)

@app.route('/hotels/add', methods=['POST'])
def add_hotel_action():
    data = {
        'name': request.form['name'],
        'country_id': request.form['country_id'],
        'stars': request.form['stars'],
        'address': request.form['address']
    }
    database.generic_add('Hotels', data)
    return redirect(url_for('hotels_main_page'))

@app.route('/hotels/delete/<int:id>')
def delete_hotel(id):
    database.generic_delete('Hotels', 'hotel_id', id)
    return redirect(url_for('hotels_main_page'))


# --- УПРАВЛІННЯ ТРАНСПОРТОМ ---
@app.route('/transport')
def transport_main_page():
    return render_template('transport.html', transport=database.get_all_transport())

@app.route('/transport/add', methods=['POST'])
def add_transport_action():
    data = {
        'type': request.form['type'],
        'company_name': request.form['company_name'],
        'identifier': request.form['identifier']
    }
    database.generic_add('Transport', data)
    return redirect(url_for('transport_main_page'))

@app.route('/transport/delete/<int:id>')
def delete_transport(id):
    database.generic_delete('Transport', 'transport_id', id)
    return redirect(url_for('transport_main_page'))

if __name__ == '__main__':
    app.run(debug=True)