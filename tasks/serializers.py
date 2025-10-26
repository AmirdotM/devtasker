from rest_framework import serializers
from .models import Task
from accounts.models import User

class TaskSerializer(serializers.ModelSerializer):
    """
    Converts Task models to JSON for APIs.
    Why? Serializers handle data validation and transformation.
    """
    owner = serializers.ReadOnlyField(source='owner.username')  # Show username, not ID

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'due_date', 'is_completed', 'owner']