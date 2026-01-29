from django.urls import path
from ChatBotApp.views.view import ViewViewSet

urlpatterns = [
    path('view', ViewViewSet.as_view({'get':'get_view'}), name='view'),
]