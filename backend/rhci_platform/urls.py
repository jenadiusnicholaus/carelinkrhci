"""
URL configuration for rhci_platform project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from core.views import home, about, howitworks, donate
from apps.users.views import user_login
from apps.beneficiaries.views import home as beneficiaries_home, patient_detail
from apps.donations.views import make_donation

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', beneficiaries_home, name='home'),
    path('about', about, name='about'),
    path('howitworks', howitworks, name='howitworks'),
    path('donate', donate, name='donate'),
    path('login', user_login, name='login'),
    path('patient/<uuid:patient_id>/', patient_detail, name='patient_detail'),
    path('donate/<uuid:case_id>/', make_donation, name='make_donation'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
