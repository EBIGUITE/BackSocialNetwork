from config.database import db

class Vote(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    id_utilisateur = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    id_post = db.Column(db.Integer, db.ForeignKey('post.id'), nullable=False)
    vote = db.Column(db.Integer, nullable=False)  # 1 = upvote, 0 = downvote

    # Pour éviter les doublons (un utilisateur = un vote par post)
    __table_args__ = (db.UniqueConstraint('id_utilisateur', 'id_post', name='unique_user_post_vote'),)

    def __init__(self, id_utilisateur, id_post, vote):
        self.id_utilisateur = id_utilisateur
        self.id_post = id_post
        self.vote = vote

    def createVote(self):
        db.session.add(self)
        db.session.commit()
        return self

    @staticmethod
    def getUpvote(post_id):
        return Vote.query.filter_by(id_post=post_id, vote=1).count()

    @staticmethod
    def getDownvote(post_id):
        return Vote.query.filter_by(id_post=post_id, vote=0).count()

    @staticmethod
    def getUserVote(id_utilisateur, id_post):
        return Vote.query.filter_by(id_utilisateur=id_utilisateur, id_post=id_post).first()

    @staticmethod
    def countVotesByPostId(post_id):
        return Vote.query.filter_by(id_post=post_id).count()