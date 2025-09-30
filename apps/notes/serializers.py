from rest_framework import serializers
from .models import Note


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = "__all__"
        read_only_fields = ["created_at", "updated_at", "created_by", "updated_by"]

    def create(self, validated_data):
        # We assume the `created_by` field is a ForeignKey to the User model.
        # This will automatically set the user when a new note is created.
        if "request" in self.context and self.context["request"].user.is_authenticated:
            validated_data["created_by"] = self.context["request"].user

        return super().create(validated_data)

    def update(self, instance, validated_data):
        # We assume the `updated_by` field is a ForeignKey to the User model.
        # This will automatically set the user when a note is updated.
        if "request" in self.context and self.context["request"].user.is_authenticated:
            validated_data["updated_by"] = self.context["request"].user

        return super().update(instance, validated_data)
