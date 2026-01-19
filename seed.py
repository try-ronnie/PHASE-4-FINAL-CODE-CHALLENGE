from app import create_app, db
from models import Episode, Guest, Appearance

def seed_database():
    """
    Seed the database with initial sample data.
    Clears existing data and populates with episodes, guests, and appearances.
    """
    app = create_app()
    
    with app.app_context():
        # Clear existing data
        db.session.query(Appearance).delete()
        db.session.query(Episode).delete()
        db.session.query(Guest).delete()
        
        # Create sample episodes
        episodes = [
            Episode(id=1, date='1/11/99', number=1),
            Episode(id=2, date='1/12/99', number=2),
            Episode(id=3, date='1/13/99', number=3),
            Episode(id=4, date='1/14/99', number=4),
            Episode(id=5, date='1/15/99', number=5),
        ]
        
        # Create sample guests
        guests = [
            Guest(id=1, name='Michael J. Fox', occupation='actor'),
            Guest(id=2, name='Sandra Bernhard', occupation='Comedian'),
            Guest(id=3, name='Tracey Ullman', occupation='television actress'),
            Guest(id=4, name='Demi Moore', occupation='actress'),
            Guest(id=5, name='Cher', occupation='singer'),
        ]
        
        # Create sample appearances
        appearances = [
            Appearance(id=1, rating=4, episode_id=1, guest_id=1),
            Appearance(id=2, rating=5, episode_id=1, guest_id=2),
            Appearance(id=3, rating=3, episode_id=2, guest_id=3),
            Appearance(id=4, rating=5, episode_id=2, guest_id=1),
            Appearance(id=5, rating=4, episode_id=3, guest_id=4),
            Appearance(id=6, rating=5, episode_id=3, guest_id=5),
            Appearance(id=7, rating=2, episode_id=4, guest_id=2),
            Appearance(id=8, rating=4, episode_id=4, guest_id=3),
            Appearance(id=9, rating=5, episode_id=5, guest_id=1),
            Appearance(id=10, rating=3, episode_id=5, guest_id=4),
        ]
        
        # Add all to session
        db.session.add_all(episodes)
        db.session.add_all(guests)
        db.session.add_all(appearances)
        
        # Commit to database
        db.session.commit()
        print('Database seeded successfully with sample data!')

if __name__ == '__main__':
    seed_database()
