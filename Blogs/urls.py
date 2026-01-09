from django.urls import path
from . import views

urlpatterns = [
    path("allposts",views.Blogsposts),
    # path('',views.Home_page),
    # path('Pythonintro',views.python_Intro),
    # path('Djangobasics',views.dJangoBasic),
    path('allposts/<int:blog>',views.BlogPostNumber),
    path('allposts/<str:blog>',views.Blogpost) 
    
    # path('posts/<parm>', views.App),
    # path('url/<element>',views.Site)
    ]

