from django.contrib import admin
from .models import Feedback


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("name", "rating", "ease_of_understanding", "favorite_topic", "submitted_at")
    list_filter = ("rating", "ease_of_understanding", "favorite_topic")
    search_fields = ("name", "email", "comments")
