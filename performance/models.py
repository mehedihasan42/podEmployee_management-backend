from django.db import models

from employees.models import Employee

# Create your models here.
class PerformanceEvaluation(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    attendance_score = models.FloatField()
    task_score = models.FloatField()
    deadline_score = models.FloatField()

    overall_score = models.FloatField()

    performance_category = models.CharField(
        max_length=20
    )

    ai_comment = models.TextField()

    improvement_suggestions = models.JSONField(
        default=list
    )

    evaluation_date = models.DateField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )