from models.vote_model import Vote
from config.database import db

class VoteController:

    def create_vote(self, data, tokenUser):
        """
        data = {
            "id_post": 2,
            "vote": 1  # 1 pour upvote, 0 pour downvote
        }
        """
        try:
            id_post = data.get('id_post')
            vote_value = data.get('vote')

            # Validation
            if id_post is None or vote_value not in [0, 1]:
                return {"message": "Invalid data"}, 400

            # Vérifier si l'utilisateur a déjà voté sur ce post
            existing_vote = Vote.query.filter_by(id_utilisateur=tokenUser.id, id_post=id_post).first()

            if existing_vote:
                # Mettre à jour le vote existant
                existing_vote.vote = vote_value
                db.session.commit()
                return {"message": "Vote updated", "vote": {"id_post": id_post, "value": vote_value}}, 200

            # Sinon créer un nouveau vote
            vote = Vote(id_utilisateur=tokenUser.id, id_post=id_post, vote=vote_value)
            db.session.add(vote)
            db.session.commit()
            return {"message": "Vote added", "vote": {"id_post": id_post, "value": vote_value}}, 201

        except Exception as e:
            return {"message": f"Error saving vote: {e}"}, 500

    def get_votes(self, post_id):
        try:
            upvotes = Vote.query.filter_by(id_post=post_id, vote=1).count()
            downvotes = Vote.query.filter_by(id_post=post_id, vote=0).count()
            return {
                "post_id": post_id,
                "upvotes": upvotes,
                "downvotes": downvotes
            }, 200
        except Exception as e:
            return {"message": f"Error fetching votes: {e}"}, 500
