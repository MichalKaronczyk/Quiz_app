from django.shortcuts import render, get_object_or_404, redirect
from .models import Quiz, Question, Choice, Submission, Answer

def quiz_view(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    if request.method == 'POST':
        submission = Submission.objects.create(quiz=quiz)
        for question in quiz.questions.all():
            answer_text = request.POST.get(f'question_{question.id}_text')
            choice_id = request.POST.get(f'question_{question.id}_choice')
            
            if question.question_type == 'text':
                Answer.objects.create(submission=submission, question=question, answer_text=answer_text)
            elif question.question_type == 'choice':
                if choice_id:
                    choice = Choice.objects.get(pk=choice_id)
                    Answer.objects.create(submission=submission, question=question, selected_choice=choice)
        return redirect('quiz_success')
        
    return render(request, 'core/quiz_form.html', {'quiz': quiz})

def quiz_success(request):
    return render(request, 'core/quiz_success.html')
