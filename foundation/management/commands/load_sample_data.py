# Sample Data Fixture for Abhilasha Foundation
# Load this with: python manage.py loaddata sample_data.json

import json
import os
from django.core.management.base import BaseCommand
from foundation.models import Mission, Vision, Event, Volunteer
from django.utils import timezone
from datetime import timedelta

class Command(BaseCommand):
    help = 'Loads sample data into the database'

    def handle(self, *args, **options):
        # Create Missions
        missions_data = [
            {
                'title': 'Community Support',
                'description': 'Provide comprehensive support to underprivileged communities through education, healthcare, and social welfare programs.',
            },
            {
                'title': 'Sustainable Development',
                'description': 'Create sustainable solutions that empower individuals and promote long-term development in society.',
            },
            {
                'title': 'Voluntary Action',
                'description': 'Engage volunteers from all walks of life to contribute their skills and time for the greater good.',
            }
        ]

        for mission_data in missions_data:
            mission, created = Mission.objects.get_or_create(
                title=mission_data['title'],
                defaults={'description': mission_data['description']}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created mission: {mission.title}'))

        # Create Visions
        visions_data = [
            {
                'title': 'Inclusive Society',
                'description': 'A society where every individual has equal opportunities for growth and development, regardless of their background or circumstances.',
            },
            {
                'title': 'Empowered Communities',
                'description': 'Communities that are self-sufficient, aware, and capable of addressing their own challenges.',
            }
        ]

        for vision_data in visions_data:
            vision, created = Vision.objects.get_or_create(
                title=vision_data['title'],
                defaults={'description': vision_data['description']}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created vision: {vision.title}'))

        # Create Events
        events_data = [
            {
                'title': 'Community Health Camp',
                'description': 'Free health check-up camp for underprivileged families. Medical professionals will provide consultations and health awareness.',
                'location': 'Community Center, Main Street',
                'capacity': 100,
                'days_ahead': 7
            },
            {
                'title': 'Educational Workshop',
                'description': 'Interactive workshop on digital literacy and basic computer skills for students from disadvantaged backgrounds.',
                'location': 'Tech Hub, Downtown',
                'capacity': 50,
                'days_ahead': 14
            },
            {
                'title': 'Charity Fundraiser Dinner',
                'description': 'An elegant evening of dining, cultural performances, and networking to raise funds for our ongoing programs.',
                'location': 'Grand Hall Hotel',
                'capacity': 200,
                'days_ahead': 21
            }
        ]

        for event_data in events_data:
            event, created = Event.objects.get_or_create(
                title=event_data['title'],
                defaults={
                    'description': event_data['description'],
                    'location': event_data['location'],
                    'capacity': event_data['capacity'],
                    'date': timezone.now() + timedelta(days=event_data['days_ahead'])
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created event: {event.title}'))

        # Create Volunteers
        volunteers_data = [
            {
                'first_name': 'Rajesh',
                'last_name': 'Kumar',
                'email': 'rajesh@example.com',
                'phone': '+91 9876543210',
                'skills': 'teaching',
                'availability': 'Weekends, 3-4 hours',
                'bio': 'Passionate educator with 5 years of experience in teaching underprivileged children.'
            },
            {
                'first_name': 'Priya',
                'last_name': 'Sharma',
                'email': 'priya@example.com',
                'phone': '+91 9876543211',
                'skills': 'healthcare',
                'availability': 'Weekdays, evenings',
                'bio': 'Medical professional committed to providing healthcare support to marginalized communities.'
            },
            {
                'first_name': 'Arjun',
                'last_name': 'Patel',
                'email': 'arjun@example.com',
                'phone': '+91 9876543212',
                'skills': 'it',
                'availability': 'Weekends',
                'bio': 'Tech enthusiast interested in digital literacy programs.'
            },
            {
                'first_name': 'Ananya',
                'last_name': 'Singh',
                'email': 'ananya@example.com',
                'phone': '+91 9876543213',
                'skills': 'management',
                'availability': 'Flexible',
                'bio': 'Event organizer and project manager with strong organizational skills.'
            },
            {
                'first_name': 'Vikram',
                'last_name': 'Reddy',
                'email': 'vikram@example.com',
                'phone': '+91 9876543214',
                'skills': 'construction',
                'availability': 'Saturdays',
                'bio': 'Civil engineer volunteering for community infrastructure projects.'
            },
            {
                'first_name': 'Neha',
                'last_name': 'Gupta',
                'email': 'neha@example.com',
                'phone': '+91 9876543215',
                'skills': 'counseling',
                'availability': 'Weekends, 2-3 hours',
                'bio': 'Counselor providing mental health support and awareness programs.'
            }
        ]

        for volunteer_data in volunteers_data:
            volunteer, created = Volunteer.objects.get_or_create(
                email=volunteer_data['email'],
                defaults=volunteer_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created volunteer: {volunteer.first_name} {volunteer.last_name}'))

        self.stdout.write(self.style.SUCCESS('Sample data loaded successfully!'))
