from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateTimeField()
    location = models.CharField(max_length=255)
    image_url = models.URLField(blank=True)
    capacity = models.IntegerField(default=50)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-date']


class Volunteer(models.Model):
    SKILLS_CHOICES = [
        ('teaching', 'Teaching'),
        ('healthcare', 'Healthcare'),
        ('construction', 'Construction'),
        ('counseling', 'Counseling'),
        ('it', 'IT & Technology'),
        ('management', 'Management'),
        ('other', 'Other'),
    ]
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    skills = models.CharField(max_length=50, choices=SKILLS_CHOICES)
    bio = models.TextField(blank=True)
    availability = models.CharField(max_length=100)
    image_url = models.URLField(blank=True)
    joined_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    class Meta:
        ordering = ['-joined_date']


class Donation(models.Model):
    DONATION_TYPES = [
        ('one-time', 'One-Time'),
        ('monthly', 'Monthly'),
        ('annual', 'Annual'),
    ]
    
    donor_name = models.CharField(max_length=200)
    donor_email = models.EmailField()
    amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(1)])
    donation_type = models.CharField(max_length=20, choices=DONATION_TYPES, default='one-time')
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Donation of ${self.amount} by {self.donor_name}"
    
    class Meta:
        ordering = ['-created_at']


class Mission(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon_url = models.URLField(blank=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name_plural = "Missions"


class Vision(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon_url = models.URLField(blank=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name_plural = "Visions"
