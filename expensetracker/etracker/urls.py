from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_expense, name='add_expense'),
   path('list/',views.expense_list,name='list'),

]