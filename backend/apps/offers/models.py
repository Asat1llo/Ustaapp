from django.db import models
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta
from apps.tasks.models import Task
from apps.users.models import User


class Offer(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('expired', 'Expired'),
        ('withdrawn', 'Withdrawn'),
    ]

    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='offers')
    worker = models.ForeignKey(User, on_delete=models.CASCADE, related_name='worker_offers')
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    message = models.TextField(blank=True)
    available_date = models.DateField()
    available_time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'offers'
        ordering = ['-created_at']
        unique_together = ['task', 'worker']
        indexes = [
            models.Index(fields=['task', 'status']),
            models.Index(fields=['worker', 'status']),
        ]

    def __str__(self):
        return f"Offer by {self.worker.get_full_name()} for {self.task.title}"

    def clean(self):
        # Validate price is within task range
        if self.task and (self.price < self.task.price_min or self.price > self.task.price_max):
            raise ValidationError(
                f'Price must be between {self.task.price_min} and {self.task.price_max}'
            )

        # Check max offers per task (10)
        if not self.pk:  # Only for new offers
            existing_offers = Offer.objects.filter(task=self.task).count()
            if existing_offers >= 10:
                raise ValidationError('Maximum 10 offers per task reached')

    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(hours=48)
        self.full_clean()
        super().save(*args, **kwargs)
