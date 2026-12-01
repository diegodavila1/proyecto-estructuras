--usar en base de datos llamada baseCanciones
CREATE TABLE cancion (

	id int primary key,
	nombre varchar(50),
	artista varchar(50),
	album varchar(50),
	genero varchar(50),
	duracion int

)

INSERT INTO cancion VALUES
(1,'Highway to Hell','AC/DC','Highway to Hell','Hard Rock'),
(2,'Thunderstruck','AC/DC','The Razors Edge','Hard Rock'),
(3,'Hotel California','Eagles','Hotel California','Classic Rock'),
(4,'Vienna','Billy Joel','The Stranger','Soft rock'),
(5,'Stairway to Heaven','Led zeppelin','Led Zeppelin IV','Instrumental Rock');


CREATE ROLE lector WITH LOGIN
PASSWORD 'leer';

GRANT SELECT
ON cancion
TO lector;
