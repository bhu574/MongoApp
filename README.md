# Endurance Tracker

A command-line database application for tracking running and cycling activities and the gear used in them (running shoes and bikes). Built with Python, PyMongo and MongoDB as a project for the NoSQL course.

## Data model

The database `endurance_tracker` has two collections:

- `gear`: `type` (string), `brand` (string), `model` (string), `purchase_date` (date), `total_km` (double), `retired` (boolean)
- `activities`: `gear_id` (ObjectId, reference to `gear._id`), `sport` (string), `date` (date), `distance_km` (double), `duration_min` (int), `avg_heart_rate` (int), `elevation_m` (int), `route` (string), `surfaces` (array of strings), `race` (boolean)

One piece of gear can be used in many activities. Each activity references its gear with the `gear_id` field.

## Project structure

```
endurance_tracker/
├── compose.yaml        # MongoDB and application containers
├── Dockerfile          # Python image for the application
├── requirements.txt    # Python dependencies (PyMongo)
├── app.py              # The application
├── db/
│   └── seed.js         # Creates the database, collections and test data
└── README.md
```

## Requirements

### Running with Docker (recommended)

- [Docker](https://docs.docker.com/get-docker/) (Docker Desktop on Windows and macOS, Docker Engine on Linux)
- Docker Compose v2 (included in Docker Desktop; the `docker compose` command must work)
- Free port `27018` on your computer (used to connect to the database from MongoDB Compass)

No local Python or MongoDB installation is needed.

### Running without Docker (optional)

- Python 3.12 or newer
- The PyMongo package: `python -m pip install -r requirements.txt`
- A running MongoDB server that the application can reach (for example, the one started with Docker Compose)

### Optional tools

- [MongoDB Compass](https://www.mongodb.com/products/tools/compass) for browsing the database

## Getting started

1. Start the database:

   ```
   docker compose up -d mongo
   ```

2. Create the database, collections and test data:

   ```
   docker compose exec mongo mongosh /seed/seed.js
   ```

   The output should end with `Valmis: gear = 4, activities = 6`.

3. Run the application:

   ```
   docker compose run --rm app
   ```

   Use `run` instead of `up`, so that the command-line prompts work.

4. When you are done, stop the containers:

   ```
   docker compose down
   ```

   The data is kept in a Docker volume. To also remove the data, use `docker compose down -v`.

## Connecting with MongoDB Compass

Use the connection string:

```
mongodb://localhost:27018/
```

The port is `27018` instead of the default `27017`, so that it does not conflict with a possible local MongoDB installation.

## Running without Docker

1. Make sure a MongoDB server is running, for example with `docker compose up -d mongo`.
2. Install the dependencies:

   ```
   python -m pip install -r requirements.txt
   ```

   If `python` does not work, try `python3`.
3. Set the connection string in the `MONGODB_URI` environment variable and run the application.

   macOS and Linux:

   ```
   export MONGODB_URI="mongodb://localhost:27018/"
   python app.py
   ```

   Windows PowerShell:

   ```
   $env:MONGODB_URI = "mongodb://localhost:27018/"
   python app.py
   ```

If `MONGODB_URI` is not set, the application falls back to `mongodb://localhost:27017/`.

## Resetting the test data

The seed script drops and recreates the collections, so it can be run again at any time:

```
docker compose exec mongo mongosh /seed/seed.js
```

## Troubleshooting

- **Port already in use:** change the left side of the port mapping in `compose.yaml` (for example `"27019:27017"`) and update the Compass connection string.
- **Compass shows the wrong database:** check that you are connecting to port `27018` and not to a local MongoDB on port `27017`.
- **Seed script not found:** make sure the `db` folder exists and restart the database with `docker compose up -d mongo`.