"""
URL configuration for campus_book_exchange project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path,include
from django.http import HttpResponse

def test_view(request):  # 临时测试视图
    return HttpResponse("路由测试成功！", status=200)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('admin/', admin.site.urls),  # Django后台路由
    #path('api/', include('booktrade.urls')),  # 把/api/开头的请求转交给booktrade应用
]
