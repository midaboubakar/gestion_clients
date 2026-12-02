from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Client


class ClientCrudTests(TestCase):
    def setUp(self):
        User.objects.create_user('admin', password='pass1234')
        self.client.login(username='admin', password='pass1234')
        self.c = Client.objects.create(nom='Dupont', prenom='Jean', email='jean@ex.fr')

    def test_login_required(self):
        self.client.logout()
        r = self.client.get(reverse('client-list'))
        self.assertEqual(r.status_code, 302)

    def test_list_and_search(self):
        r = self.client.get(reverse('client-list'), {'q': 'dupont'})
        self.assertContains(r, 'Jean Dupont')
        r = self.client.get(reverse('client-list'), {'q': 'zzz'})
        self.assertContains(r, 'Aucun client')

    def test_create(self):
        r = self.client.post(reverse('client-create'),
                             {'nom': 'Martin', 'prenom': 'Léa', 'email': 'lea@ex.fr'})
        self.assertEqual(r.status_code, 302)
        self.assertEqual(Client.objects.count(), 2)

    def test_update(self):
        self.client.post(reverse('client-update', args=[self.c.pk]),
                         {'nom': 'Durand', 'prenom': 'Jean', 'email': 'jean@ex.fr'})
        self.c.refresh_from_db()
        self.assertEqual(self.c.nom, 'Durand')

    def test_delete(self):
        self.client.post(reverse('client-delete', args=[self.c.pk]))
        self.assertEqual(Client.objects.count(), 0)
