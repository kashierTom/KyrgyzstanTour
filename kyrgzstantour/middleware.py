from django.utils import translation

SUPPORTED = ('en', 'ru', 'ky')

class QueryLangMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        lang = request.GET.get('lang', 'en')
        if lang not in SUPPORTED:
            lang = 'en'
        translation.activate(lang)
        request.LANGUAGE_CODE = lang
        response = self.get_response(request)
        translation.deactivate()
        return response