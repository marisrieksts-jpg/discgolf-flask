# Disku golfa mājaslapa - mans skolas projekts

from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

DB_FILE = "discgolf.db"

# datubāzes funkcija - atver savienojumu
def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

# izveido datubāzi ja vēl nav
def init_db():
    if os.path.exists(DB_FILE):
        return  
    print("Veidoju jaunu datubāzi...")
    conn = get_db()
    c = conn.cursor()

    # tabulas - ražotāji, diski, trases, grozi
    c.execute("""CREATE TABLE manufacturers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        country TEXT
    )""")

    c.execute("""CREATE TABLE products (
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
        FOREIGN KEY (manufacturer_id) REFERENCES manufacturers(id)
    )""")

    c.execute("""CREATE TABLE course_holes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        hole_number INTEGER NOT NULL,
        par INTEGER NOT NULL,
        distance INTEGER NOT NULL,
        description TEXT,
        recommended_type TEXT,
        recommended_disc TEXT
    )""")

    
    razotaji = [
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
    c.executemany("INSERT INTO manufacturers (name, country) VALUES (?, ?)", razotaji)

    
    diski = [
        # tāluma driveri - tie lido tālāk bet grūtāk kontrolēt
        ("Destroyer","Distance Driver",12,5,-1,3,18.99,"Ātrs tāluma drivers.",1),
        ("Wraith","Distance Driver",11,5,-1,3,17.99,"Stabils tāluma drivers.",1),
        ("Boss","Distance Driver",13,5,-1,3,19.99,"Ļoti ātrs disks.",1),
        ("Shryke","Distance Driver",13,6,-2,2,19.99,"Nestabils drivers ar planēšanu.",1),
        ("Tern","Distance Driver",12,6,-3,2,18.99,"Nestabils tāluma disks.",1),
        ("Zeus","Distance Driver",12,5,-1,3,18.99,"Pārāk stabils disks stiprai rokai.",2),
        ("Force","Distance Driver",12,5,0,3,17.99,"Maksimāla attāluma disks.",2),
        ("Pulse","Distance Driver",11,5,-1,2,16.99,"Nestabils tāluma disks.",2),
        ("Crank","Distance Driver",13,5,-2,2,17.99,"Ļoti ātrs disks.",2),
        ("Thrasher","Distance Driver",12,5,-3,2,17.99,"Nestabils drivers.",2),
        ("Ballista","Distance Driver",12,5,-1,3,19.99,"Pārāk stabils tāluma disks.",3),
        ("Ballista Pro","Distance Driver",14,5,0,3,20.99,"Ļoti ātrs disks.",3),
        ("Havoc","Distance Driver",12,5,-2,2,18.99,"Nestabils tāluma disks.",3),
        ("Cannon","Distance Driver",14,5,-1,3,19.99,"Viens no ātrākajiem diskiem.",3),
        ("Renegade","Distance Driver",11,5,-2,3,17.99,"Nestabils tāluma disks.",4),
        ("Trespass","Distance Driver",12,5,-1,3,18.99,"Stabils tāluma disks.",4),
        ("Escape","Distance Driver",9,5,-1,2,16.99,"Taisns tāluma disks.",4),
        ("Defender","Distance Driver",12,5,0,3,18.99,"Pārāk stabils tāluma disks.",4),
        ("Photon","Distance Driver",11,5,-1,3,19.99,"Pārāk stabils ar gyro.",5),
        ("Nitro","Distance Driver",12,5,-1,3,19.99,"Pārāk stabils drivers.",5),
        ("Octane","Distance Driver",13,5,-1,2,19.99,"Ātrs, nestabils drivers.",5),
        ("Wave","Distance Driver",11,6,-2,2,19.99,"Nestabils drivers.",5),
        ("Grym","Distance Driver",13,5,-1,3,20.99,"Ātrs, pārāk stabils drivers.",8),
        ("Rask","Distance Driver",14,4,0,4,20.99,"Ļoti ātrs, pārāk stabils disks.",8),
        ("DD3","Distance Driver",12,5,-1,3,19.99,"Stabils tāluma disks.",9),
        ("DD1","Distance Driver",12,5,-2,2,19.99,"Nestabils tāluma drivers.",9),
        ("Enigma","Distance Driver",12,5,-1,2,19.99,"Ātrs tāluma disks.",9),
        ("Sword","Distance Driver",12,5,-1,3,18.99,"Stabils tāluma disks.",10),
        # fairway driveri - labi vidējiem metieniem
        ("Leopard3","Fairway Driver",7,5,-2,1,15.99,"Taisns fairway drivers. Labs iesācējiem.",1),
        ("TeeBird3","Fairway Driver",8,4,0,2,15.99,"Stabils fairway drivers.",1),
        ("Eagle","Fairway Driver",7,4,-1,2,14.99,"Daudzpusīgs fairway drivers.",1),
        ("Sidewinder","Fairway Driver",9,5,-3,1,15.99,"Nestabils fairway drivers.",1),
        ("Stalker","Fairway Driver",7,5,-1,1,14.99,"Taisns fairway drivers.",2),
        ("Undertaker","Fairway Driver",9,4,-1,2,15.99,"Stabils fairway drivers.",2),
        ("Vulture","Fairway Driver",8,4,-1,2,15.99,"Pārāk stabils fairway drivers.",2),
        ("River","Fairway Driver",7,7,-1,1,16.99,"Lieliskas planēšanas disks.",3),
        ("Fury","Fairway Driver",8,5,-2,1,16.99,"Nestabils fairway drivers.",3),
        ("Saint","Fairway Driver",9,7,-1,2,16.99,"Stabils fairway drivers.",3),
        ("Stag","Fairway Driver",8,5,-1,2,17.99,"Stabils fairway drivers.",8),
        ("Falk","Fairway Driver",9,6,-2,1,17.99,"Nestabils fairway drivers.",8),
        ("FD","Fairway Driver",7,6,-1,1,16.99,"Taisns fairway drivers.",9),
        ("FD2","Fairway Driver",7,4,0,2,16.99,"Pārāk stabils fairway drivers.",9),
        ("Convict","Fairway Driver",9,4,-1,3,16.99,"Pārāk stabils fairway drivers.",4),
        # midrange - manuprāt visnoderīgākie
        ("Roc3","Midrange",5,4,0,3,14.99,"Uzticamākais midrange disks.",1),
        ("Mako3","Midrange",5,4,0,0,14.99,"Taisns midrange disks.",1),
        ("Rhyno","Midrange",2,1,0,3,13.99,"Pārāk stabils pieejas disks.",1),
        ("Gator","Midrange",5,2,0,4,14.99,"Pārāk stabils midrange.",1),
        ("Panther","Midrange",5,4,-2,1,14.99,"Nestabils midrange.",1),
        ("Buzzz","Midrange",5,4,-1,1,14.99,"Populārākais midrange disks.",2),
        ("Wasp","Midrange",5,3,0,2,14.99,"Pārāk stabils midrange.",2),
        ("Comet","Midrange",4,5,-2,1,14.99,"Nestabils midrange.",2),
        ("Buzzz OS","Midrange",5,3,0,3,14.99,"Pārāk stabila Buzzz versija.",2),
        ("Truth","Midrange",5,5,-1,1,15.99,"Taisns midrange disks.",4),
        ("Emac Truth","Midrange",5,4,0,2,15.99,"Pārāk stabila Truth versija.",4),
        ("Evidence","Midrange",5,5,-2,0,15.99,"Nestabils midrange.",4),
        ("Hex","Midrange",5,5,-1,1,16.99,"Midrange ar gyro tehnoloģiju.",5),
        ("Deflector","Midrange",5,4,0,4,16.99,"Pārāk stabils midrange.",5),
        ("Reactor","Midrange",5,4,-1,2,16.99,"Stabils midrange.",5),
        ("Svea","Midrange",5,6,-2,0,16.99,"Nestabils midrange ar planēšanu.",3),
        ("Fuse","Midrange",5,6,-1,0,16.99,"Taisns midrange.",3),
        ("Kaxe","Midrange",5,4,0,3,17.99,"Pārāk stabils midrange.",8),
        ("MD","Midrange",5,5,-1,1,16.99,"Taisns midrange disks.",9),
        ("MD3","Midrange",5,4,0,2,16.99,"Stabils midrange.",9),
        ("MD4","Midrange",5,4,0,3,16.99,"Pārāk stabils midrange.",9),
        # putteri - grozā mešanai
        ("Aviar","Putter",2,3,0,1,12.99,"Populārākais putters.",1),
        ("DX Aviar","Putter",2,3,-1,1,9.99,"Lēts putters iesācējiem.",1),
        ("Nova","Putter",2,3,0,0,14.99,"Taisns putters.",1),
        ("Challenger","Putter",2,3,-1,2,12.99,"Stabils putters.",2),
        ("Magnet","Putter",2,3,-1,1,12.99,"Pateicīgs putters.",2),
        ("Wizard","Putter",2,3,0,2,13.99,"Stabils putters.",6),
        ("Warlock","Putter",2,3,0,1,13.99,"Taisns putters.",6),
        ("Judge","Putter",2,4,-1,1,13.99,"Taisns putters ar planēšanu.",4),
        ("Ion","Putter",3,3,0,2,15.99,"Stabils putters ar gyro.",5),
        ("Reko","Putter",3,3,0,1,15.99,"Taisns putters.",8),
        ("Pure","Putter",3,3,-1,1,14.99,"Ērts putters.",3),
        ("P2","Putter",2,3,0,2,15.99,"Stabils putters.",9),
    ]
    c.executemany("""INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""", diski)

    # Riekstukalna trase - 18 grozi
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
    c.executemany("""INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc)
        VALUES (?, ?, ?, ?, ?, ?)""", grozi)

    conn.commit()
    conn.close()
    print("Gatavs! Datubāze izveidota.")


init_db()


# sākuma lapa
@app.route("/")
def index():
    conn = get_db()
    # saskaitām cik ir ierakstu
    skaits_diski = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    skaits_razotaji = conn.execute("SELECT COUNT(*) FROM manufacturers").fetchone()[0]
    skaits_grozi = conn.execute("SELECT COUNT(*) FROM course_holes").fetchone()[0]
    kopa_par = conn.execute("SELECT SUM(par) FROM course_holes").fetchone()[0] or 0

    # parādām pirmos 8 diskus
    top_diski = conn.execute("""
        SELECT p.*, m.name as manufacturer_name
        FROM products p LEFT JOIN manufacturers m ON p.manufacturer_id = m.id
        ORDER BY p.id LIMIT 8
    """).fetchall()

    # ražotāji ar disku skaitu
    razotaji = conn.execute("""
        SELECT m.*, COUNT(p.id) as disc_count
        FROM manufacturers m LEFT JOIN products p ON p.manufacturer_id = m.id
        GROUP BY m.id
    """).fetchall()
    conn.close()

    return render_template("index.html",
        skaits_diski=skaits_diski,
        skaits_razotaji=skaits_razotaji,
        skaits_grozi=skaits_grozi,
        kopa_par=kopa_par,
        top_diski=top_diski,
        razotaji=razotaji)

# veikala lapa ar filtrēšanu
@app.route("/veikals")
def veikals():
    conn = get_db()
    veids = request.args.get("type", "")
    razotajs = request.args.get("manufacturer", "")
    meklet = request.args.get("search", "")

    # būvējam SQL vaicājumu atkarībā no filtriem
    sql = """SELECT p.*, m.name as manufacturer_name
        FROM products p LEFT JOIN manufacturers m ON p.manufacturer_id = m.id WHERE 1=1"""
    params = []

    if veids:
        sql += " AND p.type = ?"
        params.append(veids)
    if razotajs:
        sql += " AND p.manufacturer_id = ?"
        params.append(razotajs)
    if meklet:
        sql += " AND (p.name LIKE ? OR m.name LIKE ?)"
        params.append("%" + meklet + "%")
        params.append("%" + meklet + "%")

    sql += " ORDER BY p.name"
    produkti = conn.execute(sql, params).fetchall()
    visi_razotaji = conn.execute("SELECT * FROM manufacturers ORDER BY name").fetchall()
    conn.close()

    return render_template("products.html",
        produkti=produkti,
        visi_razotaji=visi_razotaji,
        filtres_veids=veids,
        filtres_razotajs=razotajs,
        filtres_meklet=meklet,
        forma=None, produkts=None, razotajs_obj=None)

# pievienot disku
@app.route("/veikals/pievienot", methods=["GET", "POST"])
def pievienot_disku():
    conn = get_db()
    if request.method == "POST":
        # ņemam datus no formas
        nosaukums = request.form["name"]
        veids = request.form["type"]
        atrums = request.form.get("speed") or None
        planesana = request.form.get("glide") or None
        pagrieziens = request.form.get("turn", "") or None
        beigu_loks = request.form.get("fade") or None
        cena = request.form["price"]
        apraksts = request.form.get("description") or None
        razotaja_id = request.form.get("manufacturer_id") or None

        conn.execute("""INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (nosaukums, veids, atrums, planesana, pagrieziens, beigu_loks, cena, apraksts, razotaja_id))
        conn.commit()
        conn.close()
        return redirect(url_for("veikals"))

    produkti = conn.execute("""SELECT p.*, m.name as manufacturer_name
        FROM products p LEFT JOIN manufacturers m ON p.manufacturer_id = m.id ORDER BY p.name""").fetchall()
    visi_razotaji = conn.execute("SELECT * FROM manufacturers ORDER BY name").fetchall()
    conn.close()
    return render_template("products.html",
        produkti=produkti, visi_razotaji=visi_razotaji,
        filtres_veids="", filtres_razotajs="", filtres_meklet="",
        forma="disks", produkts=None, razotajs_obj=None)

# rediģēt disku
@app.route("/veikals/rediget/<int:id>", methods=["GET", "POST"])
def rediget_disku(id):
    conn = get_db()
    produkts = conn.execute("SELECT * FROM products WHERE id = ?", (id,)).fetchone()

    if request.method == "POST":
        nosaukums = request.form["name"]
        veids = request.form["type"]
        atrums = request.form.get("speed") or None
        planesana = request.form.get("glide") or None
        pagrieziens = request.form.get("turn", "") or None
        beigu_loks = request.form.get("fade") or None
        cena = request.form["price"]
        apraksts = request.form.get("description") or None
        razotaja_id = request.form.get("manufacturer_id") or None

        conn.execute("""UPDATE products SET name=?, type=?, speed=?, glide=?, turn=?, fade=?,
            price=?, description=?, manufacturer_id=? WHERE id=?""",
            (nosaukums, veids, atrums, planesana, pagrieziens, beigu_loks, cena, apraksts, razotaja_id, id))
        conn.commit()
        conn.close()
        return redirect(url_for("veikals"))

    produkti = conn.execute("""SELECT p.*, m.name as manufacturer_name
        FROM products p LEFT JOIN manufacturers m ON p.manufacturer_id = m.id ORDER BY p.name""").fetchall()
    visi_razotaji = conn.execute("SELECT * FROM manufacturers ORDER BY name").fetchall()
    conn.close()
    return render_template("products.html",
        produkti=produkti, visi_razotaji=visi_razotaji,
        filtres_veids="", filtres_razotajs="", filtres_meklet="",
        forma="disks", produkts=produkts, razotajs_obj=None)

# dzēst disku
@app.route("/veikals/dzest/<int:id>", methods=["POST"])
def dzest_disku(id):
    conn = get_db()
    conn.execute("DELETE FROM products WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("veikals"))

# pievienot ražotāju
@app.route("/razotajs/pievienot", methods=["GET", "POST"])
def pievienot_razotaju():
    conn = get_db()
    if request.method == "POST":
        nosaukums = request.form["name"]
        valsts = request.form.get("country") or None
        conn.execute("INSERT INTO manufacturers (name, country) VALUES (?, ?)", (nosaukums, valsts))
        conn.commit()
        conn.close()
        return redirect(url_for("veikals"))

    produkti = conn.execute("""SELECT p.*, m.name as manufacturer_name
        FROM products p LEFT JOIN manufacturers m ON p.manufacturer_id = m.id ORDER BY p.name""").fetchall()
    visi_razotaji = conn.execute("SELECT * FROM manufacturers ORDER BY name").fetchall()
    conn.close()
    return render_template("products.html",
        produkti=produkti, visi_razotaji=visi_razotaji,
        filtres_veids="", filtres_razotajs="", filtres_meklet="",
        forma="razotajs", produkts=None, razotajs_obj=None)

# rediģēt ražotāju
@app.route("/razotajs/rediget/<int:id>", methods=["GET", "POST"])
def rediget_razotaju(id):
    conn = get_db()
    razotajs = conn.execute("SELECT * FROM manufacturers WHERE id = ?", (id,)).fetchone()

    if request.method == "POST":
        nosaukums = request.form["name"]
        valsts = request.form.get("country") or None
        conn.execute("UPDATE manufacturers SET name=?, country=? WHERE id=?", (nosaukums, valsts, id))
        conn.commit()
        conn.close()
        return redirect(url_for("veikals"))

    produkti = conn.execute("""SELECT p.*, m.name as manufacturer_name
        FROM products p LEFT JOIN manufacturers m ON p.manufacturer_id = m.id ORDER BY p.name""").fetchall()
    visi_razotaji = conn.execute("SELECT * FROM manufacturers ORDER BY name").fetchall()
    conn.close()
    return render_template("products.html",
        produkti=produkti, visi_razotaji=visi_razotaji,
        filtres_veids="", filtres_razotajs="", filtres_meklet="",
        forma="razotajs", produkts=None, razotajs_obj=razotajs)

# dzēst ražotāju
@app.route("/razotajs/dzest/<int:id>", methods=["POST"])
def dzest_razotaju(id):
    conn = get_db()
    conn.execute("DELETE FROM manufacturers WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("veikals"))

# trases lapa
@app.route("/trase")
def trase():
    conn = get_db()
    grozi = conn.execute("SELECT * FROM course_holes ORDER BY hole_number").fetchall()
    kopa_par = conn.execute("SELECT SUM(par) FROM course_holes").fetchone()[0] or 0
    kopa_dist = conn.execute("SELECT SUM(distance) FROM course_holes").fetchone()[0] or 0
    conn.close()
    return render_template("course.html",
        grozi=grozi, kopa_par=kopa_par, kopa_dist=kopa_dist,
        forma=None, grozs=None)

# pievienot grozu
@app.route("/trase/pievienot", methods=["GET", "POST"])
def pievienot_grozu():
    conn = get_db()
    if request.method == "POST":
        numurs = request.form["hole_number"]
        par = request.form["par"]
        distance = request.form["distance"]
        apraksts = request.form.get("description") or None
        ieteikuma_veids = request.form.get("recommended_type") or None
        ieteikuma_disks = request.form.get("recommended_disc") or None

        conn.execute("""INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc)
            VALUES (?, ?, ?, ?, ?, ?)""",
            (numurs, par, distance, apraksts, ieteikuma_veids, ieteikuma_disks))
        conn.commit()
        conn.close()
        return redirect(url_for("trase"))

    grozi = conn.execute("SELECT * FROM course_holes ORDER BY hole_number").fetchall()
    kopa_par = conn.execute("SELECT SUM(par) FROM course_holes").fetchone()[0] or 0
    kopa_dist = conn.execute("SELECT SUM(distance) FROM course_holes").fetchone()[0] or 0
    conn.close()
    return render_template("course.html",
        grozi=grozi, kopa_par=kopa_par, kopa_dist=kopa_dist,
        forma="grozs", grozs=None)

# rediģēt grozu
@app.route("/trase/rediget/<int:id>", methods=["GET", "POST"])
def rediget_grozu(id):
    conn = get_db()
    grozs = conn.execute("SELECT * FROM course_holes WHERE id = ?", (id,)).fetchone()

    if request.method == "POST":
        numurs = request.form["hole_number"]
        par = request.form["par"]
        distance = request.form["distance"]
        apraksts = request.form.get("description") or None
        ieteikuma_veids = request.form.get("recommended_type") or None
        ieteikuma_disks = request.form.get("recommended_disc") or None

        conn.execute("""UPDATE course_holes SET hole_number=?, par=?, distance=?,
            description=?, recommended_type=?, recommended_disc=? WHERE id=?""",
            (numurs, par, distance, apraksts, ieteikuma_veids, ieteikuma_disks, id))
        conn.commit()
        conn.close()
        return redirect(url_for("trase"))

    grozi = conn.execute("SELECT * FROM course_holes ORDER BY hole_number").fetchall()
    kopa_par = conn.execute("SELECT SUM(par) FROM course_holes").fetchone()[0] or 0
    kopa_dist = conn.execute("SELECT SUM(distance) FROM course_holes").fetchone()[0] or 0
    conn.close()
    return render_template("course.html",
        grozi=grozi, kopa_par=kopa_par, kopa_dist=kopa_dist,
        forma="grozs", grozs=grozs)

# dzēst grozu
@app.route("/trase/dzest/<int:id>", methods=["POST"])
def dzest_grozu(id):
    conn = get_db()
    conn.execute("DELETE FROM course_holes WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("trase"))

# noteikumu lapa
@app.route("/noteikumi")
def noteikumi():
    return render_template("rules.html")

# palaižam serveri
if __name__ == "__main__":
    app.run(debug=True)
