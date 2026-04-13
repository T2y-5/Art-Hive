from app import create_app, db
from app.models import User

app = create_app()
with app.app_context():
    test_users = ["testuser123", "test21"]
    for username in test_users:
        user = User.query.filter_by(username=username).first()
        if user:
            db.session.delete(user)
            print(f"Deleted user: {username}")
    
    db.session.commit()
    print("Cleanup completed.")
