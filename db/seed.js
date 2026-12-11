// Treenipäiväkirja: tietokannan alustus ja testidata
// Aja: docker compose exec mongo mongosh /seed/seed.js

const database = db.getSiblingDB("endurance_tracker");

// Tyhjennä vanhat kokoelmat, jotta skriptin voi ajaa uudelleen
database.activities.drop();
database.gear.drop();

// Luo kokoelmat
database.createCollection("gear");
database.createCollection("activities");

// Varusteet
const g1 = database.gear.insertOne({
  type: "shoes",
  brand: "Asics",
  model: "Gel-Nimbus 26",
  purchase_date: new Date("2026-03-15"),
  total_km: 412.5,
  retired: false
});

const g2 = database.gear.insertOne({
  type: "shoes",
  brand: "Saucony",
  model: "Endorphin Speed 3",
  purchase_date: new Date("2026-06-01"),
  total_km: 128.0,
  retired: false
});

const g3 = database.gear.insertOne({
  type: "bike",
  brand: "Specialized",
  model: "Allez Sprint",
  purchase_date: new Date("2025-05-10"),
  total_km: 2350.0,
  retired: false
});

const g4 = database.gear.insertOne({
  type: "bike",
  brand: "Trek",
  model: "Domane AL 2",
  purchase_date: new Date("2022-04-20"),
  total_km: 6800.0,
  retired: true
});

// Treenit (gear_id viittaa gear-kokoelman _id-kenttään)
database.activities.insertMany([
  {
    gear_id: g1.insertedId,
    sport: "running",
    date: new Date("2026-11-28"),
    distance_km: 10.2,
    duration_min: NumberInt(58),
    avg_heart_rate: NumberInt(148),
    elevation_m: NumberInt(45),
    route: "Järvenkierros",
    surfaces: ["Asfaltti", "Hiekkatie"],
    race: false
  },
  {
    gear_id: g1.insertedId,
    sport: "running",
    date: new Date("2026-12-01"),
    distance_km: 5.0,
    duration_min: NumberInt(28),
    avg_heart_rate: NumberInt(155),
    elevation_m: NumberInt(15),
    route: "Kotilenkki",
    surfaces: ["Asfaltti"],
    race: false
  },
  {
    gear_id: g2.insertedId,
    sport: "running",
    date: new Date("2026-11-15"),
    distance_km: 21.1,
    duration_min: NumberInt(97),
    avg_heart_rate: NumberInt(168),
    elevation_m: NumberInt(60),
    route: "Syysmaraton",
    surfaces: ["Asfaltti"],
    race: true
  },
  {
    gear_id: g3.insertedId,
    sport: "cycling",
    date: new Date("2026-08-09"),
    distance_km: 65.4,
    duration_min: NumberInt(150),
    avg_heart_rate: NumberInt(138),
    elevation_m: NumberInt(420),
    route: "Maaseutukierros",
    surfaces: ["Asfaltti"],
    race: false
  },
  {
    gear_id: g3.insertedId,
    sport: "cycling",
    date: new Date("2026-09-05"),
    distance_km: 40.0,
    duration_min: NumberInt(78),
    avg_heart_rate: NumberInt(165),
    elevation_m: NumberInt(210),
    route: "Kilpa-ajo",
    surfaces: ["Asfaltti"],
    race: true
  },
  {
    gear_id: g4.insertedId,
    sport: "cycling",
    date: new Date("2025-07-12"),
    distance_km: 90.0,
    duration_min: NumberInt(210),
    avg_heart_rate: NumberInt(135),
    elevation_m: NumberInt(650),
    route: "Pitkä viikonloppulenkki",
    surfaces: ["Asfaltti", "Soratie"],
    race: false
  }
]);

print("Valmis: gear = " + database.gear.countDocuments() +
      ", activities = " + database.activities.countDocuments());