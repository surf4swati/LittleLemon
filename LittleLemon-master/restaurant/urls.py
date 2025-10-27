from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    # Static HTML home page served by Django
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    # API
    path('api/', include('api.urls')),
]
