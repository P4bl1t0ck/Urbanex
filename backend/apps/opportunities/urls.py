from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    OpportunityViewSet,
    PropertyInterestView,
    PropertyWhatsAppView,
    ReminderAttendView,
    ReminderListView,
)

router = DefaultRouter()
router.register(r'', OpportunityViewSet, basename='opportunity')

# Endpoints publicos de la ficha P-07 (lote 4, DS-50), antes de las rutas del router.
urlpatterns = [
    path('public/properties/<int:property_id>/whatsapp/', PropertyWhatsAppView.as_view(),
         name='opportunity-public-whatsapp'),
    path('public/properties/<int:property_id>/interest/', PropertyInterestView.as_view(),
         name='opportunity-public-interest'),
    # Lote 10 (DS-58): recordatorios (HU-32), antes del router para no chocar con <pk>/.
    path('reminders/', ReminderListView.as_view(), name='opportunity-reminders'),
    path('reminders/<int:pk>/attend/', ReminderAttendView.as_view(),
         name='opportunity-reminder-attend'),
] + router.urls
