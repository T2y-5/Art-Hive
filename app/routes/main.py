from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from app import db
from app.models import (
    Post, Category, Art, Preference, User, UserInfo,
    Conversation, Message, Notification, PostLike, PostComment, UserFollow
)
import os
from uuid import uuid4
from werkzeug.utils import secure_filename

main_bp = Blueprint("main", __name__)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

def get_or_create_conversation(user_a_id, user_b_id):
    low_id = min(user_a_id, user_b_id)
    high_id = max(user_a_id, user_b_id)

    convo = Conversation.query.filter_by(user1_id=low_id, user2_id=high_id).first()
    if convo:
        return convo

    convo = Conversation(user1_id=low_id, user2_id=high_id)
    db.session.add(convo)
    db.session.flush()
    return convo

def create_notification(user_id, notif_type, message, link=""):
    notif = Notification(
        user_id=user_id,
        notif_type=notif_type,
        message=message,
        link=link,
        is_read=False
    )
    db.session.add(notif)

@main_bp.route("/")
def home():
    return redirect(url_for("auth.login"))


@main_bp.route("/feed")
@login_required
def feed():
    mode = request.args.get("mode", "for_you")
    followed_category_ids = [pref.category_id for pref in current_user.preferences]

    if mode == "all" or not followed_category_ids:
        posts = Post.query.order_by(Post.post_date.desc()).all()
    else:
        posts = (
            Post.query
            .join(Art, Post.art_id == Art.art_id)
            .filter(Art.category_id.in_(followed_category_ids))
            .order_by(Post.post_date.desc())
            .all()
        )

    categories = Category.query.order_by(Category.category_name.asc()).all()
    liked_post_ids = {like.post_id for like in PostLike.query.filter_by(user_id=current_user.user_id).all()}

    return render_template(
        "main/feed.html",
        posts=posts,
        categories=categories,
        mode=mode,
        followed_category_ids=followed_category_ids,
        liked_post_ids=liked_post_ids
    )

@main_bp.route("/post/<int:post_id>/like", methods=["POST"])
@login_required
def toggle_like(post_id):
    post = Post.query.get_or_404(post_id)
    existing = PostLike.query.filter_by(user_id=current_user.user_id, post_id=post.post_id).first()

    if existing:
        db.session.delete(existing)
        db.session.commit()
        flash("Post unliked.", "success")
    else:
        db.session.add(PostLike(user_id=current_user.user_id, post_id=post.post_id))
        if post.user_id != current_user.user_id:
            create_notification(
                post.user_id,
                "like",
                f"@{current_user.username} liked your post '{post.art.title}'.",
                url_for("main.feed")
            )
        db.session.commit()
        flash("Post liked.", "success")

    return redirect(url_for("main.feed"))

@main_bp.route("/post/<int:post_id>/comment", methods=["POST"])
@login_required
def add_comment(post_id):
    post = Post.query.get_or_404(post_id)
    body = request.form.get("body", "").strip()

    if not body:
        flash("Comment cannot be empty.", "danger")
        return redirect(url_for("main.feed"))

    db.session.add(PostComment(user_id=current_user.user_id, post_id=post.post_id, body=body))

    if post.user_id != current_user.user_id:
        create_notification(
            post.user_id,
            "comment",
            f"@{current_user.username} commented on your post '{post.art.title}'.",
            url_for("main.feed")
        )

    db.session.commit()
    flash("Comment added.", "success")
    return redirect(url_for("main.feed"))

@main_bp.route("/profile")
@login_required
def profile():
    categories = Category.query.order_by(Category.category_name.asc()).all()
    followed_category_ids = [pref.category_id for pref in current_user.preferences]
    artworks = Art.query.filter_by(user_id=current_user.user_id).order_by(Art.date_uploaded.desc()).all()

    return render_template(
        "main/profile.html",
        user=current_user,
        categories=categories,
        followed_category_ids=followed_category_ids,
        artworks=artworks
    )

@main_bp.route("/profile/preferences", methods=["POST"])
@login_required
def update_preferences():
    selected = request.form.getlist("category_ids")
    Preference.query.filter_by(user_id=current_user.user_id).delete()

    for category_id in selected:
        db.session.add(Preference(user_id=current_user.user_id, category_id=int(category_id)))

    db.session.commit()
    flash("Your followed categories were updated.", "success")
    return redirect(url_for("main.profile"))

