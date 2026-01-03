from django.urls import path
from .import views


app_name = 'food'
urlpatterns =[
    path ("", views.IndexClassView.as_view(), name ="index"),

    path ("about/", views.about, name ="about"),

    path ("service/", views.service, name ="service"),

    path ("info/", views.info, name ="info"),

    path('<int:pk>/',views.FoodDetail.as_view(),name ='detail'),

    path('add/',views.CreateItem.as_view(),name="create_item"),

    path('update/<int:id>/',views.update_item,name="update_item"),

    path('delete/<int:id>/',views.delete_item,name="delete_item"),

   


    
]