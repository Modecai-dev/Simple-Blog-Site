"""
URL configuration for smb project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from app.views import homePage, addPage, categoryPage, viewPage, editPage, deletePage

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', homePage),
    path('add', addPage),
    path('category/<int:category_id>/', categoryPage),
    path('view/<int:post_id>/', viewPage),
    path('edit/<int:post_id>/', editPage),
    path('delete/<int:post_id>/', deletePage)
]
