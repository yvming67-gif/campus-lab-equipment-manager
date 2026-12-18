from django.test import TestCase, override_settings
from django.urls import reverse


class PublicAccessTests(TestCase):
    @override_settings(DEMO_MODE=True, PUBLIC_DEMO_MODE=True)
    def test_entry_is_public_and_does_not_pretend_mini_is_released(self):
        response = self.client.get(reverse('access'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '微信小程序 · 公开正式版待发布')
        self.assertContains(response, reverse('login'))
        self.assertContains(response, '/resources/?kind=EQUIPMENT')
        self.assertContains(response, '/resources/?kind=ROOM')
        self.assertNotContains(response, 'expr_code_qrcode')
        self.assertIn('no-store', response.headers['Cache-Control'])

    @override_settings(DEMO_MODE=True, PUBLIC_DEMO_MODE=False)
    def test_local_demo_hides_mini_program_entry(self):
        response = self.client.get(reverse('access'))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'wechat-entry-code.jpg')
        self.assertNotContains(response, 'expr_code_qrcode')

    def test_read_only_entry_does_not_accept_post(self):
        self.assertEqual(self.client.post(reverse('access')).status_code, 405)
