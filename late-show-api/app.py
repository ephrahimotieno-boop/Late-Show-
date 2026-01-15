from flask import Flask, request, jsonify, make_response
from flask_migrate import Migrate

from models import db, Episode, Guest, Appearance
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
migrate = Migrate(app, db)

@app.route('/episodes', methods=['GET'])
def get_episodes():
    episodes = Episode.query.all()
    return jsonify([{
        "id": ep.id,
        "date": ep.date,
        "number": ep.number
    } for ep in episodes]), 200


@app.route('/episodes/<int:id>', methods=['GET'])
def get_episode(id):
    episode = Episode.query.filter_by(id=id).first()
    
    if not episode:
        return jsonify({"error": "Episode not found"}), 404

    # Build response with properly formatted nested guest data
    response = {
        "id": episode.id,
        "date": episode.date,
        "number": episode.number,
        "appearances": []
    }
    
    for appearance in episode.appearances:
        appearance_data = {
            "id": appearance.id,
            "episode_id": appearance.episode_id,
            "guest_id": appearance.guest_id,
            "rating": appearance.rating,
            "guest": {
                "id": appearance.guest.id,
                "name": appearance.guest.name,
                "occupation": appearance.guest.occupation
            }
        }
        response["appearances"].append(appearance_data)
    
    return jsonify(response), 200


@app.route('/episodes/<int:id>', methods=['DELETE'])
def delete_episode(id):
    episode = Episode.query.filter_by(id=id).first()
    
    if not episode:
        return jsonify({"error": "Episode not found"}), 404
    
    db.session.delete(episode)
    db.session.commit()
    
    return jsonify({}), 204


@app.route('/guests', methods=['GET'])
def get_guests():
    guests = Guest.query.all()
    return jsonify([{
        "id": g.id,
        "name": g.name,
        "occupation": g.occupation
    } for g in guests]), 200


@app.route('/appearances', methods=['POST'])
def create_appearance():
    try:
        data = request.get_json()

        rating = data.get('rating')
        episode_id = data.get('episode_id')
        guest_id = data.get('guest_id')

        # Basic existence check
        episode = Episode.query.get(episode_id)
        guest = Guest.query.get(guest_id)

        if not episode or not guest:
            return jsonify({"errors": ["Episode or Guest not found"]}), 404

        # Validation
        Appearance.validate_rating(rating)

        new_appearance = Appearance(
            rating=rating,
            episode_id=episode_id,
            guest_id=guest_id
        )

        db.session.add(new_appearance)
        db.session.commit()

        # Return full nested response as requested
        return jsonify(new_appearance.to_dict(
            only=('id', 'rating', 'guest_id', 'episode_id', 'episode', 'guest')
        )), 201

    except ValueError as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"errors": ["An unexpected error occurred"]}), 500


if __name__ == '__main__':
    app.run(port=5555, debug=True)

