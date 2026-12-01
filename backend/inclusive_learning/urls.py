
from django.urls import path
from .views import LearningConditionListAPIView

urlpatterns = [
    path(
        'conditions/',
        LearningConditionListAPIView.as_view(),
        name='learning-condition-list'
    ),
]
