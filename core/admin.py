from django.contrib import admin
from .models import Quiz, Question, Choice, Submission, Answer

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3

class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ('text', 'quiz', 'question_type')
    list_filter = ('quiz', 'question_type')

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    show_change_link = True

class QuizAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]

class AnswerInline(admin.TabularInline):
    model = Answer
    readonly_fields = ('question', 'answer_text', 'selected_choice')
    extra = 0

class SubmissionAdmin(admin.ModelAdmin):
    inlines = [AnswerInline]
    readonly_fields = ('quiz', 'submitted_at')
    list_display = ('quiz', 'submitted_at')

admin.site.register(Quiz, QuizAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Submission, SubmissionAdmin)
