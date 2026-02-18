from django.contrib import admin
from django.urls import path
from app.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('polls/', home),   # ← ВОТ ЭТОГО У ТЕБЯ НЕ БЫЛО
]
