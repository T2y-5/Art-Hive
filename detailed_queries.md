# Detailed Database Query Reference

Here is a detailed explanation of the significant database queries used throughout your application, including the full function references.

---

## 1. Authentication Layer ([auth.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/auth.py))

### User Registration
This function handles adding a new user. 
- **Query 1 & 2**: `User.query.filter_by(...).first()` checks if a user with the provided username or email already exists.
- **Query 3**: `db.session.add(user)` and `db.session.add(info)` insert the new credentials and default profile info into the [User](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#6-61) and [UserInfo](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#68-80) tables respectively.
```python
@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.feed"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()

        if not all([username, email, password, first_name, last_name]):
            flash("All fields are required.", "danger")
            return redirect(url_for("auth.register"))

        if User.query.filter_by(username=username).first():
            flash("Username already exists.", "danger")
            return redirect(url_for("auth.register"))

        if User.query.filter_by(email=email).first():
            flash("Email already exists.", "danger")
            return redirect(url_for("auth.register"))

        user = User(username=username, email=email)
        user.set_password(password)

        db.session.add(user)
        db.session.flush()

        info = UserInfo(
            user_id=user.user_id,
            first_name=first_name,
            last_name=last_name,
            bio="I create for the hive.",
            address=""
        )

        db.session.add(info)
        db.session.commit()

        flash("Registration complete. Enter the hive.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")
```

### User Login
This function fetches a user to verify credentials.
- **Query**: Uses a logical OR `|` to find a matching user by either their username OR their email. `.first()` returns the singular match.
```python
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.feed"))

    if request.method == "POST":
        login_value = request.form.get("login", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter(
            (User.username == login_value) | (User.email == login_value.lower())
        ).first()

        if user and user.check_password(password):
            if user.is_banned:
                flash("Your account has been banned from the hive.", "danger")
                return redirect(url_for("auth.login"))
                
            login_user(user)
            flash("Welcome back to Art-Hive.", "success")
            return redirect(url_for("main.feed"))

        flash("Invalid credentials.", "danger")
        return redirect(url_for("auth.login"))

    return render_template("auth/login.html")
```

---

## 2. Core Front-End Logic ([main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py))

### The Global Feed
This query drives the main browsing experience.
- **Query 1**: It conditionally queries the [Post](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#113-124) table. If the user selects "for_you" and has category preferences, it performs a `.join(Art)` to filter the feed to only posts matching those categories using `Art.category_id.in_(followed_category_ids)`. Otherwise, it grabs `.all()` posts.
- **Query 2**: It queries `Category.query.order_by...all()` to list all categories.
- **Query 3**: It queries to find all [PostLike](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#126-132) records for the logged-in user so the UI knows which posts to render a filled "heart" for.
```python
@main_bp.route("/feed")
@login_required
def feed():
    mode = request.args.get("mode", "for_you")
    followed_category_ids = [pref.category_id for pref in current_user.preferences]

    if mode == "all" or not followed_category_ids:
        # Get every post ordered by date
        posts = Post.query.order_by(Post.post_date.desc()).all()
    else:
        # Join the Art associated with the Post to check the category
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
```

### Search Mechanism
This searches across usernames, titles, and categories simultaneously.
- **Query**: Joins the [Art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#99-111), [User](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#6-61), and [Category](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#82-90) tables together. It filters using `db.or_()` combined with `.ilike()` to perform a case-insensitive, partial-match search (`%something%`) across the fields.
```python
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
```

### Rendering an Artist Profile
This fetches a specific user's public portfolio.
- **Query 1**: `.get_or_404(user_id)` fetches the user; if it doesn't exist, it automatically throws a 404 page.
- **Query 2 & 3**: Selects all [Art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#99-111) variants and [Post](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#113-124) variants belonging exclusively to the requested user.
```python
@main_bp.route("/artist/<int:user_id>")
@login_required
def artist_profile(user_id):
    artist = User.query.get_or_404(user_id)
    artworks = Art.query.filter_by(user_id=artist.user_id).order_by(Art.date_uploaded.desc()).all()
    posts = Post.query.filter_by(user_id=artist.user_id).order_by(Post.post_date.desc()).all()
    return render_template("main/artist_profile.html", artist=artist, artworks=artworks, posts=posts)
```

---

## 3. Social Interaction Helpers ([main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py))

### Toggling a Like
This is the logic used when clicking the heart icon.
- **Query 1**: Grabs the existing [PostLike](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#126-132) record for this user and post.
- **Query 2**: If it exists, `.delete()` removes it. Otherwise, `.add()` inserts a fresh record.
```python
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
        
        # Generates a notification to the poster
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
```

### Loading Messages/Conversations
This query grabs all chat instances the user is involved in.
- **Query 1**: Uses `filter((User1 == X) | (User2 == X))` to find all conversations that the logged-in user is a part of.
- **Query 2**: For each conversation, a secondary query grabs the `.first()` message when ordered by `sent_at.desc()` to provide the "most recent message" preview text.
```python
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
```

---

## 4. Administration Controls ([main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py))

### Delete a Category
- **Query**: Looks up the specific category by ID and permanently drops it from the database table. Because [models.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py) uses cascading relationships, deleting this will orphan [Art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#99-111) or delete `Preferences` tied to it.
```python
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
```
