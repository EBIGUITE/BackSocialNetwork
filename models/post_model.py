from config.database import db
from datetime import datetime


class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    id_utilisateur= db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    datePoste = db.Column(db.DateTime(), unique=False, nullable=False)
    image = db.Column(db.String(250), unique=False, nullable=True)
    texte = db.Column(db.String(500), unique=False, nullable=True)
    votes=db.relationship('Vote', backref='post', lazy=True)
    commentaires=db.relationship('Commentaire', backref='post', lazy=True)
    
    #poste = db.Column(db.String(100), unique=False, nullable=True)
    
    # school_id = db.Column(db.Integer, db.ForeignKey('school.id'), nullable=True)

    # repr method represents how one object of this datatable
    # will look like
    #def __repr__(self):
        #return f"Name : {self.name}, Email: {self.email}"

    def __init__(self, id_utilisateur,datePoste=datetime.now(), image=None, texte=None):
        self.id_utilisateur=id_utilisateur
        self.image = image
        self.texte = texte
        self.datePoste = datePoste
    
    @property
    def vote_count(self):
        return len(self.votes)   

    @property
    def comment_count(self):
        return len(self.commentaires)

    def serialize(self):
        return {
            "id": self.id,
            "id_utilisateur": self.id_utilisateur,
            "image": self.image,
            "texte": self.texte,
            "datePoste": self.datePoste.isoformat(),
            "vote_count": len(self.votes),
            "comment_count": len(self.commentaires),
        }
        
        

    def createPost(self):
        db.session.add(self)
        db.session.commit()
        return self

    @staticmethod
    def getPostById(post_id):
        return Post.query.filter_by(id=post_id).first()

    @staticmethod
    def getPost(limit=10, offset=0):
        return Post.query.order_by(Post.datePoste.desc()).limit(limit).offset(offset)