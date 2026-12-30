from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render

from .models import Feedback


def home(request):
    error = None
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}! You are logged in.")
            return redirect("pages:home")
        error = "Invalid username or password."

    context = {
        "page_title": "Home",
        "welcome_message": "Welcome to our Django class site.",
        "error": error,
    }
    return render(request, "pages/home.html", context)


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            messages.error(request, "Please enter both a username and password.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, f"Username '{username}' is already taken. Please choose another.")
        else:
            User.objects.create_user(username=username, password=password)
            messages.success(request, f"Account created successfully for '{username}'! You can now log in.")

    return redirect("pages:home")


def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "You have been logged out.")
    return redirect("pages:home")


def about(request):
    context = {"page_title": "About", "course_name": "Django Foundations"}
    return render(request, "pages/about.html", context)


def feedback(request):
    valid_ratings = {choice[0] for choice in Feedback.RATING_CHOICES}
    valid_understanding = {choice[0] for choice in Feedback.UNDERSTANDING_CHOICES}
    valid_topics = {choice[0] for choice in Feedback.TOPIC_CHOICES}

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        rating_raw = request.POST.get("rating", "")
        ease_of_understanding = request.POST.get("ease_of_understanding", "")
        favorite_topic = request.POST.get("favorite_topic", "")
        comments = request.POST.get("comments", "").strip()

        try:
            rating = int(rating_raw)
        except ValueError:
            rating = None

        if (
            not name
            or rating not in valid_ratings
            or ease_of_understanding not in valid_understanding
            or favorite_topic not in valid_topics
        ):
            messages.error(request, "Please answer all required feedback questions.")
        else:
            Feedback.objects.create(
                name=name,
                email=email,
                rating=rating,
                ease_of_understanding=ease_of_understanding,
                favorite_topic=favorite_topic,
                comments=comments,
            )
            messages.success(request, "Feedback saved! Thank you for your response.")
            return redirect("pages:feedback")

    context = {
        "page_title": "Feedback",
        "rating_choices": Feedback.RATING_CHOICES,
        "understanding_choices": Feedback.UNDERSTANDING_CHOICES,
        "topic_choices": Feedback.TOPIC_CHOICES,
        "feedback_count": Feedback.objects.count(),
    }
    return render(request, "pages/feedback.html", context)
