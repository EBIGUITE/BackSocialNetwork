from models.user_model import User
from flask import request ,jsonify
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    jwt_required,
    get_jwt_identity
)



class AuthenticationController():
    def register_user(self, data):
        if not data:
            return "<p>No data provided for registration!</p>", 400
        if "name" not in data or "password" not in data:
            return "<p>Name and password are required!</p>", 400
        name = data.get('name')
        password = data.get('password')
        email = data.get('email')
        bio = data.get('bio')
        pays = data.get('pays')
        ville = data.get('ville')
        region = data.get('region')
        ecole = data.get('ecole')
        universite = data.get('universite')
        poste = data.get('poste')
        profilePicture = data.get('profilePicture')
        couverturePicture = data.get('couverturePicture')
        user = User(name=name, email=email, password=password, bio=bio, pays=pays, ville=ville, region=region, ecole=ecole, universite=universite, poste=poste, profilePicture=profilePicture, couverturePicture=couverturePicture)
        print(f"Registering user: {user}")
         # Vérifier si l’utilisateur existe déjà
        try:
            user.saveUser()
            new_user = User.getUserByEmail(email)
            access_token = create_access_token(identity=str(new_user.id))
            refresh_token = create_refresh_token(identity=str(new_user.id))
            return jsonify({
                "message": "Login successful!",
                "access_token": access_token,
                "refresh_token": refresh_token,
                "user": new_user.serialize()
                
            }), 200
        except Exception as e:
            return jsonify(f"<p>Error saving user: {e}</p>"), 500

        return jsonify(f"Registering user: {name} with password: {password}"), 201

    @jwt_required()
    def getUser(self, user_id):
        """Exemple de protection avec le token d’accès"""
        current_user_id = get_jwt_identity()
        user = User.getUserById(user_id)
        if not user:
            return jsonify({"message": "User not found!"}), 404
        
        return jsonify(user.serialize()), 200

    #def getUser(self, email):
     #   user = User.getUserByEmail(email)
     #   if user:
      #      return f"User found: {user.name}, {user.email}", 200
       # return "<p>User not found!</p>", 404
    @staticmethod
    def getUserByEmail(email,user_id):
        tokenUser=User.getUserById(user_id)
        if not tokenUser:
            return jsonify ({"message": "unauthorised!"}) , 401
        user = User.getUserByEmail(email)
        if not user:
            return jsonify ({"message": "User not found!"}) , 404

    # On renvoie tous les champs grâce à serialize()
        return jsonify (user.serialize()), 200


    #def login_user(self):
        #return "<p>User logged in successfully!</p>"

    def login_user(self):
        data = request.get_json()  # Récupère le JSON envoyé par le client
        if not data:
            return {"message": "No data provided!"}, 400

        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return {"message": "Email and password are required!"}, 400

        # Vérifier si l’utilisateur existe
        user = User.getUserByEmail(email)
        if not user or user.password != password:  
            return {"message": "Invalid email or password!"}, 401

        # Créer un token JWT
        access_token = create_access_token(identity=str(user.id))
        refresh_token = create_refresh_token(identity=str(user.id))
        return {
            "message": "Login successful!",
            "access_token": access_token,
            "refresh_token": refresh_token,
            "user": user.serialize()
            
        }, 200

    @jwt_required(refresh=True)
    def refresh_token(self):
        """Renouveler le token d’accès"""
        user_id = get_jwt_identity()
        new_access_token = create_access_token(identity=user_id)
        return {"access_token": new_access_token}, 200
    

    def logout_user(self):
        return "<p>User logged out successfully!</p>"

    def update_user(self, user_id, data, current_user_id):
        if user_id != current_user_id:
            return {"message": "Vous ne pouvez modifier que votre propre profil."}, 403

        allowed_fields = [
            "name", "bio", "pays", "ville", "region",
            "ecole", "universite", "poste", "profilePicture", "couverturePicture"
        ]

        filtered_data = {key: value for key, value in data.items() if key in allowed_fields}
        print(f"Filtered data for update: {filtered_data}")

        user = User.editUser(user_id, **filtered_data)
        if user:
            return user.serialize(), 200
        return {"message": "Utilisateur non trouvé !"}, 404

