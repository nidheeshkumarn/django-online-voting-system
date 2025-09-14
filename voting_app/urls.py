# Create a new file: voting_app/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Auth URLs
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Main URLs
    path('', views.home_view, name='home'),
    path('elections/ongoing/', views.ongoing_elections_view, name='ongoing_elections'),
    path('elections/expired/', views.expired_elections_view, name='expired_elections'),
    path('elections/<int:election_id>/vote/', views.cast_vote_view, name='cast_vote'),
    path('elections/<int:election_id>/results/', views.election_results_view, name='election_results'),
    
    # Admin URL
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
]