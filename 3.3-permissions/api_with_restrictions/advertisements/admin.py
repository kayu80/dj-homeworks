from django.contrib import admin
from rest_framework.authtoken.admin import TokenAdmin
from rest_framework.authtoken.models import Token

from advertisements.models import Advertisement, Favorite

admin.site.register(Advertisement)
admin.site.register(Favorite)

TokenAdmin.raw_id_fields = ('user',)
