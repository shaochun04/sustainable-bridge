from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("apps.accounts.urls")),
    path("books/", include("apps.catalog.urls")),
    path("loans/", include("apps.loans.urls")),
    path("discussions/", include("apps.discussions.urls")),
    path("support/", include("apps.support.urls")),
    path("analytics/", include("apps.analytics.urls")),
    path("", include("apps.core.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

