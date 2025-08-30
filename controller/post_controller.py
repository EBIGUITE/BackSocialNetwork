from models.post_model import Post
from datetime import datetime
from flask_jwt_extended import get_jwt_identity

class PostController:
    def create_post(self, data, tokenUser):
        id_utilisateur = data.get('id_utilisateur')
        texte = data.get('texte')
        image = data.get('image')
        datePoste = datetime.now()  # on utilise la date actuelle si non fournie

        if not id_utilisateur :
            return {"message": "id_utilisateur et texte sont obligatoires"}, 400

        post = Post(id_utilisateur=id_utilisateur, datePoste=datePoste, texte=texte, image=image)
        try:
            post.createPost()
        except Exception as e:
            return {"message": f"Erreur lors de la création du post: {e}"}, 500

        return post.serialize(), 201

    def get_post_by_id(self, post_id):
        post = Post.getPostById(post_id)
        if post:
            return post.serialize(), 200
        return {"message": "Post non trouvé"}, 404

    def get_posts(self, limit=10, offset=0):
        posts = Post.getPost(limit=limit, offset=offset)
        return [post.serialize() for post in posts], 200
