from django.urls import path
from home import views
urlpatterns =[
    path('',views.home,name='home'),
    path('support/',views.supportpage,name='support'),
    path('games/',views.gamespage,name='games')
]

