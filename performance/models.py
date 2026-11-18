from django.db import models

from employees.models import Employee

# Create your models here.
class EmployeePerformance(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    evaluation_date = models.DateField()

    task_score = models.FloatField(default=0)
    attendance_score = models.FloatField(default=0)
    punctuality_score = models.FloatField(default=0)
    working_hours_score = models.FloatField(default=0)

    total_score = models.FloatField(default=0)

    performance_status = models.CharField(
        max_length=20,
        choices=[
            ("green", "Green"),
            ("yellow", "Yellow"),
            ("red", "Red"),
        ]
    )

    created_at = models.DateTimeField(auto_now_add=True)


class PerformanceAlert(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    alert_type = models.CharField(
        max_length=20
    )

    title = models.CharField(max_length=255)

    message = models.TextField()

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)