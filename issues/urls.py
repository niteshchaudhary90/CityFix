from django.urls import path
from . import views

app_name = 'issues'

urlpatterns = [
    # Home & Map
    path('', views.home_view, name='home'),
    path('map/', views.map_view, name='map_view'),

    # Citizen Issue actions
    path('issues/report/', views.report_issue_view, name='report_issue'),
    path('issues/my-issues/', views.my_issues_view, name='my_issues'),
    path('issues/<int:issue_id>/', views.issue_detail_view, name='issue_detail'),
    path('issues/<int:issue_id>/delete/', views.delete_issue_view, name='delete_issue'),

    # Citizen Dashboard
    path('citizen/dashboard/', views.dashboard_view, name='dashboard'),
    path('citizen/edit-profile/', views.edit_profile_view, name='edit_profile'),

    # Authority Dashboard
    path('dashboard/', views.authority_dashboard_view, name='authority_dashboard'),
    path('dashboard/issue/<int:issue_id>/', views.authority_issue_detail_view, name='authority_issue_detail'),
    path('dashboard/issue/<int:issue_id>/update/', views.update_issue_status_view, name='update_issue_status'),
    path('dashboard/issue/<int:issue_id>/approve/', views.approve_issue_view, name='approve_issue'),
path('dashboard/issue/<int:issue_id>/reject/', views.reject_issue_view, name='reject_issue'),

    # Notifications
    path('notifications/', views.notifications_view, name='notifications'),
    path('notifications/<int:notification_id>/read/', views.mark_notification_read_view, name='mark_read'),
    path('notifications/clear/', views.clear_notifications_view, name='clear_notifications'),
]