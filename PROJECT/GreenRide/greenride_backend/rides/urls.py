from django.urls import path
from django.views.generic import TemplateView
from .views import RegisterView, LoginView, RideListCreateView, BookingView

urlpatterns = [
    path('', TemplateView.as_view(template_name='index.html'), name='frontend'),
    path('register', RegisterView.as_view(), name='register'),
    path('login', LoginView.as_view(), name='login'),
    path('rides', RideListCreateView.as_view(), name='rides'),
    path('book', BookingView.as_view(), name='book'),
    path('bookings', BookingView.as_view(), name='bookings'),
]
