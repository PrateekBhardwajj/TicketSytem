from rest_framework import serializers
from .models import Ticket, Comment
from accounts.models import User
from accounts.serializers import UserSerializer  # optional for nested user info

class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ["id", "author", "content", "created_at"]


class TicketSerializer(serializers.ModelSerializer):
    created_by = UserSerializer(read_only=True)
    assigned_to = UserSerializer(read_only=True)  # output only
    assigned_to_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role='agent'),
        source='assigned_to',  # updates assigned_to field in the model
        write_only=True,
        required=False
    )
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Ticket
        fields = [
            "id", "created_by", "assigned_to", "assigned_to_id",
            "title", "description", "priority", "status",
            "created_at", "updated_at", "comments"
        ]
