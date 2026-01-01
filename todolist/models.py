from django.db import models

class Todolist(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('done', 'Done'),
    ]

    name = models.CharField(max_length=200)
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
