from django.urls import path
from .views import (
    FileListView,
    FileUploadView,
    FileUpdateView,
    FileDeleteView,
    FileDetailView,
    SignUpView,
)

urlpatterns = [
    path('', FileListView.as_view(), name='file-list'),

    path('upload/', FileUploadView.as_view(), name='file-upload'),

    path('edit/<int:pk>/',
         FileUpdateView.as_view(),
         name='file-edit'),

    path('delete/<int:pk>/',
         FileDeleteView.as_view(),
         name='file-delete'),

    path('view/<int:pk>/',
         FileDetailView.as_view(),
         name='file-detail'),
    path('signup/', SignUpView.as_view(), name='signup'),
]
