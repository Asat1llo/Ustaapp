from django.db import models
from apps.users.models import User


class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ('new_task', 'New Task'),
        ('new_offer', 'New Offer'),
        ('offer_accepted', 'Offer Accepted'),
        ('offer_rejected', 'Offer Rejected'),
        ('worker_departed', 'Worker Departed'),
        ('worker_arrived', 'Worker Arrived'),
        ('work_started', 'Work Started'),
        ('work_finished', 'Work Finished'),
        ('task_completed', 'Task Completed'),
        ('new_message', 'New Message'),
        ('new_rating', 'New Rating'),
        ('task_cancelled', 'Task Cancelled'),
        ('task_disputed', 'Task Disputed'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    type = models.CharField(max_length=30, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=200)
    message = models.TextField()
    data = models.JSONField(default=dict, blank=True)
    is_read = models.BooleanField(default=False, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'notifications'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'is_read', 'created_at']),
        ]

    def __str__(self):
        return f"{self.title} - {self.user.get_full_name()}"
