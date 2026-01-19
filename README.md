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
