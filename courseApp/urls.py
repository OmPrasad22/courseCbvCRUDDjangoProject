from django.urls import path
from courseApp import views

urlpatterns = [
    path('', views.CourseListView.as_view(), name="Course_List"),
    path('create/', views.CourseCreateView.as_view(), name="Add_Course"),
    path('detail/<int:pk>/', views.CourseDetailView.as_view(), name="Course_Detail"),
    path('update/<int:pk>/', views.CourseUpdateView.as_view(), name="Update_Course"),
    path('delete/<int:pk>/', views.CourseDeleteView.as_view(), name="Delete_Course")
]
