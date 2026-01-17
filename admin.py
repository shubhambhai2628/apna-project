from django.contrib import admin
from .models import Category, Quiz, Question, Choice, Result

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4

class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]

class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'time_limit', 'total_questions')
    list_filter = ('category',)

admin.site.register(Category)
admin.site.register(Quiz, QuizAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Result)
