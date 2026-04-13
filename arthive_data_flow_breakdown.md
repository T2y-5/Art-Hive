# ART-HIVE — Complete Data Flow Breakdown

> Every SQLAlchemy ORM call in this Flask app translates to a SQL query at runtime.  
> The app has **no raw SQL** — all queries are expressed via SQLAlchemy ORM models.

---

## Database Schema (Tables)

| Table | Model Class | Purpose |
|---|---|---|
| [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) | [User](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#6-61) | Accounts, auth, role flags |
| `user_info` | [UserInfo](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#68-80) | Profile details (name, bio, images) |
| [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | [Category](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#82-90) | Art categories |
| [preferences](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#139-151) | [Preference](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#92-97) | User ↔ Category follows (M2M) |
| [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) | [Art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#99-111) | Artwork records |
| `posts` | [Post](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#113-124) | Published post tied 1:1 to an Art |
| `post_likes` | [PostLike](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#126-132) | Which user liked which post |
| `post_comments` | [PostComment](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#134-145) | Comments on posts |
| `conversations` | [Conversation](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#147-159) | DM thread between two users |
| [messages](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#238-259) | [Message](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#161-169) | Individual messages in a conversation |
| [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) | [Notification](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#171-181) | Activity notifications per user |
| `user_follows` | [UserFollow](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#183-189) | Follower ↔ followed user pairs |

---

## Master Query Reference

| # | Query | Table(s) | File | Route |
|---|---|---|---|---|
| Q1 | Filter user by `username` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) | [auth.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/auth.py) | `POST /register` |
| Q2 | Filter user by `email` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) | [auth.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/auth.py) | `POST /register` |
| Q3 | INSERT new user | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) | [auth.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/auth.py) | `POST /register` |
| Q4 | INSERT new user_info | `user_info` | [auth.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/auth.py) | `POST /register` |
| Q5 | Filter user by username OR email | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) | [auth.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/auth.py) | `POST /login` |
| Q6 | Load user by PK (session) | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) | [models.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py) | every request |
| Q7 | Fetch all posts (all mode) | `posts` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /feed` |
| Q8 | Fetch posts filtered by category | `posts`, [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /feed` |
| Q9 | Fetch all categories (a-z) | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /feed` |
| Q10 | Fetch current user's likes | `post_likes` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /feed` |
| Q11 | Find post by PK | `posts` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /post/<id>/like` |
| Q12 | Check existing like | `post_likes` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /post/<id>/like` |
| Q13 | DELETE or INSERT like | `post_likes` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /post/<id>/like` |
| Q14 | INSERT notification (like) | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /post/<id>/like` |
| Q15 | Find post by PK | `posts` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /post/<id>/comment` |
| Q16 | INSERT comment | `post_comments` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /post/<id>/comment` |
| Q17 | INSERT notification (comment) | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /post/<id>/comment` |
| Q18 | Fetch all categories | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /profile` |
| Q19 | Fetch user's artworks | [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /profile` |
| Q20 | DELETE existing preferences | [preferences](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#139-151) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /profile/preferences` |
| Q21 | INSERT new preferences | [preferences](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#139-151) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /profile/preferences` |
| Q22 | UPDATE oc_avatar_image | `user_info` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /profile/avatar` |
| Q23 | Fetch all categories | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /upload` |
| Q24 | INSERT new art record | [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /upload` |
| Q25 | INSERT new post record | `posts` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /upload` |
| Q26 | UPDATE user_info fields | `user_info` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /profile/edit` |
| Q27 | Find post by PK | `posts` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /post/<id>/delete` |
| Q28 | DELETE post & art | `posts`, [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /post/<id>/delete` |
| Q29 | Fetch conversations for user | `conversations` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /messages` |
| Q30 | Fetch last message per convo | [messages](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#238-259) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /messages` |
| Q31 | Find target user by PK | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /messages/start/<id>` |
| Q32 | Find or create conversation | `conversations` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /messages/start/<id>` |
| Q33 | Find conversation by PK | `conversations` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /messages/<id>` |
| Q34 | Fetch all messages in conversation | [messages](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#238-259) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /messages/<id>` |
| Q35 | INSERT new message | [messages](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#238-259) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /messages/<id>` |
| Q36 | INSERT notification (message) | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /messages/<id>` |
| Q37 | Fetch all notifications | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /notifications` |
| Q38 | COUNT unread notifications | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /notifications` |
| Q39 | Find notification by PK | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /notifications/read/<id>` |
| Q40 | UPDATE notification.is_read = True | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /notifications/read/<id>` |
| Q41 | UPDATE all unread → read | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /notifications/read-all` |
| Q42 | Find artist user by PK | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /artist/<id>` |
| Q43 | Fetch artist's artworks | [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /artist/<id>` |
| Q44 | Fetch artist's posts | `posts` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /artist/<id>` |
| Q45 | Check existing follow | `user_follows` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /follow/<id>` |
| Q46 | INSERT follow | `user_follows` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /follow/<id>` |
| Q47 | INSERT notification (follow) | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /follow/<id>` |
| Q48 | Check existing follow | `user_follows` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /unfollow/<id>` |
| Q49 | DELETE follow | `user_follows` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /unfollow/<id>` |
| Q50 | Search posts by username/title/category | `posts`, [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273), [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465), [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /search` |
| Q51 | Fetch all categories | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /search` |
| Q52 | Fetch current user's likes | `post_likes` | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /search` |
| Q53 | Fetch all users (admin) | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /admin/users` |
| Q54 | Find user by PK (ban toggle) | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /admin/ban/<id>` |
| Q55 | UPDATE user.is_banned | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /admin/ban/<id>` |
| Q56 | Check category name duplicate | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /admin/categories` |
| Q57 | INSERT new category | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /admin/categories` |
| Q58 | Fetch all categories | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `GET /admin/categories` |
| Q59 | Find category by PK | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /admin/category/<id>/delete` |
| Q60 | DELETE category | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | [main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) | `POST /admin/category/<id>/delete` |

---

## Module-by-Module Breakdown

---

### 1. Authentication — [app/routes/auth.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/auth.py)

#### `GET/POST /register` → renders `auth/register.html`

| Query | Code | Tables Read/Written | What it does |
|---|---|---|---|
| Q1 | `User.query.filter_by(username=username).first()` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) (READ) | Checks if username is taken |
| Q2 | `User.query.filter_by(email=email).first()` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) (READ) | Checks if email is taken |
| Q3 | `db.session.add(user)` + `flush()` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) (WRITE) | Inserts new user row |
| Q4 | `db.session.add(info)` + `commit()` | `user_info` (WRITE) | Inserts new profile info row |

**Frontend (`auth/register.html`):** Displays a registration form. No data is displayed _from_ the DB — it's purely a write operation.

---

#### `GET/POST /login` → renders `auth/login.html`

| Query | Code | Tables | What it does |
|---|---|---|---|
| Q5 | `User.query.filter(username == x \| email == x).first()` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) (READ) | Finds user by username or email |
| Q6 | `User.query.get(user_id)` via `@login_manager.user_loader` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) (READ) | Reloads session user on every request |

**Frontend (`auth/login.html`):** Displays login form. On success: redirects to feed. On ban: shows flash error.

---

### 2. Feed — [app/routes/main.py](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py) → `GET /feed`

| Query | Code | Tables | What it does |
|---|---|---|---|
| Q7 | `Post.query.order_by(post_date.desc()).all()` | `posts` (READ) | All posts newest-first (mode=all) |
| Q8 | `Post.query.join(Art).filter(Art.category_id.in_(...)).order_by(...)` | `posts`, [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) (READ) | Personalized posts filtered by followed categories |
| Q9 | `Category.query.order_by(category_name.asc()).all()` | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) (READ) | All categories for sidebar |
| Q10 | `PostLike.query.filter_by(user_id=...).all()` | `post_likes` (READ) | Current user's liked post IDs for heart UI state |

**Frontend ([main/feed.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/feed.html)):**
- **Posts list:** Renders each post card with: author avatar+username (from `post.author.info`), post date, category tag (from `post.art.category`), artwork image, title, caption (expandable), like count (`post.likes|length`), comment count (`post.comments|length`), last 3 comments (`post.comments[-3:]`).
- **Like button:** Highlighted if `post.post_id in liked_post_ids`.
- **Delete button:** Shown if post owner or admin.
- **Right sidebar:** Lists followed category pills; displays user stats (posts count, artworks count, preferences count, followers count) via relationship `.length` — all lazy-loaded from related ORM relationships.

---

### 3. Like / Unlike — `POST /post/<id>/like`

| Query | Tables | What it does |
|---|---|---|
| Q11 `Post.query.get_or_404(post_id)` | `posts` | Fetches the post |
| Q12 `PostLike.query.filter_by(user_id, post_id).first()` | `post_likes` | Checks if already liked |
| Q13 DELETE or INSERT [PostLike](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#126-132) | `post_likes` (WRITE) | Toggles the like |
| Q14 `db.session.add(Notification(...))` | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) (WRITE) | Notifies post owner (if not self) |

**Frontend:** Like count on [feed.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/feed.html) updates after redirect. No dedicated template.

---

### 4. Comment — `POST /post/<id>/comment`

| Query | Tables | What it does |
|---|---|---|
| Q15 `Post.query.get_or_404(post_id)` | `posts` | Fetches the post |
| Q16 INSERT [PostComment](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#134-145) | `post_comments` (WRITE) | Saves comment |
| Q17 INSERT [Notification](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#171-181) | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) (WRITE) | Notifies post owner (if not self) |

**Frontend ([feed.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/feed.html)):** Comments appear in the `comment-list` section of each post card (last 3 shown).

---

### 5. Profile — `GET /profile`

| Query | Tables | What it does |
|---|---|---|
| Q18 `Category.query.order_by(category_name.asc()).all()` | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) | All categories for preference checkboxes |
| Q19 `Art.query.filter_by(user_id=...).order_by(date_uploaded.desc()).all()` | [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) | Current user's artworks for gallery |

**Frontend ([main/profile.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/profile.html)):**
- **Profile header:** Username, first/last name, email, bio from `user.info` (loaded via ORM relationship → `user_info`).
- **OC avatar upload form:** Submits file to `POST /profile/avatar`.
- **Edit profile form:** Pre-fills from `user.info`.
- **Preferences checkboxes:** Iterates all categories; checks those in `followed_category_ids`.
- **Gallery:** Renders each [Art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#99-111) record with image (local or URL), title, description.

---

### 6. Update Preferences — `POST /profile/preferences`

| Query | Tables | What it does |
|---|---|---|
| Q20 `Preference.query.filter_by(user_id).delete()` | [preferences](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#139-151) (WRITE) | Clears all existing preferences |
| Q21 INSERT N [Preference](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#92-97) rows | [preferences](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#139-151) (WRITE) | Re-inserts selected category checkboxes |

**Frontend ([profile.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/profile.html)):** The preference checkbox form. After save → redirected back to profile.

---

### 7. Upload OC Avatar — `POST /profile/avatar`

| Query | Tables | What it does |
|---|---|---|
| Q22 UPDATE `current_user.info.oc_avatar_image` | `user_info` (WRITE) | Saves new avatar path |

**Frontend ([profile.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/profile.html)):** The avatar upload form. Avatar displayed in profile header and on feed cards.

---

### 8. Edit Profile — `POST /profile/edit`

| Query | Tables | What it does |
|---|---|---|
| Q26 UPDATE `current_user.info` fields | `user_info` (WRITE) | Updates first_name, last_name, bio, address |

**Frontend ([profile.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/profile.html)):** Edit Account Details form. Values pre-filled from existing `user.info`.

---

### 9. Upload Artwork — `GET/POST /upload`

| Query | Tables | What it does |
|---|---|---|
| Q23 `Category.query.order_by(...)all()` | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) (READ) | Populates category dropdown |
| Q24 INSERT [Art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#99-111) | [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) (WRITE) | Creates artwork record with file path |
| Q25 INSERT [Post](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#113-124) | `posts` (WRITE) | Creates associated post |

**Frontend ([main/upload.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/upload.html)):**
- Category `<select>` populated from [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) variable.
- Fields: title, description, caption, artwork image file.
- On success → redirected to feed.

---

### 10. Delete Post — `POST /post/<id>/delete`

| Query | Tables | What it does |
|---|---|---|
| Q27 `Post.query.get_or_404(post_id)` | `posts` | Fetch post |
| Q28 DELETE post + DELETE art | `posts`, [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) (WRITE) | Cascades delete of both records |

**Frontend:** Delete button in [feed.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/feed.html) and [artist_profile.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/artist_profile.html) (only visible to owner or admin).

---

### 11. Messages — `GET /messages`

| Query | Tables | What it does |
|---|---|---|
| Q29 `Conversation.query.filter(user1_id == x \| user2_id == x).order_by(created_at.desc())` | `conversations` (READ) | All conversations involving current user |
| Q30 `Message.query.filter_by(conversation_id).order_by(sent_at.desc()).first()` | [messages](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#238-259) (READ) | Last message preview per conversation |

**Frontend ([main/messages.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/messages.html)):**
- Lists each conversation as a card showing other user's `@username` and a 120-char preview of the last message.
- Clicking opens the conversation.

---

### 12. Start Message — `GET /messages/start/<user_id>`

| Query | Tables | What it does |
|---|---|---|
| Q31 `User.query.get_or_404(user_id)` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) (READ) | Fetch target user |
| Q32 `Conversation.query.filter_by(user1_id, user2_id).first()` or INSERT | `conversations` (READ/WRITE) | Find existing convo or create new one |

**Frontend:** Triggered by "Message" button on [artist_profile.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/artist_profile.html). Redirects to conversation view.

---

### 13. View/Send in Conversation — `GET/POST /messages/<convo_id>`

| Query | Tables | What it does |
|---|---|---|
| Q33 `Conversation.query.get_or_404(conversation_id)` | `conversations` (READ) | Load conversation |
| Q34 `Message.query.filter_by(conversation_id).order_by(sent_at.asc()).all()` | [messages](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#238-259) (READ) | All messages oldest-first |
| Q35 INSERT [Message](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#161-169) | [messages](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#238-259) (WRITE) | Saves sent message |
| Q36 INSERT [Notification](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#171-181) | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) (WRITE) | Alerts recipient |

**Frontend ([main/conversation.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/conversation.html)):**
- Chat bubbles rendered for each [Message](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#161-169). Messages by current user styled as `.mine`, others as `.theirs`.
- Shows sender username implicitly (current vs other).
- Send form at bottom POSTs to same URL.

---

### 14. Notifications — `GET /notifications`

| Query | Tables | What it does |
|---|---|---|
| Q37 `Notification.query.filter_by(user_id).order_by(created_at.desc()).all()` | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) (READ) | All notifications newest-first |
| Q38 `Notification.query.filter_by(user_id, is_read=False).count()` | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) (READ) | Unread count |

**Frontend ([main/notifications.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/notifications.html)):**
- Each notification card shows: type, message text, timestamp, Read/New badge, optional "Open" link.
- "Mark All Read" button POSTs to `/notifications/read-all`.

**Base template ([base.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/base.html)):** Notification badge in nav uses `current_user.notifications | selectattr('is_read', 'equalto', false) | list | length` — resolves via ORM relationship (no extra query, uses loaded relationship data).

---

### 15. Mark Notifications Read

#### Single — `POST /notifications/read/<id>`
| Query | Tables | What it does |
|---|---|---|
| Q39 `Notification.query.get_or_404(notification_id)` | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) | Fetch notification |
| Q40 SET `notification.is_read = True` | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) (WRITE) | Mark read; redirects to `notification.link` |

#### All — `POST /notifications/read-all`
| Query | Tables | What it does |
|---|---|---|
| Q41 `Notification.query.filter_by(user_id, is_read=False).update({"is_read": True})` | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) (WRITE) | Bulk-update all unread to read |

---

### 16. Artist Profile — `GET /artist/<user_id>`

| Query | Tables | What it does |
|---|---|---|
| Q42 `User.query.get_or_404(user_id)` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) (READ) | Load artist |
| Q43 `Art.query.filter_by(user_id).order_by(date_uploaded.desc()).all()` | [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) (READ) | Artist's artworks |
| Q44 `Post.query.filter_by(user_id).order_by(post_date.desc()).all()` | `posts` (READ) | Artist's posts |

**Frontend ([main/artist_profile.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/artist_profile.html)):**
- Banner image, profile image, bio, username from `artist.info`.
- Follower count via `artist.followed_by|length` (ORM relationship).
- Follow / Unfollow / Message / Ban buttons based on user relationship.
- Artwork grid with image, title, description.

---

### 17. Follow / Unfollow — `POST /follow/<id>` and `POST /unfollow/<id>`

| Query | Tables | What it does |
|---|---|---|
| Q45/Q48 `UserFollow.query.filter_by(follower_id, followed_id).first()` | `user_follows` (READ) | Check if already following |
| Q46 INSERT [UserFollow](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#183-189) | `user_follows` (WRITE) | Creates follow relationship |
| Q47 INSERT [Notification](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#171-181) | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) (WRITE) | Alerts followed user |
| Q49 DELETE [UserFollow](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#183-189) | `user_follows` (WRITE) | Removes follow relationship |

**Frontend ([artist_profile.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/artist_profile.html)):** Follow/Unfollow buttons. Follower count updates on redirect.

---

### 18. Search — `GET /search`

| Query | Tables | What it does |
|---|---|---|
| Q50 | `posts`, [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273), [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465), [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) (READ) | JOIN across 4 tables; ILIKE filter on username, art title, or category name |
| Q51 | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) (READ) | All categories for sidebar |
| Q52 | `post_likes` (READ) | Current user's liked post IDs |

```python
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
  .order_by(Post.post_date.desc()).all()
```

**Frontend:** Re-uses [main/feed.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/feed.html) template with `mode="all"`. Search bar is in [base.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/base.html) (always visible when authenticated) — submits GET to `/search?q=`.

---

### 19. Admin — Users — `GET /admin/users`

| Query | Tables | What it does |
|---|---|---|
| Q53 `User.query.order_by(created_at.desc()).all()` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) (READ) | All users newest-first |

**Frontend ([main/admin_users.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/admin_users.html)):**
- Table with: avatar (from `user.info.profile_image`), username, email, join date, post count (`user.posts|length`), ACTIVE/BANNED status badge.
- ADMIN badge shown if `user.is_admin`.
- Ban/Unban button per row (POST to `/admin/ban/<id>`).

---

### 20. Admin — Ban Toggle — `POST /admin/ban/<id>`

| Query | Tables | What it does |
|---|---|---|
| Q54 `User.query.get_or_404(user_id)` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) (READ) | Fetch user |
| Q55 `user.is_banned = not user.is_banned` | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) (WRITE) | Toggles ban status |

**Frontend:** Ban button appears in both [admin_users.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/admin_users.html) and [artist_profile.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/artist_profile.html) (for admins).

---

### 21. Admin — Categories — `GET/POST /admin/categories`

| Query | Tables | What it does |
|---|---|---|
| Q56 `Category.query.filter_by(category_name=name).first()` | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) (READ) | Duplicate check |
| Q57 INSERT [Category](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/models.py#82-90) | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) (WRITE) | Adds new category |
| Q58 `Category.query.order_by(category_name.asc()).all()` | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) (READ) | Lists all categories |

**Frontend ([main/admin_categories.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/main/admin_categories.html)):**
- "Add New Category" text input + submit.
- Lists all current categories with a Delete button per row (POST to `/admin/category/<id>/delete`).

---

### 22. Admin — Delete Category — `POST /admin/category/<id>/delete`

| Query | Tables | What it does |
|---|---|---|
| Q59 `Category.query.get_or_404(category_id)` | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) (READ) | Fetch category |
| Q60 `db.session.delete(cat)` | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) (WRITE) | Deletes category (cascades to [preferences](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#139-151) and may orphan [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) records) |

---

## Global / Base Template Queries

The [base.html](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/templates/base.html) template renders on **every page** for authenticated users:

| Expression | Equivalent query | Purpose |
|---|---|---|
| `current_user.notifications \| selectattr('is_read', 'equalto', false) \| list \| length` | Uses already-loaded [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) relationship | Shows unread count badge on nav icon |
| `current_user.is_admin` | Field on [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) (loaded with session) | Shows/hides Admin Panel link in user popout |

---

## Summary: Data Write Operations (INSERTs / UPDATEs / DELETEs)

| Action | Tables Written |
|---|---|
| Register | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465), `user_info` |
| Upload artwork | [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273), `posts` |
| Like/Unlike | `post_likes`, [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) |
| Comment | `post_comments`, [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) |
| Update preferences | [preferences](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#139-151) (DELETE + INSERT) |
| Upload OC avatar | `user_info` |
| Edit profile | `user_info` |
| Delete post | `posts`, [art](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#260-273) |
| Send message | [messages](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#238-259), [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) |
| Mark notification read | [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) |
| Follow/Unfollow user | `user_follows`, [notifications](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#309-315) |
| Admin ban/unban | [users](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#456-465) |
| Admin add category | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) |
| Admin delete category | [categories](file:///c:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/main.py#484-506) |
