CREATE TABLE cancion (
	id int primary key,
	nombre varchar(50),
	artista varchar(50),
	album varchar(50),
	genero varchar(50),
	duracion int
);

INSERT INTO cancion VALUES
(1,'Highway to Hell','AC/DC','Highway to Hell','Hard Rock', 208),
(2,'Thunderstruck','AC/DC','The Razors Edge','Hard Rock', 292),
(3,'Hotel California','Eagles','Hotel California','Classic Rock', 391),
(4,'Vienna','Billy Joel','The Stranger','Soft rock', 214),
(5,'Stairway to Heaven','Led zeppelin','Led Zeppelin IV','Instrumental Rock', 482),
(6, 'OLIVIA LA FLAKA', 'Natanael Cano', 'Nata Montana', 'Corridos Tumbados', 194),
(7, 'ATRAVESAO', 'Rey Quinto', 'Atravesao', 'Regional Mexicano', 178),
(8, 'PARKA', 'Natanael Cano', 'Nata Montana', 'Corridos Tumbados', 173),
(9, 'Un Convoy', 'Natanael Cano', 'Nata Montana', 'Corridos Tumbados', 152),
(10, 'Delivery', 'Chino Pacas', 'Delivery - Single', 'Corridos Tumbados', 148),
(11, 'Nena Maldicion', 'Paulo Londra', 'Homerun', 'Trap Latino', 227),
(12, 'El Farsante', 'Ozuna', 'Odisea', 'Reggaeton', 233);

CREATE ROLE lector WITH LOGIN
PASSWORD 'leer';

GRANT SELECT
ON cancion
TO lector;
TO lector;
