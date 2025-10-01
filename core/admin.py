# core/admin.py
from django.contrib import admin, messages
from django.utils.html import format_html
from .models import (
    Product, Spec, PriceTier, UseCase,
    TeamMember, LiveSession, PlayerStat
)

# ---------- Inlines ----------
class SpecInline(admin.TabularInline):
    model = Spec
    extra = 1
    fields = ("order", "name", "value")
    ordering = ("order", "id")

class PriceTierInline(admin.TabularInline):
    model = PriceTier
    extra = 1
    fields = ("name", "price_usd", "is_most_popular", "features")
    classes = ("collapse",)

class UseCaseInline(admin.TabularInline):
    model = UseCase
    extra = 1
    fields = ("title", "body")
    classes = ("collapse",)

class PlayerStatInline(admin.TabularInline):
    model = PlayerStat
    extra = 0
    fields = ("nickname", "progress", "updated_at")
    readonly_fields = ("updated_at",)
    ordering = ("-progress",)

# ---------- ModelAdmins ----------
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "tagline_short", "release_date")
    list_display_links = ("name",)
    search_fields = ("name", "slug", "tagline", "description")
    prepopulated_fields = {"slug": ("name",)}
    inlines = (SpecInline, PriceTierInline, UseCaseInline)
    fieldsets = (
        ("Información básica", {"fields": ("name", "slug", "tagline", "description")}),
        ("Medios y fechas", {"fields": ("hero_image", "release_date")}),
    )

    @admin.display(description="Tagline")
    def tagline_short(self, obj: Product):
        return (obj.tagline[:60] + "…") if obj.tagline and len(obj.tagline) > 60 else obj.tagline

@admin.register(Spec)
class SpecAdmin(admin.ModelAdmin):
    list_display = ("product", "order", "name", "value")
    list_filter = ("product",)
    search_fields = ("name", "value", "product__name")
    ordering = ("product", "order", "id")

@admin.register(PriceTier)
class PriceTierAdmin(admin.ModelAdmin):
    list_display = ("product", "name", "price_usd", "is_most_popular_col")
    list_filter = ("product", "is_most_popular")
    search_fields = ("name", "product__name")
    ordering = ("product", "price_usd")

    @admin.display(description="Destacado", boolean=True)
    def is_most_popular_col(self, obj: PriceTier):
        return obj.is_most_popular

@admin.register(UseCase)
class UseCaseAdmin(admin.ModelAdmin):
    list_display = ("product", "title", "body_short")
    list_filter = ("product",)
    search_fields = ("title", "body", "product__name")
    ordering = ("product", "id")

    @admin.display(description="Descripción")
    def body_short(self, obj: UseCase):
        return (obj.body[:60] + "…") if obj.body and len(obj.body) > 60 else obj.body

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "photo_preview")
    search_fields = ("name", "role", "bio")
    ordering = ("name",)

    @admin.display(description="Foto")
    def photo_preview(self, obj: TeamMember):
        if not obj.photo:
            return "-"
        return format_html('<img src="{}" style="height:40px;border-radius:6px;"/>', obj.photo)

@admin.register(LiveSession)
class LiveSessionAdmin(admin.ModelAdmin):
    list_display = ("id", "active", "started_at", "players_count", "top_player")
    list_filter = ("active", "started_at")
    date_hierarchy = "started_at"
    inlines = (PlayerStatInline,)
    actions = ("marcar_inactiva",)

    @admin.display(description="Jugadores")
    def players_count(self, obj: LiveSession):
        return obj.players.count()

    @admin.display(description="Top jugador")
    def top_player(self, obj: LiveSession):
        p = obj.players.order_by("-progress").first()
        return f"{p.nickname} ({p.progress}%)" if p else "-"

    @admin.action(description="Marcar sesión como inactiva")
    def marcar_inactiva(self, request, queryset):
        updated = queryset.update(active=False)
        self.message_user(request, f"{updated} sesión(es) marcadas como inactivas.", level=messages.SUCCESS)

@admin.register(PlayerStat)
class PlayerStatAdmin(admin.ModelAdmin):
    list_display = ("nickname", "progress", "session", "updated_at")
    list_filter = ("session",)
    search_fields = ("nickname", "session__id")
    ordering = ("-updated_at", "-progress")
    readonly_fields = ("updated_at",)
