from django.views import View
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView

from .models import (
    HeaderSection, Portfolio, Skill, Summary,
    Education, Experience, Category, Projects, Comment
)


class ResumeView(ListView):
    model = Projects
    template_name = "index.html"
    context_object_name = "projects"

    def get_queryset(self):
        return Projects.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["headers"] = HeaderSection.objects.all()
        context["portfolios"] = Portfolio.objects.all()
        context["skills"] = Skill.objects.all()
        context["summaries"] = Summary.objects.all()
        context["educations"] = Education.objects.all()
        context["experiences"] = Experience.objects.all()
        context["categories"] = Category.objects.all()
        context["comments"] = Comment.objects.all()
        return context


class ProjectsByCategoryView(ResumeView):
    def get_queryset(self):
        category = get_object_or_404(Category, pk=self.kwargs.get("pk"))
        return Projects.objects.filter(category=category)