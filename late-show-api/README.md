# Late Show API

A Flask REST API for managing guests, episodes, and appearances on a late show talk show.

## Project Structure

```
late-show-api/
├── app.py              # Main Flask application with API endpoints
├── models.py           # SQLAlchemy database models
├── seed.py             # Database seeding script using CSV
├── config.py           # Application configuration
├── migrations/         # Flask-Migrate migrations
├── instance/           # SQLite database storage
├── guests.csv          # Guest data for seeding
├── README.md           # This file
└── requirements.txt    # Python dependencies
```

## Setup

1. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Initialize database and seed:
   ```bash
   python seed.py
   ```

4. Run the application:
   ```bash
   python app.py
   ```

The API will be available at `http://localhost:5555`

## API Endpoints

### Episodes

#### GET /episodes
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

#### GET /episodes/:id
Returns details of a specific episode including all appearances with guest information.

**Response (200 OK):**
```json
{
  "id": 1,
  "date": "1/11/99",
  "number": 1,
  "appearances": [
    {
      "id": 1,
      "episode_id": 1,
      "guest_id": 1,
      "rating": 4,
      "guest": {
        "id": 1,
        "name": "Michael J. Fox",
        "occupation": "actor"
      }
    }
  ]
}
```

**Response (404 Not Found):**
```json
{
  "error": "Episode not found"
}
```

#### DELETE /episodes/:id
Deletes a specific episode and all associated appearances.

**Response (204 No Content):** Empty body

**Response (404 Not Found):**
```json
{
  "error": "Episode not found"
}
```

### Guests

#### GET /guests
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

### Appearances

#### POST /appearances
Creates a new appearance (guest appearance on an episode).

**Request Body:**
```json
{
  "rating": 5,
  "episode_id": 1,
  "guest_id": 1
}
```

**Validation:**
- `rating`: Required, integer between 1 and 5 (inclusive)
- `episode_id`: Required, must correspond to an existing episode
- `guest_id`: Required, must correspond to an existing guest

**Response (201 Created):**
```json
{
  "id": 5,
  "rating": 5,
  "guest_id": 1,
  "episode_id": 1,
  "episode": {
    "id": 1,
    "date": "1/11/99",
    "number": 1
  },
  "guest": {
    "id": 1,
    "name": "Michael J. Fox",
    "occupation": "actor"
  }
}
```

**Response (400 Bad Request) - Validation Errors:**
```json
{
  "errors": ["Rating must be an integer between 1 and 5 inclusive"]
}
```

**Response (404 Not Found) - Invalid References:**
```json
{
  "errors": ["Episode or Guest not found"]
}
```

## Models

### Episode
- `id`: Integer, primary key
- `date`: String, episode air date (format: M/D/YY)
- `number`: Integer, episode number
- `appearances`: Relationship to Appearance model (cascade delete)

### Guest
- `id`: Integer, primary key
- `name`: String, guest name
- `occupation`: String, guest occupation
- `appearances`: Relationship to Appearance model (cascade delete)

### Appearance
- `id`: Integer, primary key
- `rating`: Integer, appearance rating (1-5)
- `episode_id`: Integer, foreign key to Episode
- `guest_id`: Integer, foreign key to Guest
- Relationships to Episode and Guest with cascade delete

## Testing with Postman

1. Import the Postman collection (`challenge-4-lateshow.postman_collection.json`)
2. Make sure the server is running (`python app.py`)
3. Test the following endpoints:
   - `GET /episodes` - List all episodes
   - `GET /episodes/1` - Get episode details
   - `DELETE /episodes/1` - Delete an episode
   - `GET /guests` - List all guests
   - `POST /appearances` - Create a new appearance

## Dependencies

- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- python-dotenv

