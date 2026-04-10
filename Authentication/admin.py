from django.contrib import admin
from .models import *

from django import forms

class ASCCredentialAdmin(admin.ModelAdmin):
    list_display = ('asc_code', 'username', 'created_at')

admin.site.register(LoginUser)
admin.site.register(LoginRole)
admin.site.register(ASCCredential, ASCCredentialAdmin)





