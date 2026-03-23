from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import db, login_manager

class User(UserMixin, db.Model):
    __tablename__ = "users"

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(40), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    info = db.relationship("UserInfo", backref="user", uselist=False, cascade="all, delete-orphan")
    preferences = db.relationship("Preference", backref="user", lazy=True, cascade="all, delete-orphan")
    arts = db.relationship("Art", backref="artist", lazy=True, cascade="all, delete-orphan")
    posts = db.relationship("Post", backref="author", lazy=True, cascade="all, delete-orphan")
    likes = db.relationship("PostLike", backref="user", lazy=True, cascade="all, delete-orphan")
    comments = db.relationship("PostComment", backref="user", lazy=True, cascade="all, delete-orphan")

    sent_commissions = db.relationship(
        "CommissionRequest",
        foreign_keys="CommissionRequest.client_user_id",
        backref="client",
        lazy=True,
        cascade="all, delete-orphan"
    )

    received_commissions = db.relationship(
        "CommissionRequest",
        foreign_keys="CommissionRequest.artist_user_id",
        backref="commission_artist",
        lazy=True,
        cascade="all, delete-orphan"
    )

    sent_messages = db.relationship(
        "Message",
        foreign_keys="Message.sender_user_id",
        backref="sender",
        lazy=True,
        cascade="all, delete-orphan"
    )

    followed_by = db.relationship(
        "UserFollow",
        foreign_keys="UserFollow.followed_id",
        lazy=True,
        cascade="all, delete-orphan"
    )

    following = db.relationship(
        "UserFollow",
        foreign_keys="UserFollow.follower_id",
        lazy=True,
        cascade="all, delete-orphan"
    )

    notifications = db.relationship(
        "Notification",
        backref="recipient",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def get_id(self):
        return str(self.user_id)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


class UserInfo(db.Model):
    __tablename__ = "user_info"

    info_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), unique=True, nullable=False)
    first_name = db.Column(db.String(80), nullable=False)
    last_name = db.Column(db.String(80), nullable=False)
    bio = db.Column(db.String(255), default="Masked creator of the hive.")
    address = db.Column(db.String(150), default="")
    profile_image = db.Column(db.String(255), default="https://placehold.co/160x160/111111/ffffff?text=AH")
    banner_image = db.Column(db.String(255), default="https://placehold.co/1200x320/111111/d40000?text=ART-HIVE")
    oc_avatar_image = db.Column(db.String(255), default="")


class Category(db.Model):
    __tablename__ = "categories"

    category_id = db.Column(db.Integer, primary_key=True)
    category_name = db.Column(db.String(80), unique=True, nullable=False)

    preferences = db.relationship("Preference", backref="category", lazy=True, cascade="all, delete-orphan")
    arts = db.relationship("Art", backref="category", lazy=True)


class Preference(db.Model):
    __tablename__ = "preferences"

    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), primary_key=True)
    category_id = db.Column(db.Integer, db.ForeignKey("categories.category_id"), primary_key=True)


class Art(db.Model):
    __tablename__ = "art"

    art_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey("categories.category_id"), nullable=False)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    image_path = db.Column(db.String(255), nullable=False, default="https://placehold.co/900x600/111111/ffffff?text=ART")
    is_for_commission = db.Column(db.Boolean, default=True)
    price = db.Column(db.Float, default=0.0)
    date_uploaded = db.Column(db.DateTime, default=datetime.utcnow)

    post = db.relationship("Post", backref="art", uselist=False, cascade="all, delete-orphan")


class Post(db.Model):
    __tablename__ = "posts"

    post_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    art_id = db.Column(db.Integer, db.ForeignKey("art.art_id"), unique=True, nullable=False)
    caption = db.Column(db.String(255), default="A new drop has entered the hive.")
    post_date = db.Column(db.DateTime, default=datetime.utcnow)

    likes = db.relationship("PostLike", backref="post", lazy=True, cascade="all, delete-orphan")
    comments = db.relationship("PostComment", backref="post", lazy=True, cascade="all, delete-orphan")


class PostLike(db.Model):
    __tablename__ = "post_likes"

    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.post_id"), primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class PostComment(db.Model):
    __tablename__ = "post_comments"

    comment_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.post_id"), nullable=False)
    body = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class CommissionRequest(db.Model):
    __tablename__ = "commission_requests"

    commission_id = db.Column(db.Integer, primary_key=True)
    client_user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    artist_user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    art_id = db.Column(db.Integer, db.ForeignKey("art.art_id"), nullable=True)

    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    budget = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default="Pending")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    referenced_art = db.relationship("Art", backref="commission_requests", lazy=True)


class Conversation(db.Model):
    __tablename__ = "conversations"

    conversation_id = db.Column(db.Integer, primary_key=True)
    user1_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    user2_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user1 = db.relationship("User", foreign_keys=[user1_id], backref="conversations_as_user1")
    user2 = db.relationship("User", foreign_keys=[user2_id], backref="conversations_as_user2")

    messages = db.relationship("Message", backref="conversation", lazy=True, cascade="all, delete-orphan")


class Message(db.Model):
    __tablename__ = "messages"

    message_id = db.Column(db.Integer, primary_key=True)
    conversation_id = db.Column(db.Integer, db.ForeignKey("conversations.conversation_id"), nullable=False)
    sender_user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    body = db.Column(db.Text, nullable=False)
    sent_at = db.Column(db.DateTime, default=datetime.utcnow)


class Notification(db.Model):
    __tablename__ = "notifications"

    notification_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    notif_type = db.Column(db.String(40), nullable=False)
    message = db.Column(db.String(255), nullable=False)
    link = db.Column(db.String(255), default="")
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class UserFollow(db.Model):
    __tablename__ = "user_follows"

    follower_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), primary_key=True)
    followed_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
