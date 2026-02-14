from django.urls import path
from . import views

urlpatterns = [
    path('profile/<str:username>/',views.profile,name="profile"),
    path('follow/<str:username>/',views.follow_user,name="follow_user"),
    path('unfollow/<str:username>/',views.unfollow_user,name="unfollow_user"),
    path('like/<int:post_id>/',views.like_post,name="like_post"),
    path('create_post/',views.create_post,name="create_post"),
    path('comment/<int:post_id>/',views.comment_post,name="comment_post"),
    path('notifications/',views.notifications,name="notifications"),
    path('update_profile_pic/',views.update_profile_pic,name="update_profile_pic"),
]
    