from django.contrib import admin

from askit.models import Thread, Message


class MessagesInline(admin.TabularInline):
    model = Message
    extra = 0
    readonly_fields = ['created']
    fields = ['role', 'content', 'created']


@admin.register(Thread)
class ThreadAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'created']
    list_filter = ['user']
    search_fields = ['id']
    readonly_fields = ['id', 'created']
    fields = ['id', 'created', 'user']
    inlines = [MessagesInline]


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['thread', 'role', 'content', 'created']
    list_filter = ['role', 'thread__user', 'created']
    search_fields = ['thread__id', 'content']
    readonly_fields = ['thread', 'created']
    fields = ['role', 'content', 'created']
