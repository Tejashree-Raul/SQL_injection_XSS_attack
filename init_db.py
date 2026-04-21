from flask_blog import create_app, db, bcrypt
from flask_blog.models import User, Posts

app = create_app()

with app.app_context():
    # Create all tables
    db.create_all()
    print("Database tables created.")

    users_data = [
        {'username': 'admin', 'email': 'admin@gmail.com', 'password': 'admin', 'is_admin': True, 'image_file': 'deafult.jpg'},
        {'username': 'Tejashree Raul', 'email': 't@gmail.com', 'password': '123', 'is_admin': False, 'image_file': 'default.jpg'},
        {'username': 'Gauri Pachling', 'email': 'g@gmail.com', 'password': '456', 'is_admin': False, 'image_file': 'default.jpg'},
        {'username': 'Annanya Gali', 'email': 'a@gmail.com', 'password': '789', 'is_admin': False, 'image_file': 'dc6bfd05e4f52540.png'}
    ]

    # Loop through and add users if they don't already exist
    for data in users_data:
        if not User.query.filter_by(email=data['email']).first():
            hashed = bcrypt.generate_password_hash(data['password'])
            user = User(username=data['username'], email=data['email'], password=hashed, plain_password=data['password'], image_file=data['image_file'])
            db.session.add(user)
            print(f"Added user: {data['username']}")
    db.session.commit()
    print("Database initialized.")

    # Add sample posts for XSS demo from different users
    users = User.query.all()
    sample_posts = [
        ("Welcome to Our Blog Community", "Hello everyone! Welcome to our blogging platform. This is a space where we share ideas, experiences, and knowledge. Whether you're interested in technology, travel, books, or just everyday life, we'd love to hear your thoughts. Looking forward to building a great community together!", 0),
        ("5 Essential Python Tips for Beginners", "If you're just starting with Python, here are some tips that helped me: 1) Use virtual environments for each project. 2) Read the official documentation thoroughly. 3) Practice with small projects first. 4) Join communities like Reddit's r/learnprogramming. 5) Don't skip the basics—master variables, loops, and functions. Happy coding!", 1),
        ("My Weekend Trip to the Mountains", "Last weekend, I decided to escape the city and head to the mountains. The fresh air, scenic views, and peaceful environment were exactly what I needed. I hiked three trails, took some amazing photos, and even met some fellow travelers. It reminded me why nature is so therapeutic. Planning my next trip already!", 2),
        ("Book Review: The Midnight Library", "Just finished reading 'The Midnight Library' by Matt Haig. What a beautiful story about choices and second chances! The concept of exploring alternate lives is fascinating and thought-provoking. Highly recommend this book if you enjoy introspective, feel-good reads. It made me reflect on my own life choices.", 3)
    ]

    for title, content, user_index in sample_posts:
        if user_index < len(users):
            user = users[user_index]
            post = Posts(title=title, content=content, user_id=user.id)
            db.session.add(post)
            print(f"Added post: {title} by {user.username}")

    db.session.commit()
    print("Sample posts added.")