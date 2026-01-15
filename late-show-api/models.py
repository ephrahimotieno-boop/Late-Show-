from flask_sqlalchemy import SQLAlchemy
from sqlalchemy_serializer import SerializerMixin

db = SQLAlchemy()

class Episode(db.Model, SerializerMixin):
    __tablename__ = 'episodes'

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String, nullable=False)
    number = db.Column(db.Integer, nullable=False)

    # Serialization rules - prevent deep recursion
    serialize_rules = ('-appearances.episode',)

    appearances = db.relationship('Appearance', backref='episode', cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Episode {self.number} - {self.date}>"


class Guest(db.Model, SerializerMixin):
    __tablename__ = 'guests'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    occupation = db.Column(db.String, nullable=False)

    serialize_rules = ('-appearances.guest',)

    appearances = db.relationship('Appearance', backref='guest', cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Guest {self.name} - {self.occupation}>"


class Appearance(db.Model, SerializerMixin):
    __tablename__ = 'appearances'

    id = db.Column(db.Integer, primary_key=True)
    rating = db.Column(db.Integer, nullable=False)
    episode_id = db.Column(db.Integer, db.ForeignKey('episodes.id'), nullable=False)
    guest_id = db.Column(db.Integer, db.ForeignKey('guests.id'), nullable=False)

    # Prevent recursion loop
    serialize_rules = ('-episode.appearances', '-guest.appearances',)

    def __repr__(self):
        return f"<Appearance Guest:{self.guest_id} Ep:{self.episode_id} Rating:{self.rating}>"

    @staticmethod
    def validate_rating(rating):
        if not isinstance(rating, int) or rating < 1 or rating > 5:
            raise ValueError("Rating must be an integer between 1 and 5 inclusive")

