import sqlite3

def init_db():
    conn = sqlite3.connect('foods.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS foods (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            unit_type TEXT NOT NULL, -- 'portion' or 'cup'
            base_calories INTEGER NOT NULL -- Calories for Medium size
        )
    ''')

    # Seed common Sri Lankan & Asian foods (Medium portion/cup baseline)
    sample_foods = [
        # --- SRI LANKAN & ASIAN MAIN DISHES & SIDES ---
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

        # --- FRUITS ---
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

        # --- DESSERTS & SWEETS ---
        ("Watalappan (1 slice)", "Desserts", "portion", 260),
        ("Kiribath (Milk Rice, 2 pieces)", "Desserts", "portion", 320),
        ("Kavum / Kevum (1 pc)", "Desserts", "portion", 190),
        ("Kokis (2 pcs)", "Desserts", "portion", 140),
        ("Curd with Treacle (Kithul)", "Desserts", "cup", 220),
        ("Falooda (Glass)", "Desserts", "cup", 340),
        ("Mango Sticky Rice", "Desserts", "portion", 360),
        ("Gulab Jamun (2 pcs)", "Desserts", "portion", 280),
        ("Ice Cream (Vanilla / Chocolate)", "Desserts", "cup", 270),

        # --- SOFT DRINKS ---
        ("Cola / Carbonated Soda (Regular)", "Soft Drinks", "cup", 140),
        ("Diet / Zero-Sugar Soda", "Soft Drinks", "cup", 0),
        ("Lemon-Lime Soda (Regular)", "Soft Drinks", "cup", 145),
        ("Ginger Beer (Sweetened)", "Soft Drinks", "cup", 130),
        ("Fruit Nectar / Sweetened Juice", "Soft Drinks", "cup", 135),

        # --- HOT & COLD DRINKS ---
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

    cursor.execute('SELECT COUNT(*) FROM foods')
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            'INSERT INTO foods (name, category, unit_type, base_calories) VALUES (?, ?, ?, ?)',
            sample_foods
        )

    conn.commit()
    conn.close()
    print("Database initialized successfully.")

if __name__ == '__main__':
    init_db()