# Late Show API

A Flask REST API for managing TV show episodes, guests, and their appearances.

## Overview

This API provides endpoints to manage episodes of a late-night television show, including guests and their appearances with ratings. The application uses SQLAlchemy ORM for database operations and implements proper data validation and error handling.

## Features

- **Episode Management**: List and retrieve episode details with associated guest appearances
- **Guest Management**: View all guest information
- **Appearance Management**: Create and track guest appearances on episodes with ratings
- **Data Validation**: Ensures appearance ratings are within valid range (1-5)
## Database Models

### Episode
- `id` (Integer): Primary key
- `date` (String): Episode air date
- `number` (Integer): Episode number
- **Relationships**: Has many `Guest`s through `Appearance`

### Guest
- `id` (Integer): Primary key
- `name` (String): Guest name
- `occupation` (String): Guest occupation
# Late Show API (Phase 4 challenge)

Minimal Flask API for managing episodes, guests, and appearances required for the Phase 4 Late Show challenge.

Quick start

- Create and activate a Python virtual environment
- Install dependencies: `pip install -r requirements.txt`
- Seed the DB: `python seed.py`
- Run the app: `python app.py` (server at http://localhost:5000)

Required endpoints

- `GET /episodes` — list episodes (id, date, number)
- `GET /episodes/<id>` — episode details including `appearances` (with guest data)
- `GET /guests` — list guests (id, name, occupation)
- `POST /appearances` — create an appearance: `{ "rating":int, "episode_id":int, "guest_id":int }`

Notes

- `Appearance.rating` must be an integer between 1 and 5 (inclusive).
- Cascade deletes are enabled for appearances when an episode or guest is removed.
- Use the provided Postman collection `challenge-4-lateshow.postman_collection.json` to test endpoints.

Project files

- `app.py`, `routes.py`, `models.py`, `database.py`, `seed.py`, `requirements.txt`, `README.md`

Author

Ronnie Gikondi


├── app.py              # Flask application factory
├── database.py         # Database configuration
├── models.py           # SQLAlchemy data models
├── routes.py           # API route definitions
├── seed.py             # Database seeding script
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Testing

Import the provided Postman collection into Postman to test all endpoints:

1. Open Postman
2. Select "Upload Files"
3. Navigate to the repository folder
4. Select `challenge-4-lateshow.postman_collection.json`
5. Run the collection tests

## Development Notes

- The database is automatically created when the application starts
- Cascade deletes are enabled for Episode and Guest models to maintain referential integrity
- Serialization rules limit recursion depth to prevent circular references
- All timestamps and dates are stored as strings
- The seed script should be run before first use to populate sample data

## Error Handling

The API implements comprehensive error handling:

- **400 Bad Request**: Invalid input data or validation errors
- **404 Not Found**: Requested resource does not exist
- **500 Internal Server Error**: Server-side errors are caught and reported

## Future Enhancements

- Add DELETE endpoints for removing episodes, guests, and appearances
- Add PATCH/PUT endpoints for updating existing records
- Implement authentication and authorization
- Add pagination for large datasets
- Add filtering and search capabilities
- Add logging and monitoring

## Author

Ronnie Gikondi

## License

This project is private and for educational purposes.


The API implements comprehensive error handling:

- **400 Bad Request**: Invalid input data or validation errors
- **404 Not Found**: Requested resource does not exist
- **500 Internal Server Error**: Server-side errors are caught and reported

## Future Enhancements

- Add DELETE endpoints for removing episodes, guests, and appearances
- Add PATCH/PUT endpoints for updating existing records
- Implement authentication and authorization
- Add pagination for large datasets
- Add filtering and search capabilities
- Add logging and monitoring

