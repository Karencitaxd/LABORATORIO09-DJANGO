from django.urls import path
from . import views

urlpatterns = [
    path(
        'pdf/',
        views.generar_pdf,
        name='generar_pdf'
    ),

    path(
    'email/',
    views.enviar_email,
    name='enviar_email'
),
]