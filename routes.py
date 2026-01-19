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
