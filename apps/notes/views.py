from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Note
from .serializers import NoteSerializer


class NoteViewSet(viewsets.ModelViewSet):
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # We filter the queryset so a user can only see their own notes.
        return Note.objects.filter(created_by=self.request.user).order_by("-created_at")

    def perform_create(self, serializer):
        # We explicitly save the note, allowing the serializer to handle setting the user.
        serializer.save()

    def perform_update(self, serializer):
        # The update logic is handled by the serializer.
        serializer.save()


