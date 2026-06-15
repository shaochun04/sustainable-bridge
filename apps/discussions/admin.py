from django.contrib import admin

from .models import DiscussionReply, DiscussionThread

admin.site.register(DiscussionThread)
admin.site.register(DiscussionReply)
