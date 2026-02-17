from rest_framework.permissions import BasePermission


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'ADMIN'


class IsEditor(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'EDITOR'


class IsApprover(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'APPROVER'


class IsViewer(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'VIEWER'
