
from rest_framework import generics
from .models import LearningCondition
from .serializers import LearningConditionSerializer


class LearningConditionListAPIView(generics.ListAPIView):
    queryset = LearningCondition.objects.all()
    serializer_class = LearningConditionSerializer

