from django.contrib import admin
from .models import Post, Follow, Comment, Notification, PostMedia

class PostMediaInline(admin.TabularInline):
    model = PostMedia
    extra = 1

admin.site.register(Post)
admin.site.register(PostMedia)
admin.site.register(Follow)
admin.site.register(Comment)
admin.site.register(Notification)
