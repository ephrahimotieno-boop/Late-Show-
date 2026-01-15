from app import app, db
from models import Episode, Guest, Appearance
import csv
import os

def seed():
    with app.app_context():
        db.drop_all()
        db.create_all()

        # Seed Guests from CSV
        csv_path = os.path.join(os.path.dirname(__file__), 'guests.csv')
        
        with open(csv_path, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                guest = Guest(
                    name=row['name'],
                    occupation=row['occupation']
                )
                db.session.add(guest)
        
        db.session.commit()

        # Create sample episodes
        episodes_data = [
            {"date": "1/11/99", "number": 1},
            {"date": "1/12/99", "number": 2},
            {"date": "1/13/99", "number": 3},
        ]
        
        for ep_data in episodes_data:
            episode = Episode(**ep_data)
            db.session.add(episode)
        
        db.session.commit()

        # Create sample appearances
        appearances_data = [
            {"rating": 4, "episode_id": 1, "guest_id": 1},
            {"rating": 5, "episode_id": 1, "guest_id": 2},
            {"rating": 3, "episode_id": 2, "guest_id": 2},
            {"rating": 5, "episode_id": 2, "guest_id": 3},
        ]
        
        for app_data in appearances_data:
            appearance = Appearance(**app_data)
            db.session.add(appearance)
        
        db.session.commit()

        print("Database seeded successfully!")
        print(f"Created {Guest.query.count()} guests")
        print(f"Created {Episode.query.count()} episodes")
        print(f"Created {Appearance.query.count()} appearances")

if __name__ == "__main__":
    seed()

