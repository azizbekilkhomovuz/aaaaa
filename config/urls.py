"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from student.views import  get_products, get_detail, search_product, filter_product
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    
    path("", get_products),
    path('Prod/,<int:id>', get_detail, name="detail"),
    path("search/" , search_product , name="search_product"),
    path("filter/", filter_product, name="filter_product")

    # path('TeacherList/', teacherlist ),
    # path('TeacherGet/', teacherget),
    # path('TeacherCreate/', teachercreate)
 ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
