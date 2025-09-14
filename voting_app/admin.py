from django.contrib import admin

from .models import CustomUser, Election, Candidate, Vote

admin.site.register(CustomUser)
admin.site.register(Election)
admin.site.register(Candidate)
admin.site.register(Vote)
