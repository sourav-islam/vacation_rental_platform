from django.db import models

class Property(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=100)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Review(models.Model):
    # connecting the review to a specific property. If property is deleted, delete reviews too.
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='reviews')
    guest_name = models.CharField(max_length=100)
    rating = models.IntegerField() # e.g., 1 to 5
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.guest_name} - {self.rating} Stars"