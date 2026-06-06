from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('microgrid/', include('microgrid_config.urls')),
    path('cyber-network/', include('cyber_network.urls')),
    path('threats/', include('threat_scenarios.urls')),
    path('monitoring/', include('data_monitoring.urls')),
    path('analysis/', include('analysis.urls')),
    path('security/', include('security_mgmt.urls')),
    path('reports/', include('reports.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)