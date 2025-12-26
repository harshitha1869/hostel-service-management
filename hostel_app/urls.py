from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_page, name='login'),
    path('signup/', views.multi_signup, name='signup'),

    # Student
    path('dashboard/', views.dashboard, name='dashboard'),
    path('history/', views.history, name='history'),
    path('qr/', views.qr_page, name='qr'),
    path('request/', views.request_page, name='request'),
    path('circular/', views.circular_page, name='circular'),

    # QR Scan
    path('scan-qr/', views.scan_qr_page, name='scan_qr'),
    path('process-student/<str:student_id>/', views.process_student, name='process_student'),

    # Hostel Admin
    path('hostel-admin-login/', views.hostel_admin_login, name='hostel_admin_login'),
    path('hostel-admin-dashboard/', views.hostel_admin_dashboard, name='hostel_admin_dashboard'),
    path('approve/<int:id>/', views.approve_request, name='approve_request'),
    path('reject/<int:id>/', views.reject_request, name='reject_request'),

    # Mess Admin
    path('mess-admin-login/', views.mess_admin_login, name='mess_admin_login'),
    path('mess-admin-dashboard/', views.mess_admin_dashboard, name='mess_admin_dashboard'),
    path('mess-admin/', views.mess_admin, name='mess_admin'),
    path('update-status/<int:id>/', views.update_request_status, name='update_status'),
]
