
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS manufacturers;
DROP TABLE IF EXISTS course_holes;



CREATE TABLE manufacturers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    country TEXT
);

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
);

CREATE TABLE course_holes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hole_number INTEGER NOT NULL,
    par INTEGER NOT NULL,
    distance INTEGER NOT NULL,
    description TEXT,
    recommended_type TEXT,
    recommended_disc TEXT
);



INSERT INTO manufacturers (name, country) VALUES ('Innova', 'ASV');
INSERT INTO manufacturers (name, country) VALUES ('Discraft', 'ASV');
INSERT INTO manufacturers (name, country) VALUES ('Latitude 64', 'Zviedrija');
INSERT INTO manufacturers (name, country) VALUES ('Dynamic Discs', 'ASV');
INSERT INTO manufacturers (name, country) VALUES ('MVP', 'ASV');
INSERT INTO manufacturers (name, country) VALUES ('Gateway', 'ASV');
INSERT INTO manufacturers (name, country) VALUES ('Prodigy', 'ASV');
INSERT INTO manufacturers (name, country) VALUES ('Kastaplast', 'Zviedrija');
INSERT INTO manufacturers (name, country) VALUES ('Discmania', 'Somija');
INSERT INTO manufacturers (name, country) VALUES ('Westside', 'Somija');



-- Tāluma Drivers --

-- Innova
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Destroyer', 'Distance Driver', 12, 5, -1, 3, 18.99, 'Ātrs tāluma drivers.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Wraith', 'Distance Driver', 11, 5, -1, 3, 17.99, 'Stabils tāluma drivers..', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Boss', 'Distance Driver', 13, 5, -1, 3, 19.99, 'Ļoti ātrs disks.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Shryke', 'Distance Driver', 13, 6, -2, 2, 19.99, 'Nestabils drivers ar planēšanu.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Tern', 'Distance Driver', 12, 6, -3, 2, 18.99, 'Nestabils tāluma disks.', 1);

-- Discraft
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Zeus', 'Distance Driver', 12, 5, -1, 3, 18.99, 'Pārāk stabils disks stiprai rokai.', 2);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Force', 'Distance Driver', 12, 5, 0, 3, 17.99, 'Maksimāla attāluma disks.', 2);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Pulse', 'Distance Driver', 11, 5, -1, 2, 16.99, 'Nestabils tāluma disks.', 2);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Crank', 'Distance Driver', 13, 5, -2, 2, 17.99, 'Ļoti ātrs disks.', 2);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Thrasher', 'Distance Driver', 12, 5, -3, 2, 17.99, 'Nestabils drivers.', 2);

-- Latitude 64
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Ballista', 'Distance Driver', 12, 5, -1, 3, 19.99, 'Pārāk stabils tāluma disks.', 3);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Ballista Pro', 'Distance Driver', 14, 5, 0, 3, 20.99, 'Ļoti ātrs disks.', 3);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Havoc', 'Distance Driver', 12, 5, -2, 2, 18.99, 'Nestabils tāluma disks.', 3);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Cannon', 'Distance Driver', 14, 5, -1, 3, 19.99, 'Viens no ātrākajiem diskiem.', 3);

-- Dynamic Discs
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Renegade', 'Distance Driver', 11, 5, -2, 3, 17.99, 'Nestabils tāluma disks.', 4);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Trespass', 'Distance Driver', 12, 5, -1, 3, 18.99, 'Stabils tāluma disks.', 4);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Escape', 'Distance Driver', 9, 5, -1, 2, 16.99, 'Taisns tāluma disks.', 4);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Defender', 'Distance Driver', 12, 5, 0, 3, 18.99, 'Pārāk stabils tāluma disks.', 4);

-- MVP
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Photon', 'Distance Driver', 11, 5, -1, 3, 19.99, 'Pārāk stabils ar gyro.', 5);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Nitro', 'Distance Driver', 12, 5, -1, 3, 19.99, 'Pārāk stabils drivers.', 5);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Octane', 'Distance Driver', 13, 5, -1, 2, 19.99, 'Ātrs, nestabils drivers.', 5);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Wave', 'Distance Driver', 11, 6, -2, 2, 19.99, 'Nestabils drivers.', 5);

-- Kastaplast
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Grym', 'Distance Driver', 13, 5, -1, 3, 20.99, 'Ātrs, pārāk stabils drivers.', 8);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Rask', 'Distance Driver', 14, 4, 0, 4, 20.99, 'Ļoti ātrs, pārāk stabils disks.', 8);

