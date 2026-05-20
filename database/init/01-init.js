db = db.getSiblingDB('proyectodb');

db.createCollection('juegos');
db.createCollection('alquileres');

db.juegos.insertMany([
  { titulo: "God of War Ragnarök", plataforma: "PS5", genero: "Acción", precio_dia: 25.00, disponible: true },
  { titulo: "Zelda: Tears of the Kingdom", plataforma: "Switch", genero: "Aventura", precio_dia: 20.00, disponible: true },
  { titulo: "Elden Ring", plataforma: "PS5", genero: "RPG", precio_dia: 20.00, disponible: true },
  { titulo: "Forza Horizon 5", plataforma: "Xbox", genero: "Carreras", precio_dia: 15.00, disponible: true },
  { titulo: "Spider-Man 2", plataforma: "PS5", genero: "Acción", precio_dia: 25.00, disponible: true },
  { titulo: "Hogwarts Legacy", plataforma: "PC", genero: "RPG", precio_dia: 15.00, disponible: true }
]);