from django.db import models
from django.utils import timezone

class Product(models.Model):
    CONDITION_CHOICES = [
        ('New', 'New'),
        ('Used', 'Used'),
        ('Like New', 'Like New'),
    ]
    title = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=120)
    condition = models.CharField(max_length=30, choices=CONDITION_CHOICES, default='Used')
    category = models.CharField(max_length=60, default='Misc')
    image_url = models.URLField()
    posted_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-posted_at']

    def __str__(self):
        return f"{self.title} - ₹{self.price}"
