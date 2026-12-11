from django.urls import path

from askit import views


urlpatterns = [
    path('', views.home, name='home'),
    path('<slug:thread_id>/', views.home, name='home_thread'),
    path('<slug:thread_id>/response.json', views.get_response_json, name='response_json'),
    path('response.json', views.get_response_json, name='new_thread_json'),
]
