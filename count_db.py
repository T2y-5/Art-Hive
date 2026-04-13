from app import create_app, db
from app.models import Post, Art

app = create_app()
with app.app_context():
    print(f"Posts: {Post.query.count()}")
    print(f"Arts: {Art.query.count()}")
