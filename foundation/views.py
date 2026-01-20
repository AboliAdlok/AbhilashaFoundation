from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Event, Volunteer, Donation, Mission, Vision
import json

def index(request):
    """Home page"""
    events = Event.objects.all()[:3]
    volunteers = Volunteer.objects.all()[:6]
    missions = Mission.objects.all()
    visions = Vision.objects.all()
    total_donations = Donation.objects.count()
    total_amount = sum([d.amount for d in Donation.objects.all()])
    
    context = {
        'events': events,
        'volunteers': volunteers,
        'missions': missions,
        'visions': visions,
        'total_donations': total_donations,
        'total_amount': total_amount,
    }
    return render(request, 'index.html', context)

def events(request):
    """Events page"""
    events = Event.objects.all()
    context = {'events': events}
    return render(request, 'events.html', context)

def event_detail(request, event_id):
    """Event detail page"""
    try:
        event = Event.objects.get(id=event_id)
        context = {'event': event}
        return render(request, 'event_detail.html', context)
    except Event.DoesNotExist:
        return redirect('events')

def volunteers(request):
    """Volunteers page"""
    all_volunteers = Volunteer.objects.all()
    context = {'volunteers': all_volunteers}
    return render(request, 'volunteers.html', context)

def volunteer_detail(request, volunteer_id):
    """Volunteer detail page"""
    try:
        volunteer = Volunteer.objects.get(id=volunteer_id)
        context = {'volunteer': volunteer}
        return render(request, 'volunteer_detail.html', context)
    except Volunteer.DoesNotExist:
        return redirect('volunteers')

@require_POST
def submit_donation(request):
    """Handle donation submissions"""
    try:
        data = json.loads(request.body)
        donation = Donation.objects.create(
            donor_name=data.get('donor_name'),
            donor_email=data.get('donor_email'),
            amount=data.get('amount'),
            donation_type=data.get('donation_type', 'one-time'),
            message=data.get('message', '')
        )
        return JsonResponse({
            'status': 'success',
            'message': 'Thank you for your generous donation!',
            'donation_id': donation.id
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=400)

@require_POST
def submit_volunteer(request):
    """Handle volunteer form submissions"""
    try:
        data = json.loads(request.body)
        volunteer = Volunteer.objects.create(
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            email=data.get('email'),
            phone=data.get('phone'),
            skills=data.get('skills'),
            bio=data.get('bio', ''),
            availability=data.get('availability', '')
        )
        return JsonResponse({
            'status': 'success',
            'message': 'Thank you for registering as a volunteer!',
            'volunteer_id': volunteer.id
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=400)

def about(request):
    """About page"""
    missions = Mission.objects.all()
    visions = Vision.objects.all()
    context = {
        'missions': missions,
        'visions': visions,
    }
    return render(request, 'about.html', context)
