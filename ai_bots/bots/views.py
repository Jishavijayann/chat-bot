from django.shortcuts import render
from .ai_service import get_ai_answer  # helper file for AI API

# ---------------- Home ----------------
def home(request):
    return render(request, "home.html")


# ---------------- Assignment 6: Study Buddy Bot ----------------
def study_buddy(request):
    response = ""
    if request.method == "POST":
        q = request.POST.get("doubt", "")
        if q:
            # Call AI model
            response = get_ai_answer(f"Answer this question clearly: {q}")
    return render(request, "study_buddy.html", {"response": response})


# ---------------- Assignment 7: Prompt Designer & Output Comparison Bot ----------------
def prompt_bot(request):
    output1 = ""
    output2 = ""

    if request.method == "POST":
        topic = request.POST.get("topic", "")
        if topic:
            # Generate 2 AI outputs for comparison
            output1 = get_ai_answer(f"Explain {topic} in simple words.")
            output2 = get_ai_answer(f"Explain {topic} with example and details.")
    
    return render(request, "prompt_bot.html", {
        "output1": output1,
        "output2": output2
    })


# ---------------- Assignment 8: AI Output Critic Bot ----------------
def critic_bot(request):
    result = ""

    if request.method == "POST":
        answer = request.POST.get("ai_answer", "")
        if answer:
            # Evaluate AI answer
            result = get_ai_answer(f"Evaluate this answer: {answer} and give feedback as Excellent / Good / Needs Improvement")
    
    return render(request, "critic_bot.html", {"result": result})
