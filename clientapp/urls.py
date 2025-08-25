from django.contrib import admin
from django.urls import path,include
from clientapp.views import home, signup, login_api, logout_api, scrap_post, job_status

urlpatterns = [
    # path("admin/", admin.site.urls),
    path("home/",home,name='home'),
    path('signup/', signup, name='signup'),
    path('login/', login_api, name='login'),
    path('logout/', logout_api, name='logout'),
    path('scrap_data/',scrap_post, name='scrap_post'),
    path('job_status/<job_id>/',job_status, name="jobstatus")
]