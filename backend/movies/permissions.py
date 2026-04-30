# permissions.py
from rest_framework import permissions

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        # 如果是 GET, HEAD, OPTIONS 等安全方法，直接放行
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # ❌ 错误：request.User
        # ✅ 修正：全部改为小写 request.user
        return bool(request.user and request.user.is_staff)