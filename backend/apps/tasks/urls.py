from django.urls import path
from . import views

urlpatterns = [
    path('', views.TaskListCreateView.as_view(), name='task-list-create'),
    path('<int:pk>/', views.TaskDetailView.as_view(), name='task-detail'),
    path('<int:pk>/cancel/', views.TaskCancelView.as_view(), name='task-cancel'),
    path('<int:pk>/departed/', views.TaskDepartedView.as_view(), name='task-departed'),
    path('<int:pk>/arrived/', views.TaskArrivedView.as_view(), name='task-arrived'),
    path('<int:pk>/start/', views.TaskStartView.as_view(), name='task-start'),
    path('<int:pk>/finish/', views.TaskFinishView.as_view(), name='task-finish'),
    path('<int:pk>/confirm/', views.TaskConfirmView.as_view(), name='task-confirm'),
    path('<int:pk>/dispute/', views.TaskDisputeView.as_view(), name='task-dispute'),
    path('<int:pk>/images/', views.TaskImageUploadView.as_view(), name='task-image-upload'),
    path('<int:task_id>/offers/', views.OfferListCreateView.as_view(), name='offer-list-create'),
    path('<int:task_id>/offers/<int:pk>/accept/', views.OfferAcceptView.as_view(), name='offer-accept'),
    path('<int:task_id>/offers/<int:pk>/', views.OfferDetailView.as_view(), name='offer-detail'),
]
