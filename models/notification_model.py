from config.database import db

class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    id_utilisateur = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    id_post = db.Column(db.Integer, db.ForeignKey('post.id'), nullable=False)
    date = db.Column(db.DateTime(), unique=False, nullable=False)
    contentNot = db.Column(db.String(300), unique=False, nullable=True)

    def __init__(self, id_utilisateur, id_post, date, contentNot):
        self.id_utilisateur = id_utilisateur
        self.id_post = id_post
        self.date = date
        self.contentNot = contentNot

    def serialize(self):
        return {
            "id": self.id,
            "id_utilisateur": self.id_utilisateur,
            "id_post": self.id_post,
            "date": self.date.isoformat() if self.date else None,
            "contentNot": self.contentNot
        }

    def createNotification(self):
        db.session.add(self)
        db.session.commit()
        return self

    @staticmethod
    def getNotificationByPostId(id_post, offset=0, limit=10):
        return Notification.query.filter_by(id_post=id_post).limit(limit).offset(offset)

    @staticmethod
    def getNotification(notification_id):
        return Notification.query.filter_by(id=notification_id).first()

    def deleteNot(self):
        db.session.delete(self)
        db.session.commit()