-- Discmania
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('DD3', 'Distance Driver', 12, 5, -1, 3, 19.99, 'Stabils tāluma disks.', 9);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('DD1', 'Distance Driver', 12, 5, -2, 2, 19.99, 'Nestabils tāluma drivers.', 9);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Enigma', 'Distance Driver', 12, 5, -1, 2, 19.99, 'Ātrs tāluma disks.', 9);

-- Westside
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Sword', 'Distance Driver', 12, 5, -1, 3, 18.99, 'Stabils tāluma disks.', 10);

-- Fairway Drivers --

-- Innova
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Leopard3', 'Fairway Driver', 7, 5, -2, 1, 15.99, 'Taisns fairway drivers. Labs iesācējiem.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('TeeBird3', 'Fairway Driver', 8, 4, 0, 2, 15.99, 'Stabils fairway drivers.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Eagle', 'Fairway Driver', 7, 4, -1, 2, 14.99, 'Daudzpusīgs fairway drivers.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Sidewinder', 'Fairway Driver', 9, 5, -3, 1, 15.99, 'Nestabils fairway drivers.', 1);

-- Discraft
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Stalker', 'Fairway Driver', 7, 5, -1, 1, 14.99, 'Taisns fairway drivers.', 2);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Undertaker', 'Fairway Driver', 9, 4, -1, 2, 15.99, 'Stabils fairway drivers.', 2);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Vulture', 'Fairway Driver', 8, 4, -1, 2, 15.99, 'Pārāk stabils fairway drivers.', 2);

-- Latitude 64
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('River', 'Fairway Driver', 7, 7, -1, 1, 16.99, 'Lieliskas planēšanas disks.', 3);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Fury', 'Fairway Driver', 8, 5, -2, 1, 16.99, 'Nestabils fairway drivers.', 3);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Saint', 'Fairway Driver', 9, 7, -1, 2, 16.99, 'Stabils fairway drivers.', 3);

-- Kastaplast
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Stag', 'Fairway Driver', 8, 5, -1, 2, 17.99, 'Stabils fairway drivers.', 8);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Falk', 'Fairway Driver', 9, 6, -2, 1, 17.99, 'Nestabils fairway drivers.', 8);

-- Discmania
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('FD', 'Fairway Driver', 7, 6, -1, 1, 16.99, 'Taisns fairway drivers.', 9);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('FD2', 'Fairway Driver', 7, 4, 0, 2, 16.99, 'Pārāk stabils fairway drivers.', 9);

-- Dynamic Discs
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Convict', 'Fairway Driver', 9, 4, -1, 3, 16.99, 'Pārāk stabils fairway drivers.', 4);

-- Midrange --

-- Innova
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Roc3', 'Midrange', 5, 4, 0, 3, 14.99, 'Uzticamākais midrange disks.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Mako3', 'Midrange', 5, 4, 0, 0, 14.99, 'Taisns midrange disks.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Rhyno', 'Midrange', 2, 1, 0, 3, 13.99, 'Pārāk stabils pieejas disks.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Gator', 'Midrange', 5, 2, 0, 4, 14.99, 'Pārāk stabils midrange.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Panther', 'Midrange', 5, 4, -2, 1, 14.99, 'Nestabils midrange.', 1);

-- Discraft
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Buzzz', 'Midrange', 5, 4, -1, 1, 14.99, 'Populārākais midrange disks.', 2);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Wasp', 'Midrange', 5, 3, 0, 2, 14.99, 'Pārāk stabils midrange.', 2);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Comet', 'Midrange', 4, 5, -2, 1, 14.99, 'Nestabils midrange.', 2);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Buzzz OS', 'Midrange', 5, 3, 0, 3, 14.99, 'Pārāk stabila Buzzz versija.', 2);

-- Dynamic Discs
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Truth', 'Midrange', 5, 5, -1, 1, 15.99, 'Taisns midrange disks.', 4);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Emac Truth', 'Midrange', 5, 4, 0, 2, 15.99, 'Pārāk stabila Truth versija.', 4);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Evidence', 'Midrange', 5, 5, -2, 0, 15.99, 'Nestabils midrange.', 4);

-- MVP
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Hex', 'Midrange', 5, 5, -1, 1, 16.99, 'Midrange ar gyro tehnoloģiju.', 5);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Deflector', 'Midrange', 5, 4, 0, 4, 16.99, 'Pārāk stabils midrange.', 5);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Reactor', 'Midrange', 5, 4, -1, 2, 16.99, 'Stabils midrange.', 5);

