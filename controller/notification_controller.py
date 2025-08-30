from flask import jsonify
from datetime import datetime
from models.notification_model import Notification
from flask_jwt_extended import get_jwt_identity

class NotificationController:

    def create_notification(self, data):
        try:
            # Vérifier que les champs obligatoires sont présents
            required_fields = ['id_utilisateur', 'id_post']
            for field in required_fields:
                if field not in data:
                    return jsonify({"message": f"Missing required field: '{field}'"}), 400

            # Créer la notification
            notif = Notification(
                id_utilisateur=data['id_utilisateur'],
                id_post=data['id_post'],   # <-- correspond bien au modèle
                date=data.get('date', datetime.now()),
                contentNot=data.get('contentNot')
            )
            notif.createNotification()

            return jsonify({"message": "Notification created successfully", "id": notif.id}), 201

        except Exception as e:
            return jsonify({"message": f"Error creating notification: {str(e)}"}), 500

    def get_notification(self, notification_id):
        notif = Notification.getNotification(notification_id)
        if notif:
            return jsonify({
                "id": notif.id,
                "id_utilisateur": notif.id_utilisateur,
                "id_post": notif.id_post,
                "date": notif.date,
                "contentNot": notif.contentNot
            }), 200
        return jsonify({"message": "Notification not found"}), 404

    def get_notifications_by_post(self, id_post, offset=0, limit=10):
        notifs = Notification.getNotificationByPostId(id_post, offset, limit)
        result = []
        for n in notifs:
            result.append({
                "id": n.id,
                "id_utilisateur": n.id_utilisateur,
                "id_post": n.id_post,
                "date": n.date,
                "contentNot": n.contentNot
            })
        return jsonify(result), 200

    def delete_notification(self, notification_id):
        notif = Notification.getNotification(notification_id)
        if notif:
            notif.deleteNot()
            return jsonify({"message": "Notification deleted successfully"}), 200
        return jsonify({"message": "Notification not found"}), 404
