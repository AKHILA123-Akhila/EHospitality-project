from django.contrib import admin
from django.urls import path, include
from doctor import views as doctor_views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', doctor_views.home_page, name='home'),
    path('admin/', admin.site.urls),
    path('doctor/', include('doctor.urls')),
    path('patient/', include(('patient.urls', 'patient'), namespace='patient')),
    path('admin_panel/', include('admin_panel.urls'))
]

