from rest_framework import generics, permissions, viewsets, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend

from .models import Ticket, Comment
from .serializers import TicketSerializer, CommentSerializer


class TicketCreateListView(generics.ListCreateAPIView):
    serializer_class = TicketSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    filterset_fields = ["status", "priority", "assigned_to__username"]
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "updated_at"]

    def get_queryset(self):
        user = self.request.user
        if user.role == "admin":
            return Ticket.objects.all()
        elif user.role == "agent":
            return Ticket.objects.filter(assigned_to=user)
        else:  # regular user
            return Ticket.objects.filter(created_by=user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class AssignedTicketListView(generics.ListAPIView):
    serializer_class = TicketSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "agent":
            return Ticket.objects.filter(assigned_to=user)
        return Ticket.objects.none()  # users/admins should use main ticket view


class TicketUpdateView(generics.UpdateAPIView):
    serializer_class = TicketSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Ticket.objects.all()

    def perform_update(self, serializer):
        ticket = self.get_object()
        user = self.request.user

        if user.role == "admin":
            serializer.save()
        elif user.role == "agent" and ticket.assigned_to == user:
            serializer.save()
        else:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("You do not have permission to update this ticket.")


class TicketViewSet(viewsets.ModelViewSet):
    serializer_class = TicketSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "admin":
            return Ticket.objects.all()
        elif user.role == "agent":
            return Ticket.objects.filter(assigned_to=user)
        else:  # regular user
            return Ticket.objects.filter(created_by=user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def add_comment(self, request, pk=None):
        ticket = self.get_object()
        content = request.data.get("content")

        if not content:
            return Response({"error": "Content is required"}, status=status.HTTP_400_BAD_REQUEST)

        comment = Comment.objects.create(ticket=ticket, author=request.user, content=content)
        return Response(CommentSerializer(comment).data, status=status.HTTP_201_CREATED)
    