from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.utils import timezone
from django.db.models import Avg, Count, Q
from .models import Quiz, Question, Choice, QuizResult, Category, UserProfile
from .forms import RegisterForm, LoginForm
import json


def home(request):
    categories = Category.objects.annotate(quiz_count=Count('quizzes', filter=Q(quizzes__is_published=True)))
    featured_quizzes = Quiz.objects.filter(is_published=True).select_related('category')[:6]
    total_quizzes = Quiz.objects.filter(is_published=True).count()
    total_users = User.objects.count()
    total_attempts = QuizResult.objects.count()

    context = {
        'categories': categories,
        'featured_quizzes': featured_quizzes,
        'total_quizzes': total_quizzes,
        'total_users': total_users,
        'total_attempts': total_attempts,
    }
    return render(request, 'quiz/home.html', context)


def quiz_list(request):
    category_id = request.GET.get('category')
    difficulty = request.GET.get('difficulty')
    search = request.GET.get('search', '')

    quizzes = Quiz.objects.filter(is_published=True).select_related('category')

    if category_id:
        quizzes = quizzes.filter(category_id=category_id)
    if difficulty:
        quizzes = quizzes.filter(difficulty=difficulty)
    if search:
        quizzes = quizzes.filter(Q(title__icontains=search) | Q(description__icontains=search))

    categories = Category.objects.all()

    context = {
        'quizzes': quizzes,
        'categories': categories,
        'selected_category': category_id,
        'selected_difficulty': difficulty,
        'search': search,
    }
    return render(request, 'quiz/quiz_list.html', context)


def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id, is_published=True)
    user_attempts = []
    if request.user.is_authenticated:
        user_attempts = QuizResult.objects.filter(user=request.user, quiz=quiz)[:5]

    context = {
        'quiz': quiz,
        'user_attempts': user_attempts,
        'question_count': quiz.get_question_count(),
    }
    return render(request, 'quiz/quiz_detail.html', context)


@login_required
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id, is_published=True)
    questions = quiz.questions.prefetch_related('choices').all()

    if not questions:
        messages.error(request, "This quiz has no questions yet.")
        return redirect('quiz_detail', quiz_id=quiz.id)

    if request.method == 'POST':
        answers = {}
        score = 0
        total_points = 0

        for question in questions:
            total_points += question.points
            choice_id = request.POST.get(f'question_{question.id}')
            if choice_id:
                try:
                    chosen = Choice.objects.get(id=int(choice_id), question=question)
                    answers[str(question.id)] = {
                        'chosen_id': chosen.id,
                        'chosen_text': chosen.text,
                        'is_correct': chosen.is_correct,
                        'correct_text': question.get_correct_choice().text if question.get_correct_choice() else '',
                        'explanation': question.explanation,
                        'question_text': question.text,
                    }
                    if chosen.is_correct:
                        score += question.points
                except Choice.DoesNotExist:
                    answers[str(question.id)] = {'chosen_id': None, 'is_correct': False}
            else:
                correct = question.get_correct_choice()
                answers[str(question.id)] = {
                    'chosen_id': None,
                    'chosen_text': 'Not answered',
                    'is_correct': False,
                    'correct_text': correct.text if correct else '',
                    'explanation': question.explanation,
                    'question_text': question.text,
                }

        time_taken = int(request.POST.get('time_taken', 0))
        percentage = round((score / total_points) * 100, 1) if total_points > 0 else 0
        passed = percentage >= quiz.pass_percentage

        result = QuizResult.objects.create(
            user=request.user,
            quiz=quiz,
            score=score,
            total_questions=questions.count(),
            score_percentage=percentage,
            time_taken=time_taken,
            passed=passed,
            answers=answers,
        )

        # Update user profile
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        profile.total_quizzes_taken += 1
        profile.total_score += percentage
        profile.save()

        return redirect('quiz_result', result_id=result.id)

    context = {
        'quiz': quiz,
        'questions': questions,
        'questions_json': json.dumps([
            {
                'id': q.id,
                'text': q.text,
                'choices': [{'id': c.id, 'text': c.text} for c in q.choices.all()]
            } for q in questions
        ])
    }
    return render(request, 'quiz/take_quiz.html', context)


@login_required
def quiz_result(request, result_id):
    result = get_object_or_404(QuizResult, id=result_id, user=request.user)
    answers = result.answers

    context = {
        'result': result,
        'answers': answers,
    }
    return render(request, 'quiz/result.html', context)


def leaderboard(request):
    # Top users by average score
    top_users = UserProfile.objects.select_related('user').filter(
        total_quizzes_taken__gt=0
    ).order_by('-total_score')[:20]

    # Recent top results
    recent_results = QuizResult.objects.select_related('user', 'quiz').order_by(
        '-score_percentage', '-completed_at'
    )[:15]

    context = {
        'top_users': top_users,
        'recent_results': recent_results,
    }
    return render(request, 'quiz/leaderboard.html', context)


@login_required
def profile(request):
    user_results = QuizResult.objects.filter(user=request.user).select_related('quiz').order_by('-completed_at')
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    context = {
        'user_results': user_results,
        'profile': profile,
    }
    return render(request, 'quiz/profile.html', context)


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            messages.success(request, f'Welcome to QuizMaster, {user.username}! 🎉')
            return redirect('home')

    return render(request, 'quiz/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}! 🚀')
                return redirect(request.GET.get('next', 'home'))
            else:
                messages.error(request, 'Invalid username or password.')

    return render(request, 'quiz/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully. See you soon!')
    return redirect('home')
