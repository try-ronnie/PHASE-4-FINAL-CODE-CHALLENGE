from flask import Blueprint, request, jsonify
from database import db
from models import Episode, Guest, Appearance

api_bp = Blueprint('api', __name__)


@api_bp.route('/episodes', methods=['GET'])
def get_episodes():
    """
    Retrieve all episodes.
    
    Returns:
        JSON list of episodes with id, date, and number
    """
    episodes = Episode.query.all()
    return jsonify([{
        'id': ep.id,
        'date': ep.date,
        'number': ep.number
    } for ep in episodes])


@api_bp.route('/episodes/<int:id>', methods=['GET'])
def get_episode(id):
    """
    Retrieve a specific episode by ID with appearances.
    
    Args:
        id: Episode ID
        
    Returns:
        JSON object with episode details and appearances array
        If not found, returns error with 404 status code
    """
    episode = Episode.query.get(id)
    
    if not episode:
        return jsonify({'error': 'Episode not found'}), 404
    
    appearances_data = []
    for appearance in episode.appearances:
        appearances_data.append({
            'id': appearance.id,
            'rating': appearance.rating,
            'episode_id': appearance.episode_id,
            'guest_id': appearance.guest_id,
            'guest': {
                'id': appearance.guest.id,
                'name': appearance.guest.name,
                'occupation': appearance.guest.occupation
            }
        })
    
    return jsonify({
        'id': episode.id,
        'date': episode.date,
        'number': episode.number,
        'appearances': appearances_data
    })


@api_bp.route('/guests', methods=['GET'])
def get_guests():
    """
    Retrieve all guests.
    
    Returns:
        JSON list of guests with id, name, and occupation
    """
    guests = Guest.query.all()
    return jsonify([{
        'id': g.id,
        'name': g.name,
        'occupation': g.occupation
    } for g in guests])


@api_bp.route('/appearances', methods=['POST'])
def create_appearance():
    """
    Create a new appearance linking guest to episode.
    
    Request body:
        {
            "rating": 5,
            "episode_id": 1,
            "guest_id": 1
        }
    
    Returns:
        JSON object with appearance details if successful (201)
        JSON error object if validation fails (400)
        JSON error if episode or guest not found (404)
    """
    data = request.get_json()
    
    # Validate required fields
    if not data or 'rating' not in data or 'episode_id' not in data or 'guest_id' not in data:
        return jsonify({'errors': ['Missing required fields']}), 400
    
    # Validate rating
    rating = data.get('rating')
    if not isinstance(rating, int) or rating < 1 or rating > 5:
        return jsonify({'errors': ['Rating must be between 1 and 5']}), 400
    
    # Check if episode exists
    episode = Episode.query.get(data.get('episode_id'))
    if not episode:
        return jsonify({'errors': ['Episode not found']}), 404
    
    # Check if guest exists
    guest = Guest.query.get(data.get('guest_id'))
    if not guest:
        return jsonify({'errors': ['Guest not found']}), 404
    
    # Create appearance
    try:
        appearance = Appearance(
            rating=rating,
            episode_id=data.get('episode_id'),
            guest_id=data.get('guest_id')
        )
        db.session.add(appearance)
        db.session.commit()
        
        return jsonify({
            'id': appearance.id,
            'rating': appearance.rating,
            'episode_id': appearance.episode_id,
            'guest_id': appearance.guest_id,
            'episode': {
                'id': appearance.episode.id,
                'date': appearance.episode.date,
                'number': appearance.episode.number
            },
            'guest': {
                'id': appearance.guest.id,
                'name': appearance.guest.name,
                'occupation': appearance.guest.occupation
            }
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'errors': [str(e)]}), 400
