from django.shortcuts import render


def index(request):
    context = {
        'eyebrow': 'Training Programs',
        'title': 'Structured for real progress.',
        'description': 'Choose a multi-week coaching track designed around strength, endurance, mobility, and lasting consistency.',
        'items': [
            {
                'tag': '8 Weeks',
                'title': 'Strength Foundations',
                'description': 'Progressive barbell, dumbbell, and bodyweight training focused on technique, stability, and measurable strength gains.',
                'meta': 'Beginner to Intermediate · 4 sessions / week',
            },
            {
                'tag': '6 Weeks',
                'title': 'Endurance & Conditioning',
                'description': 'Balanced aerobic base building, sprint intervals, and pacing strategies that boost stamina across every sport.',
                'meta': 'All Levels · 3 sessions / week',
            },
            {
                'tag': '4 Weeks',
                'title': 'Mobility & Recovery',
                'description': 'Guided joint care, core stability, and active recovery flows built to keep you training pain-free.',
                'meta': 'All Levels · 3 sessions / week',
            },
        ],
        'cta_url_name': 'accounts:register',
        'cta_label': 'Enroll now',
        'cta_button': 'Start a Program',
    }
    return render(request, 'app_pages/module_overview.html', context)
