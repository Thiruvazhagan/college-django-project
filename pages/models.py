from django.db import models


class Feedback(models.Model):
    RATING_CHOICES = [
        (5, "5 - Excellent"),
        (4, "4 - Very Good"),
        (3, "3 - Good"),
        (2, "2 - Fair"),
        (1, "1 - Poor"),
    ]

    UNDERSTANDING_CHOICES = [
        ("Very easy", "Very easy"),
        ("Easy", "Easy"),
        ("Moderate", "Moderate"),
        ("Challenging", "Challenging"),
    ]

    TOPIC_CHOICES = [
        ("Templates & Static Files", "Templates & Static Files"),
        ("Views & URL Routing", "Views & URL Routing"),
        ("Models & Database", "Models & Database"),
        ("Authentication & Admin", "Authentication & Admin"),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES, default=5)
    ease_of_understanding = models.CharField(max_length=50, choices=UNDERSTANDING_CHOICES)
    favorite_topic = models.CharField(max_length=50, choices=TOPIC_CHOICES)
    comments = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-submitted_at"]
        verbose_name_plural = "Feedback"

    def __str__(self):
        return f"{self.name} ({self.rating}/5)"
