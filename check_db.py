from app import create_app, db
from app.models import Art, UserInfo

app = create_app()
with app.app_context():
    with open("db_check_output.txt", "w", encoding="utf-8") as f:
        f.write("--- Artwork image_path ---\n")
        arts = Art.query.all()
        for art in arts:
            f.write(f"ID: {art.art_id}, Title: {art.title}, Path: {art.image_path}\n")
        
        f.write("\n--- UserInfo images ---\n")
        infos = UserInfo.query.all()
        for info in infos:
            f.write(f"User ID: {info.user_id}, Profile: {info.profile_image}, OC Avatar: {info.oc_avatar_image}\n")
