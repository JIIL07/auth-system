from django.utils.deprecation import MiddlewareMixin
from django.contrib.auth import get_user_model
from .utils import decode_jwt_token
from .models import Session
from django.utils import timezone

User = get_user_model()


class JWTAuthenticationMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request.user = None
        
        token = self.extract_token_from_header(request)
        if not token:
            token = self.extract_token_from_session(request)
        
        if token:
            user = self.validate_and_get_user(token)
            request.user = user if user and user.is_active else None

    def extract_token_from_header(self, request):
        auth_header = request.META.get('HTTP_AUTHORIZATION', '')
        if auth_header.startswith('Bearer '):
            return auth_header[7:]
        return None

    def extract_token_from_session(self, request):
        session_id = request.COOKIES.get('sessionid')
        if session_id:
            try:
                session = Session.objects.get(session_id=session_id)
                if not session.is_expired():
                    return session.token
            except Session.DoesNotExist:
                pass
        return None

    def validate_and_get_user(self, token):
        payload = decode_jwt_token(token)
        if not payload:
            return None
        
        try:
            user = User.objects.get(id=payload['user_id'])
            return user if user.is_active else None
        except User.DoesNotExist:
            return None
