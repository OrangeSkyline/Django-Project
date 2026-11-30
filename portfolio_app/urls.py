from django.urls import path
from . import views

urlpatterns = [
    path("", views.portfolio, name="portfolio_list"),
    path("home/", views.portfolio, name="portfolio_list"),
    path("students/", views.StudentListView.as_view(), name="student_list"),
    path("students/<int:pk>/", views.StudentDetailView.as_view(), name="student_detail"),
    path('students/create/', views.StudentCreateView.as_view(), name='student_create'),
    path('students/<int:pk>/update/', views.StudentUpdateView.as_view(), name='student_update'),
    path('students/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='student_delete'),
    path("portfolios/<int:pk>/", views.PortfolioDetailView.as_view(), name="portfolio_detail"),
    path('students/<int:pk>/portfolios/create/', views.PortfolioCreateView.as_view(), name='portfolio_create'),
    path('portfolios/<int:pk>/update/', views.PortfolioUpdateView.as_view(), name='portfolio_update'),
    path('portfolios/<int:pk>/delete/', views.PortfolioDeleteView.as_view(), name='portfolio_delete'),
    path("projects/<int:pk>/", views.ProjectDetailView.as_view(), name="project_detail"),
    path("portfolios/<int:pk>/projects/create/", views.ProjectCreateView.as_view(), name="project_create"),
    path("projects/<int:pk>/update/", views.ProjectUpdateView.as_view(), name="project_update"),
    path("projects/<int:pk>/delete/", views.ProjectDeleteView.as_view(), name="project_delete"),
    path("admin/", views.index, name="admin"),
    
]