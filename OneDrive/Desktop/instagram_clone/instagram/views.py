from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Post, Follow, Comment, Notification, PostMedia
from account.models import Profile


@login_required
def home(request):
    posts = Post.objects.all().order_by("-created")
    notifications_count = Notification.objects.filter(receiver=request.user, is_read=False).count()
    user_profile = Profile.objects.filter(user=request.user).first()
    
    following_users = Follow.objects.filter(follower=request.user).values_list('following', flat=True)
    
    return render(request, 'home.html', {
        "posts": posts,
        "notifications_count": notifications_count,
        "user_profile": user_profile,
        "following_users": following_users
    })


@login_required
def profile(request, username):
    user = get_object_or_404(User, username=username)
    profile = Profile.objects.get(user=user)

    posts = Post.objects.filter(user=user).order_by("-created")

    followers_qs = Follow.objects.filter(following=user)  # who follow this user
    following_qs = Follow.objects.filter(follower=user)   # whom this user follows

    followers_list = [f.follower for f in followers_qs]
    following_list = [f.following for f in following_qs]

    followers_count = followers_qs.count()
    following_count = following_qs.count()

    is_following = Follow.objects.filter(follower=request.user, following=user).exists()

    return render(request, "profile.html", {
        "profile_user": user,
        "profile": profile,
        "posts": posts,
        "followers_count": followers_count,
        "following_count": following_count,
        "followers_list": followers_list,
        "following_list": following_list,
        "is_following": is_following
    })


@login_required
def follow_user(request, username):
    user_to_follow = get_object_or_404(User, username=username)
    if request.user != user_to_follow:
        Follow.objects.get_or_create(follower=request.user, following=user_to_follow)
        Notification.objects.create(sender=request.user, receiver=user_to_follow, type="follow")
    return redirect("profile", username=username)


@login_required
def unfollow_user(request, username):
    user_to_unfollow = get_object_or_404(User, username=username)
    Follow.objects.filter(follower=request.user, following=user_to_unfollow).delete()
    return redirect("profile", username=username)


@login_required
def create_post(request):
    if request.method == "POST":
        images = request.FILES.getlist("images")
        videos = request.FILES.getlist("videos")
        caption = request.POST.get("caption")

        if not images and not videos:
           return redirect("create_post")

        post = Post.objects.create(user=request.user, caption=caption)
        
        for idx, img in enumerate(images):
            PostMedia.objects.create(post=post, image=img, order=idx)
        
        for idx, vid in enumerate(videos, start=len(images)):
            PostMedia.objects.create(post=post, video=vid, order=idx)
        
        return redirect("home")

    return render(request,'create_post.html')



@login_required
def like_post(request, post_id):
    from django.http import JsonResponse
    post = get_object_or_404(Post, id=post_id)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
        liked = False
    else:
        post.likes.add(request.user)
        Notification.objects.create(sender=request.user, receiver=post.user, post=post, type="like")
        liked = True

    return JsonResponse({"liked": liked, "likes_count": post.likes.count()})


@login_required
def comment_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        text = request.POST.get("text")
        comment = Comment.objects.create(user=request.user, post=post, text=text)
        Notification.objects.create(sender=request.user, receiver=post.user, post=post, comment=comment, type="comment")

    return redirect("home")


@login_required
def notifications(request):
    notes = Notification.objects.filter(receiver=request.user).order_by("-created")
    notes.update(is_read=True)
    return render(request, 'notifications.html', {"notes": notes})


@login_required
def update_profile_pic(request):
    if request.method == "POST" and request.FILES.get("profile_pic"):
        profile = Profile.objects.get(user=request.user)
        profile.profile_pic = request.FILES["profile_pic"]
        profile.save()
    return redirect("profile", username=request.user.username)
