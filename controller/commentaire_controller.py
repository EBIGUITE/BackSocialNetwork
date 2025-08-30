from models.commentaire_model import Commentaire
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity


class CommentaireController:


    @jwt_required()
    def create_commentaire(self, data):
        try:
             # Récupérer l'utilisateur connecté depuis le token
            user_id = get_jwt_identity()
            commentaire = Commentaire(
                id_utilisateur=data.get("id_utilisateur"),
                id_post=data.get("id_post"),
                content=data.get("content"),
               
            )
            commentaire.createCommentaire()
            return jsonify({"message": "✅ Commentaire ajouté avec succès", "commentaire": commentaire.serialize()}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @jwt_required()
    def get_commentaire_by_id(self, commentaire_id):
        commentaire = Commentaire.getCommentaireById(commentaire_id)
        if commentaire:
            return jsonify(commentaire.serialize()), 200
        return jsonify({"error": "❌ Commentaire non trouvé"}), 404


    @jwt_required()
    def get_commentaires_by_user(self, id_utilisateur, limit=10, offset=0):
        commentaires = Commentaire.getCommentaireByUserId(id_utilisateur, offset=offset, limit=limit)
        return jsonify([commentaire.serialize() for commentaire in commentaires]), 200

    @jwt_required()
    def get_commentaires_by_post(self, id_post, limit=10, offset=0):
        commentaires = Commentaire.getCommentaireByPostId(id_post, offset=offset, limit=limit)
        return jsonify([commentaire.serialize() for commentaire in commentaires]), 200
    

