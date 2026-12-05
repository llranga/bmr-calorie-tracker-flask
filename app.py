from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)
DB_PATH = 'foods.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/foods', methods=['GET'])
def get_foods():
    search_query = request.args.get('q', '').strip().lower()
    conn = get_db_connection()
    if search_query:
        foods = conn.execute(
            'SELECT * FROM foods WHERE LOWER(name) LIKE ? ORDER BY name ASC',
            (f'%{search_query}%',)
        ).fetchall()
    else:
        foods = conn.execute('SELECT * FROM foods ORDER BY name ASC').fetchall()
    conn.close()
    return jsonify([dict(row) for row in foods])

# Optional: Route to add new foods to your database from the UI later
@app.route('/api/foods', methods=['POST'])
def add_food():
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