from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Category, Quiz, Question, Choice, Result
from django.http import JsonResponse

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'quiz_app/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'quiz_app/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def index(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quiz_app/index.html', {'quizzes': quizzes})

@login_required
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.all()
    if request.method == 'POST':
        score = 0
        for question in questions:
            selected_choice_id = request.POST.get(f'question_{question.id}')
            if selected_choice_id:
                choice = Choice.objects.get(id=selected_choice_id)
                if choice.is_correct:
                    score += 1
        
        result = Result.objects.create(
            user=request.user,
            quiz=quiz,
            score=score,
            total_questions=questions.count()
        )
        return redirect('result_detail', result_id=result.id)

    return render(request, 'quiz_app/take_quiz.html', {'quiz': quiz, 'questions': questions})

@login_required
def result_detail(request, result_id):
    result = get_object_or_404(Result, id=result_id, user=request.user)
    return render(request, 'quiz_app/result_detail.html', {'result': result})

@login_required
def dashboard(request):
    results = Result.objects.filter(user=request.user).order_by('-completed_at')
    return render(request, 'quiz_app/dashboard.html', {'results': results})
