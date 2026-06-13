from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from config import Config
from models import db, User, Destination, Favorite, RecommendationHistory
from recommendation_engine import RecommendationEngine
import pandas as pd
import os
from flask import session
from models import Admin

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

engine = RecommendationEngine('dataset/indian_tourism.csv')

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def init_db():
    with app.app_context():
        db.create_all()
        # Load destinations from CSV if table is empty
        if Destination.query.count() == 0:
            csv_path = os.path.join(app.root_path, 'dataset/indian_tourism.csv')
            if os.path.exists(csv_path):
                df = pd.read_csv(csv_path)
                for _, row in df.iterrows():
                    dest = Destination(
                        place_name=row['Place_Name'],
                        state=row['State'],
                        category=row['Category'],
                        description=row['Description'],
                        budget=row['Estimated_Budget'],
                        season=row['Best_Season'],
                        duration=row['Duration_Days'],
                        rating=row['Rating'],
                        popularity=row['Popularity'],
                        image_url=row['Image_URL']
                    )
                    db.session.add(dest)
                db.session.commit()
                print("Database initialized with CSV data.")

# Routes
@app.route('/')
def index():
    popular_destinations = Destination.query.order_by(Destination.popularity.desc()).limit(6).all()
    return render_template('index.html', popular=popular_destinations)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        password = request.form.get('password')
        
        user_exists = User.query.filter_by(email=email).first()
        if user_exists:
            flash('Email already registered.', 'danger')
            return redirect(url_for('register'))
        
        new_user = User(full_name=full_name, email=email)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')
@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():

    if request.method == 'POST':

        username = request.form.get('username')
        password = request.form.get('password')

        admin = Admin.query.filter_by(
            username=username,
            password=password
        ).first()

        if admin:
            session['admin'] = username
            return redirect(url_for('admin_panel'))

        flash('Invalid Admin Credentials')

    return render_template('admin_login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password.', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    favorites = Favorite.query.filter_by(user_id=current_user.id).all()
    history = RecommendationHistory.query.filter_by(user_id=current_user.id).order_by(RecommendationHistory.recommendation_time.desc()).limit(5).all()
    return render_template('dashboard.html', favorites=favorites, history=history)

@app.route('/recommend', methods=['GET', 'POST'])
def recommend():
    if request.method == 'POST':
        prefs = {
            'budget': request.form.get('budget'),
            'travelers': request.form.get('travelers'),
            'category': request.form.get('category'),
            'duration': request.form.get('duration'),
            'season': request.form.get('season'),
            'state': request.form.get('state')
        }
        
        # Save to history if logged in
        if current_user.is_authenticated:
            history = RecommendationHistory(
                user_id=current_user.id,
                category=prefs['category'],
                budget=float(prefs['budget']),
                travelers=int(prefs['travelers']),
                duration=int(prefs['duration']),
                season=prefs['season']
            )
            db.session.add(history)
            db.session.commit()
            
        recommendations = engine.get_recommendations(prefs)
        
        return render_template('results.html', recommendations=recommendations, prefs=prefs)
    
    return render_template('recommend.html')

@app.route('/destination/<int:dest_id>')
def destination_details(dest_id):
    dest = Destination.query.get_or_404(dest_id)
    similar = engine.get_similar_destinations(dest.place_name)
    # Convert similar dicts to Destination-like objects if needed or just pass dicts
    return render_template('destination.html', destination=dest, similar=similar)

@app.route('/save_favorite/<int:dest_id>')
@login_required
def save_favorite(dest_id):
    existing = Favorite.query.filter_by(user_id=current_user.id, destination_id=dest_id).first()
    if not existing:
        fav = Favorite(user_id=current_user.id, destination_id=dest_id)
        db.session.add(fav)
        db.session.commit()
        flash('Destination saved to favorites!', 'success')
    else:
        flash('Already in favorites.', 'info')
    return redirect(request.referrer or url_for('dashboard'))

@app.route('/remove_favorite/<int:dest_id>')
@login_required
def remove_favorite(dest_id):
    fav = Favorite.query.filter_by(user_id=current_user.id, destination_id=dest_id).first()
    if fav:
        db.session.delete(fav)
        db.session.commit()
        flash('Removed from favorites.', 'success')
    return redirect(url_for('dashboard'))

@app.route('/history')
@login_required
def history():
    all_history = RecommendationHistory.query.filter_by(user_id=current_user.id).order_by(RecommendationHistory.recommendation_time.desc()).all()
    return render_template('history.html', history=all_history)

@app.route('/admin')
def admin_panel():

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    destinations = Destination.query.all()
    users = User.query.all()

    return render_template(
        'admin.html',
        destinations=destinations,
        users=users
    )

@app.route('/admin-logout')
def logout_admin():
    session.pop('admin', None)
    return redirect(url_for('admin_login'))

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', debug=True, port=5000)
