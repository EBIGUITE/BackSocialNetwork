from config.database import db


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    #school_id = db.Column(db.Integer, db.ForeignKey('school.id'), nullable=True)
    name = db.Column(db.String(100), unique=False, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    bio = db.Column(db.String(300), unique=False, nullable=True)
    pays = db.Column(db.String(100), unique=False, nullable=True)
    ville = db.Column(db.String(100), unique=False, nullable=True)
    region = db.Column(db.String(100), unique=False, nullable=True)
    ecole = db.Column(db.String(100), unique=False, nullable=True)
    universite = db.Column(db.String(100), unique=False, nullable=True)
    poste = db.Column(db.String(100), unique=False, nullable=True)
    profilePicture = db.Column(db.String(250), unique=False, nullable=True)
    couverturePicture = db.Column(db.String(250), unique=False, nullable=True)
    

    # repr method represents how one object of this datatable
    # will look like
    def __repr__(self):
        return f"Name : {self.name}, Email: {self.email}"

    def __init__(self, name, email, password, school_id=None, bio=None, pays=None, ville=None, region=None, ecole=None, universite=None, poste=None, profilePicture=None, couverturePicture=None):
        self.name = name
        self.email = email
        self.password = password
        self.school_id=school_id
        self.bio = bio
        self.pays = pays
        self.ville = ville
        self.region = region
        self.ecole = ecole
        self.universite = universite
        self.poste = poste
        self.profilePicture = profilePicture
        self.couverturePicture = couverturePicture

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "bio": self.bio,
            "pays": self.pays,
            "ville": self.ville,
            "region": self.region,
            "ecole": self.ecole,
            "universite": self.universite,
            "poste": self.poste,
            "profilePicture": self.profilePicture,
            "couverturePicture": self.couverturePicture
        }


    def saveUser(self):
        db.session.add(self)
        db.session.commit()
        return self

    @staticmethod
    def getUserById(user_id):
        return User.query.filter_by(id=user_id).first()

    @staticmethod
    def getUserByEmail(email):
        return User.query.filter_by(email=email).first()

    @staticmethod
    def editUser(user_id, **kwargs):
        user=User.query.filter_by(id=user_id).first()
        if user:
            for key, value in kwargs.items():
                if hasattr(user, key) and value is not None:
                    setattr(user, key, value)
            db.session.commit()
            return user
        return None

    def delete(self):
        db.session.delete(self)
        db.session.commit()