-- Latitude 64
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Svea', 'Midrange', 5, 6, -2, 0, 16.99, 'Nestabils midrange ar planēšanu.', 3);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Fuse', 'Midrange', 5, 6, -1, 0, 16.99, 'Taisns midrange.', 3);

-- Kastaplast
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Kaxe', 'Midrange', 5, 4, 0, 3, 17.99, 'Pārāk stabils midrange.', 8);

-- Discmania
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('MD', 'Midrange', 5, 5, -1, 1, 16.99, 'Taisns midrange disks.', 9);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('MD3', 'Midrange', 5, 4, 0, 2, 16.99, 'Stabils midrange.', 9);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('MD4', 'Midrange', 5, 4, 0, 3, 16.99, 'Pārāk stabils midrange.', 9);

-- Putteri --

-- Innova
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Aviar', 'Putter', 2, 3, 0, 1, 12.99, 'Populārākais putters.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('DX Aviar', 'Putter', 2, 3, -1, 1, 9.99, 'Lēts putters iesācējiem.', 1);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Nova', 'Putter', 2, 3, 0, 0, 14.99, 'Taisns putters.', 1);

-- Discraft
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Challenger', 'Putter', 2, 3, -1, 2, 12.99, 'Stabils putters.', 2);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Magnet', 'Putter', 2, 3, -1, 1, 12.99, 'Pateicīgs putters.', 2);

-- Gateway
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Wizard', 'Putter', 2, 3, 0, 2, 13.99, 'Stabils putters.', 6);
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Warlock', 'Putter', 2, 3, 0, 1, 13.99, 'Taisns putters.', 6);

-- Dynamic Discs
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Judge', 'Putter', 2, 4, -1, 1, 13.99, 'Taisns putters ar planēšanu.', 4);

-- MVP
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Ion', 'Putter', 3, 3, 0, 2, 15.99, 'Stabils putters ar gyro.', 5);

-- Kastaplast
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Reko', 'Putter', 3, 3, 0, 1, 15.99, 'Taisns putters.', 8);

-- Latitude 64
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('Pure', 'Putter', 3, 3, -1, 1, 14.99, 'Ērts putters.', 3);

-- Discmania
INSERT INTO products (name, type, speed, glide, turn, fade, price, description, manufacturer_id) VALUES ('P2', 'Putter', 2, 3, 0, 2, 15.99, 'Stabils putters.', 9);



INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (1,3,92,"šaurs metiens, kur vienā pusē ir mando otrā mežs.","Vulture","Fairway Driver");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (2,4,144,"Līkums pa kreisi, vajag ļoti lielu precizitāti.","Fairway Driver","TeeBird3");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (3,3,86,"nedaudz griežas pa labi, nepieciešana precizitāte","Fairway Driver","River");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (4,3,90,"dubult mando un kalns","Distance Driver","Zeus");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (5,3,82,"Taisns metiens","Midrange","Buzzz");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (6,3,92,"plats, augšup kalnā","Distance Driver","Force");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (7,3,120,"Kalns uz leju ar precīzu trajektoriju.","Midrange","Buzzz OS");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (8,3,146,"Tāls forehand metiens","Fairway Driver","Vulture");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (9,4,211,"Tāls, augšup kalnā, jābūt uzmanīgam","Distance Driver","Escape");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (10,4,220,"Garš, bet kalns uz leju","Distance Driver","Zeus");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (11,3,80,"Pateicīgs, bet ar bīstamu hazardu","Midrange","Fuse");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (12,3,56,"Īss, šaurs un apmežots, daudz koku.","Putter","Aviar");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (13,3,78,"Liels hyzer metiens","Fairway Driver","FD");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (14,3,67,"Uzkalna metiens, liec jaudu forehand.","Distance Driver","Wave");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (15,3,88,"Sarežģīts dubult mando, vajag lielu precizitāti.","Fairway Driver","Undertaker");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (16,3,103,"Liec jaudu forehand un ceri uz labāko.","Fairway Driver","Sidewinder");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (17,3,70,"Mando no labās puses, salīdzinoši vienkāršs","Fairway Driver","FD");
INSERT INTO course_holes (hole_number, par, distance, description, recommended_type, recommended_disc) VALUES (18,3,54,"Pēdējais grozs!","Midrange","Buzzz");
