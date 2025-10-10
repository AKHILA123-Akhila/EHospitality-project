from django.contrib import admin
from .models import User, Facility, Appointment, Prescription

# -------------------------------
# 👥 USER ADMIN
# -------------------------------
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'is_active', 'is_staff')
    list_filter = ('role', 'is_active', 'is_staff')
    search_fields = ('username', 'email')
    ordering = ('username',)
    list_display_links = ('username',)
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Role Info', {'fields': ('role',)}),
    )

# -------------------------------
# 🏥 FACILITY ADMIN
# -------------------------------
@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'location')
    search_fields = ('name', 'department', 'location')
    ordering = ('name',)

# -------------------------------
# 📅 APPOINTMENT ADMIN
# -------------------------------
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'patient', 'date', 'time', 'department', 'status')
    list_filter = ('status', 'department', 'date')
    search_fields = ('doctor__username', 'patient__username')
    ordering = ('-date', 'time')
    list_display_links = ('doctor', 'patient')
    readonly_fields = ('doctor', 'patient', 'date', 'time')

# -------------------------------
# 💊 PRESCRIPTION ADMIN
# -------------------------------
@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'date')
    search_fields = ('patient__username', 'doctor__username')
    ordering = ('-date',)
    list_filter = ('date',)
    list_display_links = ('patient', 'doctor')
