from django.urls import path
from .views import Login , Register , Drashboard , delete_task , user_logout , edit_task , toggle_task
urlpatterns = [
    path('' , Drashboard , name='drashboard'),
    path('login/', Login , name='login'),
    path('register/' , Register , name='register'),
    path('delete_task/<int:id>/' , delete_task , name='delete_task'),
    path('edit_task/<int:id>/' , edit_task , name='edit_task'),
    path('logout/' , user_logout , name='logout'),
    path('toggle/<int:id>/toggle/' , toggle_task , name='toggle_task')
]