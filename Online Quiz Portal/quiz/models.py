from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=10, default='🎯')
    color = models.CharField(max_length=20, default='#6366f1')
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_quiz_count(self):
        return self.quizzes.filter(is_published=True).count()


class Quiz(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='quizzes')
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='medium')
    time_limit = models.IntegerField(default=300, help_text="Time limit in seconds")
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    pass_percentage = models.IntegerField(default=60, help_text="Minimum percentage to pass")

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Quizzes"

    def __str__(self):
        return self.title

    def get_question_count(self):
        return self.questions.count()

    def get_attempt_count(self):
        return self.results.count()

    def get_avg_score(self):
        results = self.results.all()
        if not results:
            return 0
        total = sum(r.score_percentage for r in results)
        return round(total / len(results), 1)


class Question(models.Model):
    QUESTION_TYPES = [
        ('mcq', 'Multiple Choice'),
        ('truefalse', 'True/False'),
    ]

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField()
    question_type = models.CharField(max_length=10, choices=QUESTION_TYPES, default='mcq')
    explanation = models.TextField(blank=True, help_text="Explanation shown after answering")
    order = models.IntegerField(default=0)
    points = models.IntegerField(default=1)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Q{self.order}: {self.text[:60]}..."

    def get_correct_choice(self):
        return self.choices.filter(is_correct=True).first()


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    text = models.CharField(max_length=300)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.text} ({'✓' if self.is_correct else '✗'})"


class QuizResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_results')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='results')
    score = models.IntegerField(default=0)
    total_questions = models.IntegerField(default=0)
    score_percentage = models.FloatField(default=0.0)
    time_taken = models.IntegerField(default=0, help_text="Time in seconds")
    passed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(default=timezone.now)
    answers = models.JSONField(default=dict)

    class Meta:
        ordering = ['-completed_at']

    def __str__(self):
        return f"{self.user.username} - {self.quiz.title} - {self.score_percentage}%"

    def get_grade(self):
        p = self.score_percentage
        if p >= 90: return 'A+'
        elif p >= 80: return 'A'
        elif p >= 70: return 'B'
        elif p >= 60: return 'C'
        elif p >= 50: return 'D'
        else: return 'F'

    def get_grade_color(self):
        p = self.score_percentage
        if p >= 80: return '#10b981'
        elif p >= 60: return '#f59e0b'
        else: return '#ef4444'

    def format_time(self):
        m = self.time_taken // 60
        s = self.time_taken % 60
        return f"{m}m {s}s"


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    total_quizzes_taken = models.IntegerField(default=0)
    total_score = models.FloatField(default=0.0)
    avatar_color = models.CharField(max_length=20, default='#6366f1')

    def __str__(self):
        return f"{self.user.username}'s Profile"

    def get_avg_score(self):
        if self.total_quizzes_taken == 0:
            return 0
        return round(self.total_score / self.total_quizzes_taken, 1)
