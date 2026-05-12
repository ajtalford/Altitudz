from django.apps import AppConfig


class ClientsConfig(AppConfig):
    name = 'clients'
    default_auto_field = 'django.db.models.BigAutoField'

    def ready(self):
        import clients.signals  # noqa: F401
