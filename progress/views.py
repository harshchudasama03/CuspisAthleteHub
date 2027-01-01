from django.shortcuts import render


def index(request):
    context = {
        'eyebrow': 'Progress Records',
        'title': 'See how far you have come.',
        'description': 'Track benchmarks, weekly consistency, and coaching feedback in a calm, easy-to-read record.',
        'items': [
            {
                'tag': 'Strength',
                'title': 'Performance Benchmarks',
                'description': 'Record key lifts, rep totals, and progression across every 4- to 8-week training cycle.',
                'meta': 'Clear personal bests',
            },
            {
                'tag': 'Consistency',
                'title': 'Session Attendance',
                'description': 'Follow your completed classes and workout streaks without noisy distractions.',
                'meta': 'Weekly overview',
            },
            {
                'tag': 'Feedback',
                'title': 'Coach Check-Ins',
                'description': 'Review practical cues and goal adjustments written directly by your assigned coach.',
                'meta': 'Actionable notes',
            },
        ],
        'cta_url_name': 'accounts:register',
        'cta_label': 'Start tracking',
        'cta_button': 'Start Tracking Progress',
    }
    return render(request, 'app_pages/module_overview.html', context)
