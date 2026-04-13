from app import create_app, db
from app.models import User, UserInfo, Category, Preference, Art, Post

app = create_app()

def seed():
    with app.app_context():

        admin_user = User.query.filter_by(username="jokerink").first()
        if admin_user:
            admin_user.is_admin = True
            db.session.commit()
            print("jokerink promoted to admin (if not already).")
        
        # If already seeded, we might still want to update the images
        seeded = User.query.filter_by(username="violetline").first() is not None

        categories = [
            "Anime", "Portrait", "Fantasy", "Cyberpunk",
            "Pixel Art", "Dark Art", "Sketch", "Character Design"
        ]

        category_objects = []
        for name in categories:
            c = Category.query.filter_by(category_name=name).first()
            if not c:
                c = Category(category_name=name)
                db.session.add(c)
                db.session.commit()
            category_objects.append(c)

        # Local Seed Images (expanded pool to reduce repetition)
        image_pool = [
            "img/seed/anime_sketch.png",
            "img/seed/cyberpunk_hive.png",
            "img/seed/fantasy_portrait.png",
            "img/seed/pixel_landscape.png",
            "img/seed/seed_new_1.png",
            "img/seed/seed_new_2.png",
            "img/seed/seed_new_3.png",
            "img/seed/seed_new_4.png"
        ]



        if not seeded:
            users = [
                ("jokerink", "joker@arthive.com", "Ren", "Amamiya", True),
                ("violetline", "violet@arthive.com", "Violet", "Noir", False),
                ("inkcrow", "crow@arthive.com", "Akira", "Crow", False),
                ("phantombrush", "phantom@arthive.com", "Yusuke", "Kitagawa", False),
                ("scarletcanvas", "scarlet@arthive.com", "Makoto", "Niijima", False),
                ("rednoise", "red@arthive.com", "Ann", "Takamaki", False),
                ("neonmask", "neon@arthive.com", "Futaba", "Sakura", False)
            ]

            for idx, (username, email, first, last, is_admin) in enumerate(users):
                user = User.query.filter_by(username=username).first()
                if not user:
                    user = User(username=username, email=email, is_admin=is_admin)
                    user.set_password("123456")
                    db.session.add(user)
                    db.session.flush()

                    info = UserInfo(
                        user_id=user.user_id,
                        first_name=first,
                        last_name=last,
                        bio=f"{username} creates layered visual stories.",
                        profile_image=image_pool[idx % len(image_pool)],
                        banner_image=image_pool[(idx + 1) % len(image_pool)]
                    )
                    db.session.add(info)

                    # Default some preferences
                    p1 = Preference(user_id=user.user_id, category_id=((idx % 8) + 1))
                    db.session.add(p1)

                    # Add some art for each user
                    for j in range(2):
                        art = Art(
                            user_id=user.user_id,
                            category_id=((idx + j) % 8) + 1,
                            title=f"{username} Art {j+1}",
                            description=f"Artwork {j+1} by {username}",
                            image_path=image_pool[(idx + j) % len(image_pool)]
                        )
                        db.session.add(art)
                        db.session.flush()

                        post = Post(
                            user_id=user.user_id,
                            art_id=art.art_id,
                            caption=f"New upload by {username}"
                        )
                        db.session.add(post)
            
            db.session.commit()
            print("Dummy users and real art seeded successfully.")
        else:
            # Update existing arts to use new images
            all_arts = Art.query.all()
            for i, art in enumerate(all_arts):
                art.image_path = image_pool[i % len(image_pool)]
            
            # Update user profile images too
            all_info = UserInfo.query.all()
            for i, info in enumerate(all_info):
                info.profile_image = image_pool[i % len(image_pool)]
                info.banner_image = image_pool[(i + 1) % len(image_pool)]

            db.session.commit()
            print("Existing data updated with real art URLs.")

if __name__ == "__main__":
    seed()
