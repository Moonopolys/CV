from django.urls import path
from .views import ResumeView, ProjectsByCategoryView

urlpatterns = [
    path("", ResumeView.as_view(), name="home"),
    path("category/<int:category_id>/", ProjectsByCategoryView.as_view(), name="projects_by_category"),

]
