from django.contrib.gis.db import models as gis_models
from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone
from datetime import timedelta
from apps.users.models import User, Category


class Task(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
        ('very_hard', 'Very Hard'),
    ]

    STATUS_CHOICES = [
        ('open', 'Open'),
        ('worker_selected', 'Worker Selected'),
        ('worker_on_way', 'Worker On Way'),
        ('in_progress', 'In Progress'),
        ('photo_uploaded', 'Photo Uploaded'),
        ('completed', 'Completed'),
        ('reopen', 'Reopen'),
        ('disputed', 'Disputed'),
        ('cancelled', 'Cancelled'),
        ('expired', 'Expired'),
    ]

    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='client_tasks')
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='tasks')
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    location = gis_models.PointField(geography=True)
    address_detail = models.CharField(max_length=500)
    price_min = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    price_max = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    scheduled_date = models.DateField(null=True, blank=True)
    scheduled_time = models.TimeField(null=True, blank=True)
    estimated_duration = models.IntegerField(help_text='Duration in minutes', validators=[MinValueValidator(1)])
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open', db_index=True)
    selected_worker = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='worker_tasks'
    )
    previous_worker_cancelled = models.BooleanField(default=False)
    cancellation_reason = models.TextField(blank=True)
    expires_at = models.DateTimeField()

    # Timestamps
    worker_departed_at = models.DateTimeField(null=True, blank=True)
    worker_arrived_at = models.DateTimeField(null=True, blank=True)
    work_started_at = models.DateTimeField(null=True, blank=True)
    work_finished_at = models.DateTimeField(null=True, blank=True)
    photo_uploaded_at = models.DateTimeField(null=True, blank=True)
    client_confirmed_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tasks'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status', 'created_at']),
            models.Index(fields=['client', 'status']),
            models.Index(fields=['selected_worker', 'status']),
        ]

    def __str__(self):
        return f"{self.title} - {self.get_status_display()}"

    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(hours=48)
        super().save(*args, **kwargs)


class TaskImage(models.Model):
    IMAGE_TYPE_CHOICES = [
        ('before', 'Before'),
        ('after', 'After'),
    ]

    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='task_images/')
    type = models.CharField(max_length=10, choices=IMAGE_TYPE_CHOICES)
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'task_images'
        ordering = ['uploaded_at']

    def __str__(self):
        return f"{self.task.title} - {self.get_type_display()}"
