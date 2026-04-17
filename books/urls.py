from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_books),

    path('upload/', views.upload_books),

    path('summary/<int:id>/', views.get_summary),
    path('recommend/<int:id>/', views.get_recommendation),

    path('genre/<int:id>/', views.get_genre),   # ✅ ADD THIS

    path('ask/', views.ask_question),

    path('<int:id>/', views.get_book),  # ⚠️ KEEP THIS LAST
]