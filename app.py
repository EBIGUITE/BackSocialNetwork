import os
from flask import Flask, request, jsonify, flash, url_for
from config.database import db, Config
from config.jwt import protected
from models.user_model import User
from models.notification_model import Notification
from controller.authentication_controller import AuthenticationController
from controller.post_controller import PostController
from controller.vote_controller import VoteController
from controller.commentaire_controller import CommentaireController
from controller.notification_controller import NotificationController
from werkzeug.utils import secure_filename
from flask import send_from_directory

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
import logging

from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity


logging.basicConfig(level=logging.INFO)
app = Flask(__name__)

auth_controller = AuthenticationController()
post_controller = PostController()
vote_controller = VoteController()
commentaire_controller = CommentaireController()
notification_controller = NotificationController()

UPLOAD_FOLDER = 'uploads/'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# configure the app with the database configuration
app.config.from_object(Config)

db.init_app(app)

# Initialiser JWT
jwt = JWTManager(app)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/uploads/<path:filename>', methods=['GET'])
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/uploads', methods=['POST'])
def upload_file():
    if request.method == 'POST':
        # check if the post request has the file part
        print( request.files)
        if 'file' not in request.files:
            flash('No file part')
            return {'message': 'No file part in the request'}, 400
        file = request.files['file']
        # If the user does not select a file, the browser submits an
        # empty file without a filename.
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            return {"imageUrl": url_for('download_file', filename=filename)}, 200

    return {"message":"File not allowed"},400

@app.post('/register')
def register_user():
    data = request.get_json()
    return auth_controller.register_user(data=data)


@app.post('/login')
def login_user():
    return auth_controller.login_user()


@app.post('/logout')
def logout_user():
    return

@app.get('/user/<userId>')
@protected
def get_user( tokenUser,userId):
    #user_id= get_jwt_identity()
    user_id = tokenUser.id
    if userId is not None:
        user_id = userId
    return auth_controller.getUser(user_id=user_id)

@app.get('/users')
def get_all_users():
    users = User.query.all()
    return {"users": [user.serialize() for user in users]}

@app.put('/user/<int:user_id>')
@protected
def update_user(tokenUser,user_id):
    data = request.get_json()
    print(data)
    #current_user_id = user_id  # pour que l'utilisateur modifie uniquement son profil
    current_user_id = tokenUser.id
    return auth_controller.update_user(user_id, data, current_user_id)

    auth_controller.logout_user()

    #Post

@app.post('/posts')
@protected
def create_post(tokenUser):
    data = request.get_json()
    return post_controller.create_post(data, tokenUser)

@app.get('/posts/<int:post_id>')
def get_post(post_id):
    return post_controller.get_post_by_id(post_id)

@app.get('/posts')
def get_posts():
    limit = int(request.args.get('limit', 10))
    offset = int(request.args.get('offset', 0))
    return post_controller.get_posts(limit=limit, offset=offset)

    #Vote

@app.post('/vote')
@protected
def create_vote(tokenUser):
    data = request.get_json()
    return vote_controller.create_vote(data, tokenUser)

@app.get('/vote/<int:post_id>')
def get_votes(post_id):
    return vote_controller.get_votes(post_id)


# --- COMMENTAIRES ---
@app.post('/commentaires')
@protected
def create_commentaire(tokenUser):
    data = request.get_json()
    return commentaire_controller.create_commentaire(data, tokenUser)

@app.get('/commentaires/<int:commentaire_id>')
@protected
def get_commentaire(tokenUser,commentaire_id):
    return commentaire_controller.get_commentaire_by_id(commentaire_id)

@app.get('/commentaires/user/<int:user_id>')
@protected
def get_commentaires_by_user(tokenUser,user_id):
    limit = int(request.args.get('limit', 10))
    offset = int(request.args.get('offset', 0))
    return commentaire_controller.get_commentaires_by_user(user_id, limit, offset)

@app.get('/commentaires/post/<int:post_id>')
@protected
def get_commentaires_by_post(tokenUser,post_id):
    limit = int(request.args.get('limit', 10))
    offset = int(request.args.get('offset', 0))
    return commentaire_controller.get_commentaires_by_post(post_id, limit, offset)



#Notification

@app.post('/notifications')
@protected
def create_notification(tokenUser):
    data = request.get_json()
    return notification_controller.create_notification(data, tokenUser)

@app.get('/notifications/post/<int:id_post>')
@protected
def get_notifications_by_post( tokenUser,id_post):
    limit = int(request.args.get('limit', 10))
    offset = int(request.args.get('offset', 0))
    
    # Exécuter la requête avec .all()
    notifications = Notification.getNotificationByPostId(id_post, offset, limit).all()
    
    # Sérialiser les résultats
    return jsonify([notif.serialize() for notif in notifications])


@app.get('/notifications/<int:notification_id>')
@protected
def get_notification(tokenUser,notification_id):
    return notification_controller.get_notification(notification_id)

@app.delete('/notifications/<int:notification_id>')
@protected
def delete_notification( tokenUser,notification_id):
    return notification_controller.delete_notification(notification_id)



if __name__ == '__main__':
    with app.app_context():
        try:
            # Explicitly test connection
            with db.engine.connect() as connection:
                result = connection.execute(text("SELECT 1"))
                test_value = result.scalar()  # Get the value while connection is still open
                print("Database connection successful:", test_value)
                logging.info(
                    "✅ Database connection successful: %s", test_value)
        except Exception as e:
            logging.error("❌ Database connection failed: %s", e)
            raise

        # Now create tables if connection is fine
        #db.drop_all()
        db.create_all()
    #app.run(debug=True)
    app.run(debug=True, host="0.0.0.0", port=5000)