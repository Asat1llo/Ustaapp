from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.tasks.models import Task
from apps.users.models import User


class Rating(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='ratings')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='given_ratings')
    reviewee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_ratings')
    score = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    auto_closed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'ratings'
        ordering = ['-created_at']
        unique_together = ['task', 'reviewer', 'reviewee']
        indexes = [
            models.Index(fields=['reviewee', 'score']),
            models.Index(fields=['task']),
        ]

    def __str__(self):
        return f"{self.reviewer.get_full_name()} rated {self.reviewee.get_full_name()} - {self.score}/5"

    def save(self, *args, **kwargs):
        is_new = not self.pk
        super().save(*args, **kwargs)

        # Update reviewee's rating
        if is_new:
            self.update_user_rating()

    def update_user_rating(self):
        """Update the reviewee's average rating"""
        from django.db.models import Avg, Count

        stats = Rating.objects.filter(reviewee=self.reviewee).aggregate(
            avg_rating=Avg('score'),
            total_reviews=Count('id')
        )

        self.reviewee.rating = stats['avg_rating'] or 0
        self.reviewee.total_reviews = stats['total_reviews'] or 0
        self.reviewee.save(update_fields=['rating', 'total_reviews'])