@main_bp.route("/profile/avatar", methods=["POST"])
@login_required
def upload_oc_avatar():
    avatar = request.files.get("oc_avatar")

    if not avatar or avatar.filename == "":
        flash("Please choose an avatar image.", "danger")
        return redirect(url_for("main.profile"))

    if not allowed_file(avatar.filename):
        flash("Only png, jpg, jpeg, gif, and webp are allowed.", "danger")
        return redirect(url_for("main.profile"))

    ext = avatar.filename.rsplit(".", 1)[1].lower()
    filename = f"oc_{current_user.user_id}_{uuid4().hex}.{ext}"

    upload_folder = os.path.join(current_app.root_path, "static", "uploads", "avatars")
    os.makedirs(upload_folder, exist_ok=True)

    filepath = os.path.join(upload_folder, secure_filename(filename))
    avatar.save(filepath)

    if not current_user.info:
        flash("User info record not found.", "danger")
        return redirect(url_for("main.profile"))

    current_user.info.oc_avatar_image = f"uploads/avatars/{filename}"
    db.session.commit()

    flash("OC avatar uploaded successfully.", "success")
    return redirect(url_for("main.profile"))

@main_bp.route("/upload", methods=["GET", "POST"])
@login_required
def upload():
    categories = Category.query.order_by(Category.category_name.asc()).all()

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        caption = request.form.get("caption", "").strip()
        category_id = request.form.get("category_id", "").strip()
        image = request.files.get("image")

        if not title or not description or not caption or not category_id:
            flash("Please complete all required fields.", "danger")
            return redirect(url_for("main.upload"))

        if not image or image.filename == "":
            flash("Please choose an artwork image.", "danger")
            return redirect(url_for("main.upload"))

        if not allowed_file(image.filename):
            flash("Invalid image format. Use png, jpg, jpeg, gif, or webp.", "danger")
            return redirect(url_for("main.upload"))

        ext = image.filename.rsplit(".", 1)[1].lower()
        filename = f"{uuid4().hex}.{ext}"
        upload_folder = os.path.join(current_app.root_path, "static", "uploads")
        os.makedirs(upload_folder, exist_ok=True)
        filepath = os.path.join(upload_folder, filename)
        image.save(filepath)

        image_path = f"uploads/{filename}"

        art = Art(
            user_id=current_user.user_id,
            category_id=int(category_id),
            title=title,
            description=description,
            image_path=image_path,)
        db.session.add(art)
        db.session.flush()

        db.session.add(Post(user_id=current_user.user_id, art_id=art.art_id, caption=caption))
        db.session.commit()

        flash("Artwork uploaded and posted to the feed.", "success")
        return redirect(url_for("main.feed"))

    return render_template("main/upload.html", categories=categories)





@main_bp.route("/messages")
@login_required
def messages():
    conversations = (
        Conversation.query
        .filter((Conversation.user1_id == current_user.user_id) | (Conversation.user2_id == current_user.user_id))
        .order_by(Conversation.created_at.desc())
        .all()
    )

    conversation_data = []
    for convo in conversations:
        other_user = convo.user1 if convo.user2_id == current_user.user_id else convo.user2
        last_message = Message.query.filter_by(conversation_id=convo.conversation_id).order_by(Message.sent_at.desc()).first()
        conversation_data.append({
            "conversation": convo,
            "other_user": other_user,
            "last_message": last_message
        })

    return render_template("main/messages.html", conversation_data=conversation_data)

@main_bp.route("/messages/start/<int:user_id>", methods=["POST", "GET"])
@login_required
def start_message(user_id):
    target_user = User.query.get_or_404(user_id)

    if target_user.user_id == current_user.user_id:
        flash("You cannot message yourself.", "warning")
        return redirect(url_for("main.feed"))

    convo = get_or_create_conversation(current_user.user_id, target_user.user_id)
    db.session.commit()

    return redirect(url_for("main.view_conversation", conversation_id=convo.conversation_id))

