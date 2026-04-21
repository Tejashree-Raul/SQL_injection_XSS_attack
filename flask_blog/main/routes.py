from flask import render_template, request, Blueprint, session, redirect, url_for
from flask_blog.models import Posts

main = Blueprint('main', __name__)


@main.route("/toggle")
def toggle():
    current = session.get('mode', 'secure')
    session['mode'] = 'vulnerable' if current == 'secure' else 'secure'
    return redirect(request.referrer or url_for('main.home'))


@main.route("/")
@main.route("/home")
def home():
    page = request.args.get('page', 1, type=int)
    posts = Posts.query.order_by(Posts.date_posted.desc()).paginate(page=page, per_page=5)
    return render_template('home.html', posts=posts)


@main.route("/about")
def about():
    return render_template('about.html', title='About')