"""Opt-in HTTPS localhost policy for the isolated teaching deployment."""
from django.http import HttpResponseForbidden
from django.utils.cache import patch_cache_control

class LabPolicy:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.get_host().lower() != 'localhost':
            return HttpResponseForbidden()
        form = request.path_info in {'/register', '/login/'}
        if form and request.method not in {'GET', 'HEAD', 'OPTIONS', 'TRACE'}:
            if request.headers.get('Origin') != 'https://localhost':
                return HttpResponseForbidden()
        response = self.get_response(request)
        if form:
            patch_cache_control(response, private=True, no_store=True)
            key = 'Content-Security-Policy'
            # Keep any existing policy as a separate, jointly enforced policy.
            existing = response.get(key)
            response[key] = (existing + ', ' if existing else '') + "form-action 'self'"
        return response