@main_bp.route("/messages/<int:conversation_id>", methods=["GET", "POST"])
@login_required
def view_conversation(conversation_id):
    convo = Conversation.query.get_or_404(conversation_id)

    if current_user.user_id not in [convo.user1_id, convo.user2_id]:
        flash("You do not have access to this conversation.", "danger")
        return redirect(url_for("main.messages"))

    other_user = convo.user1 if convo.user2_id == current_user.user_id else convo.user2

    if request.method == "POST":
        body = request.form.get("body", "").strip()

        if not body:
            flash("Message cannot be empty.", "danger")
            return redirect(url_for("main.view_conversation", conversation_id=conversation_id))

        msg = Message(conversation_id=convo.conversation_id, sender_user_id=current_user.user_id, body=body)
        db.session.add(msg)
        db.session.flush()

        create_notification(
            other_user.user_id,
            "message",
            f"@{current_user.username} sent you a message.",
            url_for("main.view_conversation", conversation_id=convo.conversation_id)
        )

        db.session.commit()
        return redirect(url_for("main.view_conversation", conversation_id=conversation_id))

    messages = Message.query.filter_by(conversation_id=convo.conversation_id).order_by(Message.sent_at.asc()).all()
    return render_template("main/conversation.html", conversation=convo, other_user=other_user, messages=messages)

@main_bp.route("/notifications")
@login_required
def notifications():
    notifications = Notification.query.filter_by(user_id=current_user.user_id).order_by(Notification.created_at.desc()).all()
    unread_count = Notification.query.filter_by(user_id=current_user.user_id, is_read=False).count()
    return render_template("main/notifications.html", notifications=notifications, unread_count=unread_count)

@main_bp.route("/notifications/read/<int:notification_id>", methods=["POST"])
@login_required
def mark_notification_read(notification_id):
    notification = Notification.query.get_or_404(notification_id)

    if notification.user_id != current_user.user_id:
        flash("You cannot modify this notification.", "danger")
        return redirect(url_for("main.notifications"))

    notification.is_read = True
    db.session.commit()
    return redirect(notification.link or url_for("main.notifications"))

@main_bp.route("/notifications/read-all", methods=["POST"])
@login_required
def mark_all_notifications_read():
    Notification.query.filter_by(user_id=current_user.user_id, is_read=False).update({"is_read": True})
    db.session.commit()
    flash("All notifications marked as read.", "success")
    return redirect(url_for("main.notifications"))

@main_bp.route("/artist/<int:user_id>")
@login_required
def artist_profile(user_id):
    artist = User.query.get_or_404(user_id)
    artworks = Art.query.filter_by(user_id=artist.user_id).order_by(Art.date_uploaded.desc()).all()
    posts = Post.query.filter_by(user_id=artist.user_id).order_by(Post.post_date.desc()).all()
    return render_template("main/artist_profile.html", artist=artist, artworks=artworks, posts=posts)

@main_bp.route("/follow/<int:user_id>", methods=["POST"])
@login_required
def follow_user(user_id):
    if user_id == current_user.user_id:
        flash("You cannot follow yourself.", "warning")
        return redirect(url_for("main.artist_profile", user_id=user_id))

    existing = UserFollow.query.filter_by(follower_id=current_user.user_id, followed_id=user_id).first()

    if not existing:
        db.session.add(UserFollow(follower_id=current_user.user_id, followed_id=user_id))
        create_notification(
            user_id,
            "follow",
            f"@{current_user.username} followed you.",
            url_for("main.artist_profile", user_id=current_user.user_id)
        )
        db.session.commit()

    return redirect(url_for("main.artist_profile", user_id=user_id))

@main_bp.route("/unfollow/<int:user_id>", methods=["POST"])
@login_required
def unfollow_user(user_id):
    existing = UserFollow.query.filter_by(follower_id=current_user.user_id, followed_id=user_id).first()

    if existing:
        db.session.delete(existing)
        db.session.commit()

    return redirect(url_for("main.artist_profile", user_id=user_id))





