from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class AuthenticationAndPermissionsTests(TestCase):
    def setUp(self):
        self.athlete = User.objects.create_user(
            username='athlete1',
            password='AthletePassword123!',
        )
        self.admin_user = User.objects.create_superuser(
            username='hubadmin',
            email='admin@example.com',
            password='AdminPassword123!',
        )

    def test_login_and_register_pages_link_to_each_other(self):
        login_page = self.client.get(reverse('accounts:login'))
        self.assertEqual(login_page.status_code, 200)
        self.assertContains(login_page, 'csrfmiddlewaretoken')
        self.assertContains(login_page, reverse('accounts:register'))

        register_page = self.client.get(reverse('accounts:register'))
        self.assertEqual(register_page.status_code, 200)
        self.assertContains(register_page, 'csrfmiddlewaretoken')
        self.assertContains(register_page, reverse('accounts:login'))

    def test_register_form_validation_and_valid_submission(self):
        empty = self.client.post(reverse('accounts:register'), {})
        self.assertEqual(empty.status_code, 200)
        self.assertContains(empty, 'alert-danger')
        self.assertContains(empty, 'Please enter your full name.')
        self.assertContains(empty, 'Please enter a username.')
        self.assertContains(empty, 'Please enter your email address.')
        self.assertContains(empty, 'Please enter a password.')

        mismatch = self.client.post(
            reverse('accounts:register'),
            {
                'full_name': 'Sam Athlete',
                'username': 'sam1',
                'email': 'sam@example.com',
                'role': 'athlete',
                'password': 'Password123!',
                'confirm_password': 'DifferentPassword123!',
            },
        )
        self.assertEqual(mismatch.status_code, 200)
        self.assertContains(mismatch, 'Passwords do not match.')

        valid = self.client.post(
            reverse('accounts:register'),
            {
                'full_name': 'Sam Athlete',
                'username': 'sam1',
                'email': 'sam@example.com',
                'role': 'athlete',
                'password': 'Password123!',
                'confirm_password': 'Password123!',
            },
            follow=True,
        )
        self.assertEqual(valid.status_code, 200)
        self.assertContains(valid, 'Your account request has been received.')

    def test_unauthenticated_user_redirected_from_dashboard_and_admin(self):
        dashboard_url = reverse('core:dashboard')
        self.assertRedirects(
            self.client.get(dashboard_url),
            f"{reverse('accounts:login')}?next={dashboard_url}",
        )
        self.assertRedirects(
            self.client.get('/admin/'),
            '/admin/login/?next=/admin/',
        )

    def test_invalid_login_shows_error(self):
        response = self.client.post(
            reverse('accounts:login'),
            {'username': 'athlete1', 'password': 'wrong-password'},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please enter a correct username and password')

    def test_regular_user_can_view_dashboard_but_not_admin(self):
        self.client.force_login(self.athlete)
        dashboard = self.client.get(reverse('core:dashboard'))
        self.assertEqual(dashboard.status_code, 200)
        self.assertContains(dashboard, 'Welcome, athlete1')
        self.assertNotContains(dashboard, 'Open Admin Console')

        self.assertRedirects(self.client.get('/admin/'), '/admin/login/?next=/admin/')

    def test_superuser_can_access_admin(self):
        self.client.force_login(self.admin_user)
        dashboard = self.client.get(reverse('core:dashboard'))
        self.assertContains(dashboard, 'Open Admin Console')
        self.assertEqual(self.client.get('/admin/').status_code, 200)

    def test_logout_requires_post_and_revokes_access(self):
        self.client.force_login(self.athlete)
        self.assertEqual(self.client.get(reverse('accounts:logout')).status_code, 405)
        self.assertRedirects(self.client.post(reverse('accounts:logout')), reverse('core:home'))
        self.assertRedirects(
            self.client.get(reverse('core:dashboard')),
            f"{reverse('accounts:login')}?next={reverse('core:dashboard')}",
        )
