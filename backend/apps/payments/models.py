from django.db import models
from django.core.validators import MinValueValidator
from apps.tasks.models import Task
from apps.users.models import User


class Payment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ]

    PAYMENT_METHOD_CHOICES = [
        ('card', 'Card'),
        ('cash', 'Cash'),
        ('wallet', 'Wallet'),
    ]

    task = models.OneToOneField(Task, on_delete=models.CASCADE, related_name='payment')
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='client_payments')
    worker = models.ForeignKey(User, on_delete=models.CASCADE, related_name='worker_payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    platform_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    worker_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', db_index=True)
    transaction_id = models.CharField(max_length=200, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'payments'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['client', 'status']),
            models.Index(fields=['worker', 'status']),
            models.Index(fields=['status', 'created_at']),
        ]

    def __str__(self):
        return f"Payment for {self.task.title} - {self.amount}"

    def save(self, *args, **kwargs):
        # Calculate worker amount (platform takes 10% fee)
        if not self.worker_amount:
            self.platform_fee = self.amount * 0.10
            self.worker_amount = self.amount - self.platform_fee
        super().save(*args, **kwargs)
