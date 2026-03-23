from app import create_app, db
from app.models import User, UserInfo, Category, Preference, Art, Post

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {
        "db": db,
        "User": User,
        "UserInfo": UserInfo,
        "Category": Category,
        "Preference": Preference,
        "Art": Art,
        "Post": Post,
    }

if __name__ == "__main__":
    app.run(debug=True)
