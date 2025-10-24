from django.contrib import admin

from applications.security.models import *

admin.site.register(User)
admin.site.register(Module)
admin.site.register(Profile)
admin.site.register(ProfileModule)
admin.site.register(UserProfile)
admin.site.register(Functionality)
admin.site.register(ProfileFunctionality)
admin.site.register(Menu)

