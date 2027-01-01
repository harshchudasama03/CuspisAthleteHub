from django.apps import AppConfig


class SessionsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'sessions'
    # Unique app label prevents collision with django.contrib.sessions
    label = 'fitness_sessions'
