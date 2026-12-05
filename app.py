import os
import sqlite3
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'foods.db')

SAMPLE_FOODS = [
    ("White Rice (Steamed)", "Sri Lankan / Asian", "cup", 205),
    ("Red Rice (Kekulu)", "Sri Lankan", "cup", 215),
    ("Samba Rice (Steamed)", "Sri Lankan", "cup", 200),
    ("Yellow Rice / Ghee Rice", "Sri Lankan", "cup", 290),
    ("Vegetable Fried Rice", "Asian", "portion", 420),
    ("Chicken Fried Rice", "Asian", "portion", 520),
    ("Egg Fried Rice", "Asian", "portion", 460),
    ("Chicken Kottu", "Sri Lankan", "portion", 650),
    ("Cheese Kottu", "Sri Lankan", "portion", 780),
    ("Vegetable Kottu", "Sri Lankan", "portion", 510),
    ("String Hoppers (5 pcs = Medium)", "Sri Lankan", "portion", 175),
    ("Hoppers (Plain, 2 pcs = Medium)", "Sri Lankan", "portion", 180),
    ("Egg Hopper (1 pc)", "Sri Lankan", "portion", 160),
    ("Pol Roti (1 medium)", "Sri Lankan", "portion", 210),
    ("Godamba Roti (1 medium)", "Sri Lankan", "portion", 240),
    ("Pittu (1 medium cylinder)", "Sri Lankan", "portion", 220),
    ("Dhal Curry (Parippu)", "Sri Lankan", "cup", 180),
    ("Chicken Curry (Sri Lankan)", "Sri Lankan", "cup", 280),
    ("Fish Ambul Thiyal", "Sri Lankan", "portion", 190),
    ("Jackfruit Curry (Polos)", "Sri Lankan", "cup", 210),
    ("Brinjal Moju", "Sri Lankan", "portion", 165),
    ("Beetroot Curry", "Sri Lankan", "cup", 140),
    ("Pol Sambol", "Sri Lankan", "portion", 120),
    ("Gotukola Sambol", "Sri Lankan", "portion", 65),
    ("Mukunuwenna Mallum", "Sri Lankan", "portion", 95),
    ("Ramen / Noodle Soup", "Asian", "cup", 380),
    ("Stir-Fried Noodles", "Asian", "portion", 450),
    ("Steamed Momos / Dumplings (4 pcs)", "Asian", "portion", 220),
    ("Chicken Biryani", "Asian", "portion", 620),
    ("Banana (Ambul / Sour)", "Fruits", "portion", 90),
    ("Banana (Kolikuttu)", "Fruits", "portion", 105),
    ("Papaya (Pawpaw)", "Fruits", "portion", 60),
    ("Pineapple", "Fruits", "portion", 82),
    ("Mango (Ripe)", "Fruits", "portion", 100),
    ("Watermelon", "Fruits", "portion", 46),
    ("Guava", "Fruits", "portion", 68),
    ("Wood Apple", "Fruits", "portion", 140),
    ("Avocado", "Fruits", "portion", 240),
    ("Apple", "Fruits", "portion", 95),
    ("Orange", "Fruits", "portion", 62),
    ("Dates", "Fruits", "portion", 80),
    ("Watalappan (1 slice)", "Desserts", "portion", 260),
    ("Kiribath (Milk Rice, 2 pieces)", "Desserts", "portion", 320),
    ("Kavum / Kevum (1 pc)", "Desserts", "portion", 190),
    ("Kokis (2 pcs)", "Desserts", "portion", 140),
    ("Curd with Treacle (Kithul)", "Desserts", "cup", 220),
    ("Falooda (Glass)", "Desserts", "cup", 340),
    ("Mango Sticky Rice", "Desserts", "portion", 360),
    ("Gulab Jamun (2 pcs)", "Desserts", "portion", 280),
    ("Ice Cream (Vanilla / Chocolate)", "Desserts", "cup", 270),
    ("Cola / Carbonated Soda (Regular)", "Soft Drinks", "cup", 140),
    ("Diet / Zero-Sugar Soda", "Soft Drinks", "cup", 0),
    ("Lemon-Lime Soda (Regular)", "Soft Drinks", "cup", 145),
    ("Ginger Beer (Sweetened)", "Soft Drinks", "cup", 130),
    ("Fruit Nectar / Sweetened Juice", "Soft Drinks", "cup", 135),
    ("Milk Tea (Ceylon with Sugar)", "Drinks", "cup", 95),
    ("Milk Tea (No Sugar)", "Drinks", "cup", 55),
    ("Plain Tea (No Sugar)", "Drinks", "cup", 5),
    ("Plain Tea (With Sugar)", "Drinks", "cup", 45),
    ("Black Coffee (No Sugar)", "Drinks", "cup", 5),
    ("Coffee with Milk & Sugar", "Drinks", "cup", 110),
    ("King Coconut (Thambili)", "Drinks", "cup", 60),
    ("Fresh Lime Juice (With Sugar)", "Drinks", "cup", 85),
    ("Fresh Lime Juice (No Sugar)", "Drinks", "cup", 20),
    ("Iced Milo / Chocolate Malt Drink", "Drinks", "cup", 190),
]


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def ensure_db_initialized():
    os.makedirs(BASE_DIR, exist_ok=True)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS foods (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            unit_type TEXT NOT NULL,
            base_calories INTEGER NOT NULL
        )
    ''')
    cursor.execute('SELECT COUNT(*) FROM foods')
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            'INSERT INTO foods (name, category, unit_type, base_calories) VALUES (?, ?, ?, ?)',
            SAMPLE_FOODS
        )
    conn.commit()
    conn.close()


ensure_db_initialized()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/foods', methods=['GET'])
def get_foods():
    ensure_db_initialized()
    search_query = request.args.get('q', '').strip().lower()
    conn = get_db_connection()
    if search_query:
        foods = conn.execute(
            'SELECT * FROM foods WHERE LOWER(name) LIKE ? OR LOWER(category) LIKE ? ORDER BY name ASC',
            (f'%{search_query}%', f'%{search_query}%')
        ).fetchall()
    else:
        foods = conn.execute('SELECT * FROM foods ORDER BY name ASC').fetchall()
    conn.close()
    return jsonify([dict(row) for row in foods])


@app.route('/api/foods', methods=['POST'])
def add_food():
    ensure_db_initialized()
    data = request.get_json(silent=True) or {}
    name = (data.get('name') or '').strip()
    category = (data.get('category') or 'Sri Lankan').strip()
    unit_type = data.get('unit_type')
    base_calories = data.get('base_calories')

    if not name or unit_type not in ('portion', 'cup') or base_calories is None:
        return jsonify({"error": "Name, valid unit_type ('portion' or 'cup'), and base_calories are required."}), 400

    try:
        calories_int = int(round(float(base_calories)))
        if calories_int < 0:
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"error": "base_calories must be a non-negative number."}), 400

    conn = get_db_connection()
    cursor = conn.execute(
        'INSERT INTO foods (name, category, unit_type, base_calories) VALUES (?, ?, ?, ?)',
        (name, category, unit_type, calories_int)
    )
    new_id = cursor.lastrowid
    conn.commit()
    created = conn.execute('SELECT * FROM foods WHERE id = ?', (new_id,)).fetchone()
    conn.close()

    return jsonify(dict(created)), 201


@app.route('/api/foods/<int:food_id>', methods=['PUT'])
def update_food(food_id):
    ensure_db_initialized()
    data = request.get_json(silent=True) or {}
    name = (data.get('name') or '').strip()
    category = (data.get('category') or 'Sri Lankan').strip()
    unit_type = data.get('unit_type')
    base_calories = data.get('base_calories')

    if not name or unit_type not in ('portion', 'cup') or base_calories is None:
        return jsonify({"error": "Name, valid unit_type ('portion' or 'cup'), and base_calories are required."}), 400

    try:
        calories_int = int(round(float(base_calories)))
        if calories_int < 0:
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"error": "base_calories must be a non-negative number."}), 400

    conn = get_db_connection()
    existing = conn.execute('SELECT id FROM foods WHERE id = ?', (food_id,)).fetchone()
    if not existing:
        conn.close()
        return jsonify({"error": "Food item not found."}), 404

    conn.execute(
        '''
        UPDATE foods
        SET name = ?, category = ?, unit_type = ?, base_calories = ?
        WHERE id = ?
        ''',
        (name, category, unit_type, calories_int, food_id)
    )
    conn.commit()
    updated = conn.execute('SELECT * FROM foods WHERE id = ?', (food_id,)).fetchone()
    conn.close()

    return jsonify(dict(updated)), 200


@app.route('/api/foods/<int:food_id>', methods=['DELETE'])
def delete_food(food_id):
    ensure_db_initialized()
    conn = get_db_connection()
    cursor = conn.execute('DELETE FROM foods WHERE id = ?', (food_id,))
    conn.commit()
    deleted_count = cursor.rowcount
    conn.close()

    if deleted_count == 0:
        return jsonify({"error": "Food item not found."}), 404

    return jsonify({"status": "deleted", "id": food_id}), 200


if __name__ == '__main__':
    app.run(debug=True)