from django.urls import path, include


app_name = 'accounts'
urlpatterns = [
    # Defaults auth urls
    path('', include('django.contrib.auth.urls'))
]