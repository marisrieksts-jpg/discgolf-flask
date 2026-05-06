import sqlite3
from pathlib import Path


db_path = Path(__file__).parent / "discgolf.db"
conn = sqlite3.connect(db_path)
c = conn.cursor()


c.execute("DROP TABLE IF EXISTS products")
c.execute("DROP TABLE IF EXISTS manufacturers")
c.execute("DROP TABLE IF EXISTS course_holes")

c.execute("""
    CREATE TABLE manufacturers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        country TEXT
    )
""")

c.execute("""
    CREATE TABLE products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        type TEXT NOT NULL,
        speed INTEGER,
        glide INTEGER,
        turn INTEGER,
        fade INTEGER,
        price REAL NOT NULL,
        description TEXT,
        manufacturer_id INTEGER,
        FOREIGN KEY (manufacturer_id) REFERENCES manufacturers(id) ON DELETE SET NULL
    )
""")

c.execute("""
    CREATE TABLE course_holes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        hole_number INTEGER NOT NULL,
        par INTEGER NOT NULL,
        distance INTEGER NOT NULL,
        description TEXT,
        recommended_type TEXT,
        recommended_disc TEXT
    )
""")


manufacturers = [
    ("Innova", "ASV"),
    ("Discraft", "ASV"),
    ("Latitude 64", "Zviedrija"),
    ("Dynamic Discs", "ASV"),
    ("MVP", "ASV"),
    ("Gateway", "ASV"),
    ("Prodigy", "ASV"),
    ("Kastaplast", "Zviedrija"),
    ("Discmania", "Somija"),
    ("Westside", "Somija"),
]
c.executemany("INSERT INTO manufacturers (name, country) VALUES (?, ?)", manufacturers)


