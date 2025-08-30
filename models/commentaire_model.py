from config.database import db

class Commentaire(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    id_utilisateur = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    id_post = db.Column(db.Integer, db.ForeignKey('post.id'), nullable=False)
    content = db.Column(db.String(500), nullable=True)

    def __init__(self, id_utilisateur, id_post, content=None, imageUrl=None):
        self.id_utilisateur = id_utilisateur
        self.id_post = id_post
        self.content = content
        
        
    def createCommentaire(self):
        db.session.add(self)
        db.session.commit()
        return self

    @staticmethod
    def getCommentaireById(commentaire_id):
        return Commentaire.query.filter_by(id=commentaire_id).first()

    @staticmethod
    def getCommentaireByUserId(id_utilisateur, offset=0, limit=10):
        return Commentaire.query.filter_by(id_utilisateur=id_utilisateur).limit(limit).offset(offset)

    @staticmethod
    def getCommentaireByPostId(post_id, offset=0, limit=10):
        return Commentaire.query.filter_by(id_post=post_id).limit(limit).offset(offset)

    def serialize(self):
        return {
            "id": self.id,
            "id_utilisateur": self.id_utilisateur,
            "id_post": self.id_post,
            "content": self.content,
        }

    @staticmethod
    def countCommentairesByPostId(post_id):
        return Commentaire.query.filter_by(id_post=post_id).count()
