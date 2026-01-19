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
