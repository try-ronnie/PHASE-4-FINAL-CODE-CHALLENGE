from database import db
from sqlalchemy_serializer import SerializerMixin

class Episode(db.Model, SerializerMixin):
    """
    Episode model representing a late-night TV show episode.
    
    Attributes:
        id: Primary key
        date: Episode air date
        number: Episode number in sequence
    """
    __tablename__ = 'episodes'
    
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String(50), nullable=False)
    number = db.Column(db.Integer, nullable=False)
    
    # Relationships
    appearances = db.relationship('Appearance', backref='episode', cascade='all, delete-orphan')
    
    # Serialization rules to prevent circular references
    serialize_rules = ('-appearances.episode',)
    
    def __repr__(self):
        return f'<Episode {self.number}>'


class Guest(db.Model, SerializerMixin):
    """
    Guest model representing a television guest or celebrity.
    
    Attributes:
        id: Primary key
        name: Guest's full name
        occupation: Guest's profession or occupation
    """
    __tablename__ = 'guests'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    occupation = db.Column(db.String(100), nullable=False)
    
    # Relationships
    appearances = db.relationship('Appearance', backref='guest', cascade='all, delete-orphan')
    
    # Serialization rules to prevent circular references
    serialize_rules = ('-appearances.guest',)
    
    def __repr__(self):
        return f'<Guest {self.name}>'


class Appearance(db.Model, SerializerMixin):
    """
    Appearance model representing a guest's appearance on an episode.
    
    Attributes:
        id: Primary key
        rating: Guest appearance rating (1-5)
        episode_id: Foreign key to Episode
        guest_id: Foreign key to Guest
    
    Validations:
        - rating must be between 1 and 5 (inclusive)
    """
    __tablename__ = 'appearances'
    
    id = db.Column(db.Integer, primary_key=True)
    rating = db.Column(db.Integer, nullable=False)
    episode_id = db.Column(db.Integer, db.ForeignKey('episodes.id'), nullable=False)
    guest_id = db.Column(db.Integer, db.ForeignKey('guests.id'), nullable=False)
    
    # Serialization rules to prevent circular references
    serialize_rules = ('-episode.appearances', '-guest.appearances')
    
    def __repr__(self):
        return f'<Appearance {self.id}>'