products = [
    # --- Tāluma Drivers ---
    # Innova
    ("Destroyer", "Distance Driver", 12, 5, -1, 3, 18.99, "Ātrs, stabils tāluma drivers ar uzticamu beigu loku.", 1),
    ("Wraith", "Distance Driver", 11, 5, -1, 3, 17.99, "Tāls un ātrs drivers, stabils bet ne pārāk stabils.", 1),
    ("Boss", "Distance Driver", 13, 5, -1, 3, 19.99, "Ļoti-ātrs tāluma disks maksimālam attālumam.", 1),
    ("Shryke", "Distance Driver", 13, 6, -2, 2, 19.99, "Ļoti ātrs, nestabils drivers ar lielisku planēšanu.", 1),
    ("Tern", "Distance Driver", 12, 6, -3, 2, 18.99, "Nestabils tāluma disks vieglam attālumam.", 1),

    # Discraft
    ("Zeus", "Distance Driver", 12, 5, -1, 3, 18.99, "Pārāk stabils tāluma disks stiprai rokai un vējainiem apstākļiem.", 2),
    ("Force", "Distance Driver", 12, 5, 0, 3, 17.99, "Maksimāla attāluma disks ar pārāk stabillu lidojumu.", 2),
    ("Pulse", "Distance Driver", 11, 5, -1, 2, 16.99, "Viegli nestabils tāluma disks gariem turnover metieniem.", 2),
    ("Crank", "Distance Driver", 13, 5, -2, 2, 17.99, "Ļoti-ātrs disks ar lielu attāluma potenciālu.", 2),
    ("Thrasher", "Distance Driver", 12, 5, -3, 2, 17.99, "Nestabils drivers vieglam tālumam.", 2),

    # Latitude 64
    ("Ballista", "Distance Driver", 12, 5, -1, 3, 19.99, "Pārāk stabils tāluma disks ar uzticamu lidojumu.", 3),
    ("Ballista Pro", "Distance Driver", 14, 5, 0, 3, 20.99, "Ļoti-ātrs disks maksimālam tālumam.", 3),
    ("Havoc", "Distance Driver", 12, 5, -2, 2, 18.99, "Nestabils tāluma disks ar lielisku planēšanu.", 3),
    ("Cannon", "Distance Driver", 14, 5, -1, 3, 19.99, "Viens no ātrākajiem diskiem pasaulē.", 3),

    # Dynamic Discs
    ("Renegade", "Distance Driver", 11, 5, -2, 3, 17.99, "Nestabils tāluma disks vieglam attālumam.", 4),
    ("Trespass", "Distance Driver", 12, 5, -1, 3, 18.99, "Stabils tāluma disks ar uzticamu beigu loku.", 4),
    ("Escape", "Distance Driver", 9, 5, -1, 2, 16.99, "Taisns tāluma disks ar labu kontroli.", 4),
    ("Defender", "Distance Driver", 12, 5, 0, 3, 18.99, "Pārāk stabils tāluma disks vējainiem apstākļiem.", 4),

    # MVP
    ("Photon", "Distance Driver", 11, 5, -1, 3, 19.99, "Pārāk stabils tāluma disks ar gyro tehnoloģiju.", 5),
    ("Nitro", "Distance Driver", 12, 5, -1, 3, 19.99, "Maksimāla tāluma pārāk stabils drivers.", 5),
    ("Octane", "Distance Driver", 13, 5, -1, 2, 19.99, "Ātrs, nestabils drivers ar gyro tehnoloģiju.", 5),
    ("Wave", "Distance Driver", 11, 6, -2, 2, 19.99, "Nestabils drivers ar lielisku planēšanu.", 5),

    # Kastaplast
    ("Grym", "Distance Driver", 13, 5, -1, 3, 20.99, "Ātrs, pārāk stabils drivers stiprai rokai.", 8),
    ("Rask", "Distance Driver", 14, 4, 0, 4, 20.99, "Ļoti-ātrs, pārāk stabils tāluma disks.", 8),

    # Discmania
    ("DD3", "Distance Driver", 12, 5, -1, 3, 19.99, "Stabils tāluma disks ar uzticamu beigu loku.", 9),
    ("DD1", "Distance Driver", 12, 5, -2, 2, 19.99, "Viegli nestabils tāluma drivers.", 9),
    ("Enigma", "Distance Driver", 12, 5, -1, 2, 19.99, "Ātrs tāluma disks ar lielisku planēšanu.", 9),

    # Westside
    ("Sword", "Distance Driver", 12, 5, -1, 3, 18.99, "Stabils tāluma disks ar labu kontroli.", 10),

    # --- Fairway Drivers ---
    ("Leopard3", "Fairway Driver", 7, 5, -2, 1, 15.99, "Taisns fairway drivers ar lielisku planēšanu. Perfekts iesācējiem.", 1),
    ("TeeBird3", "Fairway Driver", 8, 4, 0, 2, 15.99, "Stabils fairway drivers ar paredzamu lidojumu.", 1),
    ("Eagle", "Fairway Driver", 7, 4, -1, 2, 14.99, "Daudzpusīgs fairway drivers precīziem metieniem.", 1),
    ("Sidewinder", "Fairway Driver", 9, 5, -3, 1, 15.99, "Nestabils fairway drivers ar vieglu lidojumu.", 1),

    ("Stalker", "Fairway Driver", 7, 5, -1, 1, 14.99, "Taisns līdz viegli nestabils fairway drivers.", 2),
    ("Undertaker", "Fairway Driver", 9, 4, -1, 2, 15.99, "Stabils fairway drivers ar uzticamu beigu loku.", 2),
    ("Vulture", "Fairway Driver", 8, 4, -1, 2, 15.99, "Pārāk stabils fairway drivers precīziem metieniem.", 2),

    ("River", "Fairway Driver", 7, 7, -1, 1, 16.99, "Neticama planēšana gariem, taisniem fairway metieniem.", 3),
    ("Fury", "Fairway Driver", 8, 5, -2, 1, 16.99, "Nestabils fairway drivers ar lielu tāluma potenciālu.", 3),
    ("Saint", "Fairway Driver", 9, 7, -1, 2, 16.99, "Stabils fairway drivers ar izcilu planēšanu.", 3),

    ("Stag", "Fairway Driver", 8, 5, -1, 2, 17.99, "Stabils fairway drivers kontrolētiem metieniem.", 8),
    ("Falk", "Fairway Driver", 9, 6, -2, 1, 17.99, "Nestabils fairway drivers bez piepūles tālumam.", 8),

    ("FD", "Fairway Driver", 7, 6, -1, 1, 16.99, "Taisns fairway drivers ar lielisku planēšanu.", 9),
    ("FD2", "Fairway Driver", 7, 4, 0, 2, 16.99, "Pārāk stabils fairway drivers paredzamiem metieniem.", 9),

    ("Convict", "Fairway Driver", 9, 4, -1, 3, 16.99, "Pārāk stabils fairway drivers stipriem metieniem.", 4),

    # --- Midrange ---
    ("Roc3", "Midrange", 5, 4, 0, 3, 14.99, "Visu uzticamākais midrange disks", 1),
    ("Mako3", "Midrange", 5, 4, 0, 0, 14.99, "Taisns midrange disks bez beigu loka.", 1),
    ("Rhyno", "Midrange", 2, 1, 0, 3, 13.99, "Pārāk stabils pieejas disks ar uzticamu beigu loku.", 1),
    ("Gator", "Midrange", 5, 2, 0, 4, 14.99, "Pārāk stabils midrange vējainiem apstākļiem.", 1),
    ("Panther", "Midrange", 5, 4, -2, 1, 14.99, "Nestabils midrange taisniem metieniem ar līkumu.", 1),

    ("Buzzz", "Midrange", 5, 4, -1, 1, 14.99, "Populārākais midrange disks pasaulē. Taisns un uzticams.", 2),
    ("Wasp", "Midrange", 5, 3, 0, 2, 14.99, "Pārāk stabils midrange vējainām dienām un hyzer līnijām.", 2),
    ("Comet", "Midrange", 4, 5, -2, 1, 14.99, "Nestabils midrange, kas iemāca pareizo tehniku.", 2),
    ("Buzzz OS", "Midrange", 5, 3, 0, 3, 14.99, "Pārāk stabila Buzzz versija ar vairāk beigu loka.", 2),

    ("Truth", "Midrange", 5, 5, -1, 1, 15.99, "Taisns midrange disks, kas lido tieši tur, kur met.", 4),
    ("Emac Truth", "Midrange", 5, 4, 0, 2, 15.99, "Pārāk stabila Truth versija ar vairāk beigu loka.", 4),
    ("Evidence", "Midrange", 5, 5, -2, 0, 15.99, "Nestabils midrange ar taisnu lidojumu.", 4),

    ("Hex", "Midrange", 5, 5, -1, 1, 16.99, "Taisns-līdz-stabils midrange ar gyro riņķa tehnoloģiju.", 5),
    ("Deflector", "Midrange", 5, 4, 0, 4, 16.99, "Pārāk stabils midrange pieejas metieniem.", 5),
    ("Reactor", "Midrange", 5, 4, -1, 2, 16.99, "Stabils midrange ar gyro tehnoloģiju.", 5),

    ("Svea", "Midrange", 5, 6, -2, 0, 16.99, "Nestabils midrange ar neticamu planēšanu.", 3),
    ("Fuse", "Midrange", 5, 6, -1, 0, 16.99, "Taisns midrange ar lielisku planēšanu un kontroli.", 3),

    ("Kaxe", "Midrange", 5, 4, 0, 3, 17.99, "pārāk stabils midrange ar uzticamu beigu loku.", 8),

    ("MD", "Midrange", 5, 5, -1, 1, 16.99, "Taisns midrange, disks ar minimālu beigu loku.", 9),
    ("MD3", "Midrange", 5, 4, 0, 2, 16.99, "Stabils midrange ar uzticamu beigu loku.", 9),
    ("MD4", "Midrange", 5, 4, 0, 3, 16.99, "Pārāk stabils midrange paredzamiem metieniem.", 9),

    # --- Putteri ---
    ("Aviar", "Putter", 2, 3, 0, 1, 12.99, "Populārākais putters disk golfā. Klasisks un uzticams.", 1),
    ("DX Aviar", "Putter", 2, 3, -1, 1, 9.99, "Ieejas līmeņa Aviar putters par labu cenu.", 1),
    ("Nova", "Putter", 2, 3, 0, 0, 14.99, "Taisns putters bez beigu loka.", 1),

    ("Challenger", "Putter", 2, 3, -1, 2, 12.99, "Stabils putters ar dziļu malu pašpārliecībai.", 2),
    ("Magnet", "Putter", 2, 3, -1, 1, 12.99, "Pateicīgs putters ar labu saķeri ar grozu.", 2),

    ("Wizard", "Putter", 2, 3, 0, 2, 13.99, "Stabils putters, ko mīl profesionāļi un amatieri.", 6),
    ("Warlock", "Putter", 2, 3, 0, 1, 13.99, "Taisns putters ar labu sajūtu rokā.", 6),

    ("Judge", "Putter", 2, 4, -1, 1, 13.99, "Taisns putters ar izcilu planēšanu.", 4),

    ("Ion", "Putter", 3, 3, 0, 2, 15.99, "Stabils putters ar gyro tehnoloģiju.", 5),

    ("Reko", "Putter", 3, 3, 0, 1, 15.99, "Taisns putters ar uzticamu beigu loku.", 8),

    ("Pure", "Putter", 3, 3, -1, 1, 14.99, "Ērts putters ar taisnu lidojuma trajektoriju.", 3),

    ("P2", "Putter", 2, 3, 0, 2, 15.99, "Stabils putters.", 9),
]
c.executemany("""
    INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
""", products)


