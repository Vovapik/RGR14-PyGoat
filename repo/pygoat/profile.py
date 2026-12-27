"""Only for the closed, HTTPS, single-origin lab."""
from django.http import HttpResponseForbidden
from django.utils.cache import patch_cache_control

class LabPolicy:
    def __init__(self, get_response):
        self.next = get_response

    def __call__(self, request):
        if request.get_host().lower() != 'lab.test':
            return HttpResponseForbidden()
        if request.method not in {'GET','HEAD','OPTIONS'}:
            if request.headers.get('Origin') != 'https://lab.test':
                return HttpResponseForbidden()
        response = self.next(request)
        patch_cache_control(response, no_store=True, private=True)
        response['Referrer-Policy'] = 'same-origin'
        rule = "form-action 'self'; frame-ancestors 'none'; base-uri 'self'"
        if 'Content-Security-Policy' not in response:
            response['Content-Security-Policy'] = rule
        return response
