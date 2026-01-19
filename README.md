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
- **Relationships**: Has many `Episode`s through `Appearance`

### Appearance
- `id` (Integer): Primary key
- `rating` (Integer): Guest appearance rating (1-5)
- `episode_id` (Foreign Key): Reference to Episode
- `guest_id` (Foreign Key): Reference to Guest
- **Relationships**: Belongs to `Episode` and `Guest`
- **Validation**: Rating must be between 1 and 5 (inclusive)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd lateshow-firstname-lastname
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the database:
```bash
python seed.py
```

## Running the Application

Start the Flask development server:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### GET /episodes
Returns a list of all episodes.

**Response:**
```json
[
  {
    "id": 1,
    "date": "1/11/99",
    "number": 1
  },
  {
    "id": 2,
    "date": "1/12/99",
    "number": 2
  }
]
```

### GET /episodes/:id
Returns a specific episode with all associated guest appearances.

**Response (Success - 200):**
```json
{
  "id": 1,
  "date": "1/11/99",
  "number": 1,
  "appearances": [
    {
      "episode_id": 1,
      "guest": {
        "id": 1,
        "name": "Michael J. Fox",
        "occupation": "actor"
      },
      "guest_id": 1,
      "id": 1,
      "rating": 4
    }
  ]
}
```

**Response (Not Found - 404):**
```json
{
  "error": "Episode not found"
}
```

### GET /guests
Returns a list of all guests.

**Response:**
```json
[
  {
    "id": 1,
    "name": "Michael J. Fox",
    "occupation": "actor"
  },
  {
    "id": 2,
    "name": "Sandra Bernhard",
    "occupation": "Comedian"
  }
]
```

### POST /appearances
Creates a new appearance for a guest on an episode.

**Request Body:**
```json
{
  "rating": 5,
  "episode_id": 1,
  "guest_id": 3
}
```

**Response (Created - 201):**
```json
{
  "id": 162,
  "rating": 5,
  "guest_id": 3,
  "episode_id": 2,
  "episode": {
    "date": "1/12/99",
    "id": 2,
    "number": 2
  },
  "guest": {
    "id": 3,
    "name": "Tracey Ullman",
    "occupation": "television actress"
  }
}
```

**Response (Validation Error - 400):**
```json
{
  "errors": ["Rating must be between 1 and 5"]
}
```

## Technology Stack

- **Framework**: Flask 2.3.2
- **Database**: SQLite with SQLAlchemy ORM
- **Migration Tool**: Flask-Migrate 4.0.4
- **Serialization**: sqlalchemy-serializer 1.4.1

## Project Structure

```
lateshow-firstname-lastname/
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

