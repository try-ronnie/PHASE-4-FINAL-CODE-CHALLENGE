# Late Show API

A Flask REST API for managing TV show episodes, guests, and their appearances.

## Overview

This API provides endpoints to manage episodes of a late-night television show, including guests and their appearances with ratings. The application uses SQLAlchemy ORM for database operations and implements proper data validation and error handling.

## Features

- **Episode Management**: List and retrieve episode details with associated guest appearances
- **Guest Management**: View all guest information
- **Appearance Management**: Create and track guest appearances on episodes with ratings
- **Data Validation**: Ensures appearance ratings are within valid range (1-5)
- **Cascade Deletes**: Deleting an episode or guest automatically removes associated appearances
