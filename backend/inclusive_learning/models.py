from django.db import models


class LearningCondition(models.Model):
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(unique=True)

    description = models.TextField()
    classroom_challenges = models.TextField()
    possible_signs = models.TextField()
    teaching_support = models.TextField()
    professional_guidance = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class LearningStrategy(models.Model):
    condition = models.ForeignKey(
        LearningCondition,
        on_delete=models.CASCADE,
        related_name='strategies'
    )

    title = models.CharField(max_length=200)
    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