@main_bp.route("/search")
@login_required
def search():
    q = request.args.get("q", "").strip()

    posts = (
        Post.query
        .join(Art, Post.art_id == Art.art_id)
        .join(User, Post.user_id == User.user_id)
        .join(Category, Art.category_id == Category.category_id)
        .filter(
            db.or_(
                User.username.ilike(f"%{q}%"),
                Art.title.ilike(f"%{q}%"),
                Category.category_name.ilike(f"%{q}%")
            )
        )
        .order_by(Post.post_date.desc())
        .all()
    )

    categories = Category.query.order_by(Category.category_name.asc()).all()
    liked_post_ids = {
        like.post_id
        for like in PostLike.query.filter_by(user_id=current_user.user_id).all()
    }
    followed_category_ids = [pref.category_id for pref in current_user.preferences]

    return render_template(
        "main/feed.html",
        posts=posts,
        categories=categories,
        liked_post_ids=liked_post_ids,
        followed_category_ids=followed_category_ids,
        mode="all"
    )

@main_bp.route("/profile/edit", methods=["POST"])
@login_required
def edit_profile():
    first_name = request.form.get("first_name", "").strip()
    last_name = request.form.get("last_name", "").strip()
    bio = request.form.get("bio", "").strip()
    address = request.form.get("address", "").strip()

    if not current_user.info:
        info = UserInfo(user_id=current_user.user_id)
        db.session.add(info)
        db.session.flush()

    current_user.info.first_name = first_name
    current_user.info.last_name = last_name
    current_user.info.bio = bio
    current_user.info.address = address
    db.session.commit()
    flash("Profile updated successfully.", "success")
    return redirect(url_for("main.profile"))

@main_bp.route("/post/<int:post_id>/delete", methods=["POST"])
@login_required
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    if post.user_id != current_user.user_id and not current_user.is_admin:
        flash("You do not have permission to delete this post.", "danger")
        return redirect(url_for("main.feed"))
    
    # We delete both the post and the associated art for completeness.
    art = post.art
    db.session.delete(post)
    if art:
        db.session.delete(art)
    db.session.commit()
    flash("Post deleted successfully.", "success")
    return redirect(request.referrer or url_for("main.feed"))

@main_bp.route("/admin/users")
@login_required
def admin_users():
    if not current_user.is_admin:
        flash("Admin access required.", "danger")
        return redirect(url_for("main.feed"))
        
    users = User.query.order_by(User.created_at.desc()).all()
    return render_template("main/admin_users.html", users=users)

@main_bp.route("/admin/ban/<int:user_id>", methods=["POST"])
@login_required
def toggle_ban(user_id):
    if not current_user.is_admin:
        flash("Admin access required.", "danger")
        return redirect(url_for("main.feed"))
        
    user = User.query.get_or_404(user_id)
    if user.user_id == current_user.user_id:
        flash("You cannot ban yourself.", "warning")
        return redirect(request.referrer or url_for("main.artist_profile", user_id=user_id))
        
    user.is_banned = not user.is_banned
    db.session.commit()
    status = "banned" if user.is_banned else "unbanned"
    flash(f"User {user.username} has been {status}.", "success")
    return redirect(request.referrer or url_for("main.admin_users"))

@main_bp.route("/admin/categories", methods=["GET", "POST"])
@login_required
def admin_categories():
    if not current_user.is_admin:
        flash("Admin access required.", "danger")
        return redirect(url_for("main.feed"))
        
    if request.method == "POST":
        name = request.form.get("category_name", "").strip()
        if not name:
            flash("Category name cannot be empty.", "danger")
        elif Category.query.filter_by(category_name=name).first():
            flash("Category already exists.", "danger")
        else:
            cat = Category(category_name=name)
            db.session.add(cat)
            db.session.commit()
            flash("Category added successfully.", "success")
        return redirect(url_for("main.admin_categories"))
        
    categories = Category.query.order_by(Category.category_name.asc()).all()
    return render_template("main/admin_categories.html", categories=categories)

@main_bp.route("/admin/category/<int:category_id>/delete", methods=["POST"])
@login_required
def delete_category(category_id):
    if not current_user.is_admin:
        flash("Admin access required.", "danger")
        return redirect(url_for("main.feed"))
        
    cat = Category.query.get_or_404(category_id)
    db.session.delete(cat)
    db.session.commit()
    flash("Category deleted successfully.", "success")
    return redirect(url_for("main.admin_categories"))

