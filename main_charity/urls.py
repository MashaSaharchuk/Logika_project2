from django.urls import path
from . import views

urlpatterns = [
    path('offer-help/', views.offer_help_view, name='offer_help'),
    path('create-help/', views.create_help_view, name='create_help'),
    path('request-help/', views.request_help_view, name='request_help'),
    path('create-request/', views.create_request_help_view, name='create_request_help'),
    path('mark-helped/<int:pk>/', views.mark_helped_view, name='mark_helped'),
    path('offer/<int:offer_id>/edit/', views.edit_offer_view, name='edit_offer'),
    path('offer/<int:offer_id>/delete/', views.delete_offer_view, name='delete_offer'),
    path('news/', views.news_list, name='news_list'),
    path('news/', views.news_list, name='news_list'),
    path('news/create/', views.news_create, name='news_create'),
    path('news/edit/<int:pk>/', views.news_edit, name='news_edit'),
    path('news/delete/<int:pk>/', views.news_delete, name='news_delete'),
    path('', views.home_view, name='home'),
]