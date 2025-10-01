from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from core.views import ProductViewSet, TeamViewSet, PlayerStatViewSet, LiveSessionViewSet


router = DefaultRouter()
router.register(r"products", ProductViewSet, basename="product")
router.register(r"team", TeamViewSet, basename="team")
router.register(r"players", PlayerStatViewSet, basename="players")
router.register(r"sessions", LiveSessionViewSet, basename="sessions")


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
]