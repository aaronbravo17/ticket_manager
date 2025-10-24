from django.http import HttpResponse
from django.views.generic import View


class Custom404View(View):
    def get(self, request, *args, **kwargs):
        return HttpResponse('Page not found', status=404)