from django.shortcuts import render


def index(request):
    context = {
        'eyebrow': 'Workouts',
        'title': 'Every rep, thoughtfully planned.',
        'description': 'Follow daily workouts with clear exercise sets, pacing cues, and coaching guidance tailored to your block.',
        'items': [
            {
                'tag': '45 min',
                'title': 'Upper Body Strength',
                'description': 'Controlled pressing, pulling, and scapular stability work structured for progressive overload.',
                'meta': '6 exercises · Strength focus',
            },
            {
                'tag': '35 min',
                'title': 'Interval Tempo Run',
                'description': 'Warm-up drills followed by paced threshold intervals designed to build aerobic speed.',
                'meta': '5 intervals · Conditioning focus',
            },
            {
                'tag': '30 min',
                'title': 'Core & Mobility Flow',
                'description': 'Hip openers, thoracic rotation, and anti-rotation core holds ideal for recovery days.',
                'meta': '8 movements · Recovery focus',
            },
        ],
        'cta_url_name': 'accounts:register',
        'cta_label': 'View plan',
        'cta_button': 'Access Workouts',
    }
    return render(request, 'app_pages/module_overview.html', context)
