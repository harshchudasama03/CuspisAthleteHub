from django.shortcuts import render


def index(request):
    context = {
        'eyebrow': 'Coaches',
        'title': 'Guided by experienced coaches.',
        'description': 'Our coaching team blends strength science, conditioning expertise, and clear individual feedback.',
        'items': [
            {
                'tag': 'Strength & Power',
                'title': 'Maya Patel',
                'description': 'Leads Strength Foundations and Athletic Power Lab with a focus on clean mechanics and sustainable progression.',
                'meta': 'CSCS · 9 years coaching',
            },
            {
                'tag': 'Endurance',
                'title': 'Daniel Brooks',
                'description': 'Specializes in running economy, interval pacing, and aerobic conditioning for athletes of all levels.',
                'meta': 'USATF Level 2 · 8 years coaching',
            },
            {
                'tag': 'Mobility & Recovery',
                'title': 'Elena Novak',
                'description': 'Focuses on joint resilience, posture, and recovery protocols that keep athletes performing consistently.',
                'meta': 'FRC · 7 years coaching',
            },
        ],
        'cta_url_name': 'core:contact',
        'cta_label': 'Connect with a coach',
        'cta_button': 'Book an Intro Call',
    }
    return render(request, 'app_pages/module_overview.html', context)
