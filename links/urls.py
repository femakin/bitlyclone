from django.urls import path
from .views import index, create_link, root_link

urlpatterns = [
    path('', index, name='home'),
    path('create/', create_link, name='create-link'),
    path('<slug:link_slug>/', root_link, name='root-link'),
]
