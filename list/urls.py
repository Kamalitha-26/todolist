from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("today/", views.today_tasks, name="today"),
    path("upcoming/", views.upcoming_tasks, name="upcoming"),
    path("scheduled/", views.scheduled_tasks, name="scheduled"),
    path("completed/", views.completed_tasks, name="completed"),
    path("list/<int:list_id>/", views.tasks_by_list, name="tasks_by_list"),
    path("task/<int:task_id>/complete/", views.complete_task, name="complete_task"),
]