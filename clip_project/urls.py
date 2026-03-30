from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('billing/', include('billing.urls')),
    path('assets/', include('assets.urls')),
    path('captions/', include('captions.urls')),
    path('editor/', include('editor.urls')),
    path('uploads/', include('uploads.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)