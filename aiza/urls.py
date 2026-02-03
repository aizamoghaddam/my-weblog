from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls', namespace='home')),
    path('about/', include('about.urls', namespace='about')),
    path('work/', include('work.urls', namespace='work')),
    path('contact/', include('contact.urls', namespace='contact')),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('chatroom/', include('chatroom.urls', namespace='chatroom'))
]+ static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
