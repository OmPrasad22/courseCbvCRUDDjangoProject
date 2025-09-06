from django.shortcuts import render
from courseApp.models import Course
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy

# Create your views here.
class CourseListView(ListView):
    model = Course
    template_name = "courseApp/index.html"
    context_object_name = "courses"

class CourseCreateView(CreateView):
    model = Course
    template_name = "courseApp/addCourse.html"
    fields = "__all__"
    success_url = reverse_lazy("Course_List")
    
class CourseDetailView(DetailView):
    model = Course
    template_name = "courseApp/detailCourse.html"

class CourseUpdateView(UpdateView):
    model = Course
    template_name = "courseApp/addCourse.html"
    fields = "__all__"

class CourseDeleteView(DeleteView):
    model = Course
    template_name = "courseApp/confirm.html"
    success_url = reverse_lazy("Course_List")
