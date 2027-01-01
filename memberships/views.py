from django.shortcuts import render


def index(request):
    context = {
        'eyebrow': 'Memberships',
        'title': 'Simple plans. No surprises.',
        'description': 'Pick the level of access and coaching support that fits your training routine.',
        'items': [
            {
                'tag': 'Essential',
                'title': 'Essential',
                'price': '$49',
                'description': 'Full access to structured workouts, progress tracking, and open training floor schedules.',
                'meta': 'Flexible monthly billing',
            },
            {
                'tag': 'Most Popular',
                'title': 'Performance',
                'price': '$89',
                'description': 'Everything in Essential plus unlimited coached fitness classes and seasonal program enrollment.',
                'meta': 'Unlimited group classes',
            },
            {
                'tag': 'Coaching Plus',
                'title': 'Coaching Plus',
                'price': '$149',
                'description': 'Dedicated coach check-ins, personalized workout adjustments, and quarterly performance reviews.',
                'meta': '1-on-1 coach feedback',
            },
        ],
        'cta_url_name': 'accounts:register',
        'cta_label': 'Choose plan',
        'cta_button': 'Join Cuspis',
    }
    return render(request, 'app_pages/module_overview.html', context)
