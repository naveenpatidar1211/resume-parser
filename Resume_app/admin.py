from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin
from .models import User,Resume, StripeCustomer
from django.contrib.auth.forms import UserChangeForm

class UserAdmin(BaseUserAdmin):
   form = UserChangeForm

   add_fieldsets = (
       (None, {
           'classes': ('wide', ),
           'fields': ('email', 'password1', 'password2'),
       }),
   )
   list_display = ['email', 'first_name', 'last_name', 'is_staff', 'native_name', 'phone_no','cv_count','company_name','resume_logo']
   search_fields = ('email', 'first_name', 'last_name')
   ordering = ('email', )
admin.site.register(User, UserAdmin)


admin.site.register(Resume)

class SubscribeAdmin(admin.ModelAdmin):
   list_display = ['user', 'start_date', 'planname', 'end_date', 'cv_limit']
admin.site.register(StripeCustomer, SubscribeAdmin)
   
