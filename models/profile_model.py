from config.database import db



class Profile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    id_utilisateur= db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    bio = db.Column(db.String(300), unique=False, nullable=True)
    pays = db.Column(db.String(100), unique=False, nullable=True)
    ville = db.Column(db.String(100), unique=False, nullable=True)
    region = db.Column(db.String(100), unique=False, nullable=True)
    ecole = db.Column(db.String(100), unique=False, nullable=True)
    universite = db.Column(db.String(100), unique=False, nullable=True)
    poste = db.Column(db.String(100), unique=False, nullable=True)
    profilePicture = db.Column(db.String(250), unique=False, nullable=True)
    couverturePicture = db.Column(db.String(250), unique=False, nullable=True)
    name = db.Column(db.String(100), unique=False, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    # school_id = db.Column(db.Integer, db.ForeignKey('school.id'), nullable=True)

    # repr method represents how one object of this datatable
    # will look like
    #def __repr__(self):
        #return f"Name : {self.name}, Email: {self.email}"

    def __init__(self, id_utilisateur, bio=None, pays=None, ville=None, region=None, ecole=None, universite=None, poste=None, profilePicture=None, couverturePicture=None, name=None, email=None, password=None):
        self.id_utilisateur=id_utilisateur
        self.bio = bio
        self.pays = pays
        self.ville = ville
        self.region = region
        self.ecole = ecole
        self.universite = universite
        self.poste = poste
        self.profilePicture = profilePicture
        self.couverturePicture = couverturePicture
        self.name=name
        self.email=email
        self.password=password

    def createProfile(self):
        db.session.add(self)
        db.session.commit()
        return self

    @staticmethod
    def getProfile(profile_id):
        return Profile.query.filter_by(id=profile_id).first()

    @staticmethod
    def editProfile(profile_id, **kwargs):
        profile=Profile.query.filter_by(id=profile_id).first()
        if profile:
            for key, value in kwargs.items():
                if hasattr(profile, key) and value is not None:
                    setattr(profile, key, value)
            db.session.commit()
            return profile
        return None

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def saveUser(self):
        db.session.add(self)
        db.session.commit()
        return self