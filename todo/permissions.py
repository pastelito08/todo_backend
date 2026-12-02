from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        # GET, HEAD, OPTIONS are "safe" (read-only), so anyone logged in can do them
        if request.method in SAFE_METHODS:
            return True
        # PUT, PATCH, DELETE only for the owner
        return obj.owner == request.user