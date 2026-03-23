from app import create_app, db
from app.models import User, UserInfo, Category, Preference, Art, Post

app = create_app()

def seed():
    with app.app_context():

        if User.query.filter_by(username="jokerink").first():
            print("Already seeded.")
            return

        categories = [
            "Anime",
            "Portrait",
            "Fantasy",
            "Cyberpunk",
            "Pixel Art",
            "Dark Art",
            "Sketch",
            "Character Design"
        ]

        category_objects = []

        for name in categories:
            c = Category(category_name=name)
            db.session.add(c)
            category_objects.append(c)

        db.session.commit()

        users = [
            ("jokerink", "joker@arthive.com", "Ren", "Amamiya"),
            ("violetline", "violet@arthive.com", "Violet", "Noir"),
            ("inkcrow", "crow@arthive.com", "Akira", "Crow"),
            ("phantombrush", "phantom@arthive.com", "Yusuke", "Kitagawa"),
            ("scarletcanvas", "scarlet@arthive.com", "Makoto", "Niijima"),
            ("rednoise", "red@arthive.com", "Ann", "Takamaki"),
            ("neonmask", "neon@arthive.com", "Futaba", "Sakura")
        ]

        image_pool = [
            "https://images.unsplash.com/photo-1518770660439-4636190af475",
            "https://images.unsplash.com/photo-1513364776144-60967b0f800f",
            "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee",
            "https://images.unsplash.com/photo-1517841905240-472988babdf9",
            "https://images.unsplash.com/photo-1524504388940-b1c1722653e1",
            "https://images.unsplash.com/photo-1494790108377-be9c29b29330",
            "https://images.unsplash.com/photo-1544005313-94ddf0286df2"
        ]

        for idx, (username, email, first, last) in enumerate(users):
            user = User(
                username=username,
                email=email
            )
            user.set_password("123456")

            db.session.add(user)
            db.session.flush()

            info = UserInfo(
                user_id=user.user_id,
                first_name=first,
                last_name=last,
                bio=f"{username} creates layered visual stories.",
                profile_image=image_pool[idx],
                banner_image=image_pool[idx]
            )

            db.session.add(info)

            pref1 = Preference(user_id=user.user_id, category_id=((idx % 8) + 1))
            pref2 = Preference(user_id=user.user_id, category_id=(((idx + 2) % 8) + 1))

            db.session.add(pref1)
            db.session.add(pref2)

            for j in range(2):
                art = Art(
                    user_id=user.user_id,
                    category_id=((idx + j) % 8) + 1,
                    title=f"{username} Art {j+1}",
                    description=f"Artwork {j+1} by {username}",
                    image_path=image_pool[(idx + j) % len(image_pool)],
                    is_for_commission=True,
                    price=500 + (idx * 200)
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
        print("Dummy users seeded successfully.")

if __name__ == "__main__":
    seed()
