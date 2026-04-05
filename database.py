import sqlite3
# 1. Bazaya qoşuluruq
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# 2. Cədvəli yaradırıq (əgər yoxdursa)
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
)
''')

# 3. Girişinə icazə verdiyimiz 6 nəfərlik siyahı
icazeli_shexsler = [
    ('admin', 'secure123'),
    ('aydan', '2007'),
    ('fatime', '2006'),
    ('zulaye', '2007'),
    ('sevinc', '2007'),
    ('xatire', '2026')
]

# 4. Siyahıdakı hər kəsi tək-tək bazaya yazırıq
for ad, sifre in icazeli_shexsler:
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (ad, sifre))
        print(f"UĞUR: {ad} bazaya əlavə edildi.")
    except sqlite3.IntegrityError:
        print(f"MƏLUMAT: {ad} artıq bazada mövcuddur.")

# 5. Dəyişiklikləri yadda saxla və bağla
conn.commit()
conn.close()
print("\nBaza uğurla yeniləndi!")