grozi = [
        (1,3,92,"šaurs metiens, kur vienā pusē ir mando otrā mežs.","Vulture","Fairway Driver"),
        (2,4,144,"Līkums pa kreisi, vajag ļoti lielu precizitāti.","Fairway Driver","TeeBird3"),
        (3,3,86,"nedaudz griežas pa labi, nepieciešana precizitāte","Fairway Driver","River"),
        (4,3,90,"dubult mando un kalns","Distance Driver","Zeus"),
        (5,3,82,"Taisns metiens","Midrange","Buzzz"),
        (6,3,92,"plats, augšup kalnā","Distance Driver","Force"),
        (7,3,120,"Kalns uz leju ar precīzu trajektoriju.","Midrange","Buzzz OS"),
        (8,3,146,"Tāls forehand metiens","Fairway Driver","Vulture"),
        (9,4,211,"Tāls, augšup kalnā, jābūt uzmanīgam","Distance Driver","Escape"),
        (10,4,220,"Garš, bet kalns uz leju","Distance Driver","Zeus"),
        (11,3,80,"Pateicīgs, bet ar bīstamu hazardu","Midrange","Fuse"),
        (12,3,56,"Īss, šaurs un apmežots, daudz koku.","Putter","Aviar"),
        (13,3,78,"Liels hyzer metiens","Fairway Driver","FD"),
        (14,3,67,"Uzkalna metiens, liec jaudu forehand.","Distance Driver","Wave"),
        (15,3,88,"Sarežģīts dubult mando, vajag lielu precizitāti.","Fairway Driver","Undertaker"),
        (16,3,103,"Liec jaudu forehand un ceri uz labāko.","Fairway Driver","Sidewinder"),
        (17,3,70,"Mando no labās puses, salīdzinoši vienkāršs","Fairway Driver","FD"),
        (18,3,54,"Pēdējais grozs!","Midrange","Buzzz"),
    ]
c.executemany("""
    INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc)
    VALUES (?, ?, ?, ?, ?, ?)
""", grozi)

conn.commit()
conn.close()
print("Datubāze veiksmīgi izveidota!")
print(f"Ražotāji: {len(manufacturers)}")
print(f"Diski: {len(products)}")
print(f"Grozi: {len(grozi)}")
