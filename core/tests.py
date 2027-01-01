from html.parser import HTMLParser
from pathlib import Path

from django.conf import settings
from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse

PUBLIC_ROUTES = [
    'core:home',
    'core:about',
    'core:contact',
    'accounts:index',
    'accounts:login',
    'accounts:register',
    'athletes:index',
    'coaches:index',
    'memberships:index',
    'training_programs:index',
    'workouts:index',
    'sessions:index',
    'progress:index',
]


class InternalLinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            for key, value in attrs:
                if key == 'href' and value and value.startswith('/'):
                    self.hrefs.append(value)


class ProjectStructureAndPagesTests(TestCase):
    def test_all_nine_local_apps_are_registered(self):
        expected = {
            'core',
            'accounts',
            'athletes',
            'coaches',
            'memberships',
            'training_programs',
            'workouts',
            'sessions',
            'progress',
        }
        registered = {app.split('.')[0] for app in settings.INSTALLED_APPS}
        self.assertTrue(expected.issubset(registered))

    def test_required_project_folders_exist(self):
        base = Path(settings.BASE_DIR)
        for folder in (
            'templates',
            'templates/core',
            'templates/accounts',
            'static/css',
            'static/js',
            'static/images',
            'media',
        ):
            with self.subTest(folder=folder):
                self.assertTrue((base / folder).is_dir())

    def test_static_assets_exist(self):
        for asset in ('css/style.css', 'js/main.js', 'images/logo.svg', 'images/hero-training.jpg'):
            with self.subTest(asset=asset):
                self.assertIsNotNone(finders.find(asset))

    def test_public_pages_load_with_base_layout_and_responsive_meta(self):
        for name in PUBLIC_ROUTES:
            with self.subTest(route=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, 'base.html')
                self.assertContains(response, 'Cuspis Athlete Hub')
                self.assertContains(response, 'name="viewport"')
                self.assertContains(response, 'navbar-toggler')
                self.assertContains(response, 'images/logo.svg')
                self.assertNotContains(response, 'Week 1')
                self.assertNotContains(response, 'Module app:')

    def test_home_page_shows_hero_image(self):
        response = self.client.get(reverse('core:home'))
        self.assertContains(response, 'Train with clarity.')
        self.assertContains(response, 'images/hero-training.jpg')

    def test_about_page_has_mission_vision_and_why_choose_us(self):
        response = self.client.get(reverse('core:about'))
        self.assertContains(response, 'Our Mission')
        self.assertContains(response, 'Our Vision')
        self.assertContains(response, 'Why Choose Us')

    def test_invalid_url_returns_404(self):
        response = self.client.get('/this-page-does-not-exist/')
        self.assertEqual(response.status_code, 404)

    def test_internal_links_do_not_return_404_or_500(self):
        checked = set()
        for name in PUBLIC_ROUTES:
            response = self.client.get(reverse(name))
            parser = InternalLinkParser()
            parser.feed(response.content.decode('utf-8'))
            for href in parser.hrefs:
                if href in checked:
                    continue
                checked.add(href)
                with self.subTest(from_route=name, href=href):
                    link_response = self.client.get(href)
                    self.assertIn(link_response.status_code, (200, 302))


class ContactFormValidationTests(TestCase):
    def test_contact_page_has_required_fields_and_info(self):
        response = self.client.get(reverse('core:contact'))
        self.assertContains(response, 'csrfmiddlewaretoken')
        self.assertContains(response, 'Subject')
        self.assertContains(response, 'Contact Information')

    def test_valid_submission_redirects_with_success_alert(self):
        response = self.client.post(
            reverse('core:contact'),
            {
                'name': 'Alex Runner',
                'email': 'alex@example.com',
                'subject': 'Training Program Question',
                'message': 'Looking forward to joining the strength program.',
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'alert-success')
        self.assertContains(response, 'Alex Runner')

    def test_empty_submission_shows_danger_alert_and_all_field_errors(self):
        response = self.client.post(reverse('core:contact'), {})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'alert-danger')
        self.assertContains(response, 'is-invalid')
        self.assertContains(response, 'Please enter your name.')
        self.assertContains(response, 'Please enter your email address.')
        self.assertContains(response, 'Please enter a subject.')
        self.assertContains(response, 'Please enter a message.')

    def test_whitespace_only_and_invalid_values_are_rejected(self):
        response = self.client.post(
            reverse('core:contact'),
            {
                'name': '   ',
                'email': 'not-an-email',
                'subject': '   ',
                'message': 'short',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please enter your name.')
        self.assertContains(response, 'Please enter a valid email address.')
        self.assertContains(response, 'Please enter a subject.')
        self.assertContains(response, 'Message must be at least 10 characters long.')

    def test_html_in_name_is_escaped_in_success_message(self):
        response = self.client.post(
            reverse('core:contact'),
            {
                'name': '<script>alert(1)</script>',
                'email': 'alex@example.com',
                'subject': 'Security Test',
                'message': 'Valid message for XSS escaping verification.',
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, '<script>alert(1)</script>')
        self.assertContains(response, '&lt;script&gt;alert(1)&lt;/script&gt;')
