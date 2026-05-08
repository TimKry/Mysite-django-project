import datetime

from django.test import TestCase
from django.utils import timezone
from django.urls import reverse

from .models import Question



def create_question(question_text, days):
    time = timezone.now() + datetime.timedelta(days=days)
    return Question.objects.create(question_text=question_text, pub_date=time)


class QuestionIndexViewTests(TestCase):

    def test_no_questions(self):
        response = self.client.get(reverse('polls:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No polls are available.")
        self.assertQuerySetEqual(response.context['latest_question_list'], [])

    def test_past_question(self):
        q = create_question("Past question", -5)
        response = self.client.get(reverse('polls:index'))
        self.assertQuerySetEqual(response.context['latest_question_list'], [q])

    def test_future_question(self):
        create_question("Future question", 5)
        response = self.client.get(reverse('polls:index'))
        self.assertContains(response, "No polls are available.")


class QuestionDetailViewTests(TestCase):

    def test_future_question(self):
        q = create_question("Future question", 5)
        url = reverse('polls:detail', args=(q.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_past_question(self):
        q = create_question("Past question", -5)
        url = reverse('polls:detail', args=(q.id,))
        response = self.client.get(url)
        self.assertContains(response, q.question_text)