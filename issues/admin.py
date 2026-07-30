from django.contrib import admin
from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin
from .models import Category, Issue, StatusUpdate, Notification


# ── Unregister default User ──
admin.site.unregister(User)


# ── Custom User Admin ──
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = [
        'username', 'email', 'first_name', 'last_name',
        'get_role', 'is_active', 'date_joined'
    ]
    list_filter = ['is_staff', 'is_superuser', 'is_active']
    search_fields = ['username', 'email', 'first_name', 'last_name']

    def get_role(self, obj):
        if obj.is_superuser:
            return '👑 Admin (CEO)'
        elif obj.is_staff:
            return '🛡️ Authority (Employee)'
        else:
            return '👤 Citizen (User)'
    get_role.short_description = 'Role'

    # When creating authority account — only show needed fields
    fieldsets = (
        ('Login Info', {
            'fields': ('username', 'password')
        }),
        ('Personal Info', {
            'fields': ('first_name', 'last_name', 'email')
        }),
        ('Role & Access', {
            'fields': ('is_active', 'is_staff', 'is_superuser'),
            'description': (
                '✅ is_staff = ON → Authority (Employee)\n'
                '✅ is_superuser = ON → Admin (CEO)\n'
                '❌ Both OFF → Normal Citizen'
            )
        }),
        ('Important Dates', {
            'fields': ('last_login', 'date_joined'),
            'classes': ('collapse',)
        }),
    )

    add_fieldsets = (
        ('Create New Account', {
            'classes': ('wide',),
            'fields': (
                'username', 'email',
                'first_name', 'last_name',
                'password1', 'password2',
                'is_staff', 'is_active'
            ),
            'description': (
                '💡 Tick "is_staff" to make this an Authority account!'
            )
        }),
    )


# ── Category Admin ──
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'issue_count']
    search_fields = ['name']

    def issue_count(self, obj):
        count = obj.issue_set.count()
        return f'{count} issues'
    issue_count.short_description = 'Total Issues'


# ── Issue Admin ──
@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = [
        'title', 'category', 'reported_by',
        'get_status_badge', 'created_at'
    ]
    list_filter = ['status', 'category', 'created_at']
    search_fields = ['title', 'description', 'reported_by__username']
    readonly_fields = ['created_at', 'updated_at', 'reported_by']
    date_hierarchy = 'created_at'

    def get_status_badge(self, obj):
        colors = {
            'pending': '🔴 Pending',
            'in_progress': '🟡 In Progress',
            'resolved': '🟢 Resolved',
        }
        return colors.get(obj.status, obj.status)
    get_status_badge.short_description = 'Status'

    fieldsets = (
        ('Issue Info', {
            'fields': ('title', 'category', 'description', 'photo')
        }),
        ('Location', {
            'fields': ('latitude', 'longitude'),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('status',)
        }),
        ('Reporter Info', {
            'fields': ('reported_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


# ── Status Update Admin ──
@admin.register(StatusUpdate)
class StatusUpdateAdmin(admin.ModelAdmin):
    list_display = ['issue', 'new_status', 'updated_by', 'timestamp']
    list_filter = ['new_status', 'timestamp']
    readonly_fields = ['timestamp']


# ── Notification Admin ──
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'get_short_message', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['user__username', 'message']
    actions = ['mark_all_read']

    def get_short_message(self, obj):
        return obj.message[:60] + '...' if len(obj.message) > 60 else obj.message
    get_short_message.short_description = 'Message'

    def mark_all_read(self, request, queryset):
        queryset.update(is_read=True)
        self.message_user(request, '✅ Marked as read!')
    mark_all_read.short_description = 'Mark selected as read'


# ── Admin Site Header ──
admin.site.site_header = '🏙️ CityFix Administration'
admin.site.site_title = 'CityFix Admin'
admin.site.index_title = 'Welcome to CityFix Admin Panel'

from django.contrib.admin.models import LogEntry
from django.contrib import admin

@admin.register(LogEntry)
class LogEntryAdmin(admin.ModelAdmin):
    list_display = (
        "action_time",
        "user",
        "content_type",
        "object_repr",
        "action_flag",
    )

    actions = ["delete_selected_logs"]

    @admin.action(description="🗑 Delete Selected Recent Actions")
    def delete_selected_logs(self, request, queryset):
        queryset.delete()