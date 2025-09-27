from rest_framework import permissions

class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "admin"


class IsAgent(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "agent"


class IsTicketOwnerOrAdmin(permissions.BasePermission):
    """
    Users → can only access their own tickets
    Agents → can only access assigned tickets
    Admins → can access all
    """

    def has_object_permission(self, request, view, obj):
        if not request.user.is_authenticated:
            return False

        if request.user.role == "admin":
            return True  # full access
        elif request.user.role == "agent":
            return obj.assigned_to == request.user
        else:  # regular user
            return obj.created_by == request.user
