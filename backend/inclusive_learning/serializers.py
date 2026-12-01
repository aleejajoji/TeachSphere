
from rest_framework import serializers
from .models import LearningCondition


class LearningConditionSerializer(serializers.ModelSerializer):
    class Meta:
        model = LearningCondition
        fields = [
            'id',
            'name',
            'slug',
            'description',
            'classroom_challenges',
            'possible_signs',
            'teaching_support',
            'professional_guidance',
            'created_at',
        ]
