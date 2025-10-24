from concurrent.futures import ThreadPoolExecutor

from django.apps import AppConfig



class SalesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'applications.sales'

    # def ready(self):
    #     from applications.security.demons import cambiar_nombre
    #     with ThreadPoolExecutor() as executor:
    #         executor.submit(cambiar_nombre())
