from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Thêm dòng này để định nghĩa trang chủ
    path('home.html', views.home, name='home'), #trang home
    path('sp.html', views.sp, name='sp'), #trang sp
     path('pk.html', views.pk, name='pk'), # trang phu kien
      path('km.html', views.km, name='km'),
    path('lh.html', views.lh, name='lh'),
]
