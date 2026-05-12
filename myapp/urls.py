from django.urls import path
from.import views

app_name = 'myapp'

urlpatterns = [
    path('', views.home, name='home'),
    path('result', views.result, name='result'),
    path("index", views.index, name="index"),
    path("performance", views.performance, name="performance"),
    path("chart", views.chart, name="chart"),
    path("register", views.register, name="register"),
    path("login", views.login, name="login"),
]
