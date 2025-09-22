from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_user, logout_user, current_user, login_required
from .models import db, User, Challenge # Corrected the import from .doels to .models

# 1. Create the Blueprint
# All routes will be attached to this 'main_bp' object.
main_bp = Blueprint('main', __name__)


# 2. Define the routes using the Blueprint
@main_bp.route('/')
def index():
    """Serves the homepage."""
    return render_template('index.html')


@main_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Handles user registration."""
    # You will add your registration logic here
    pass


@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Handles user login."""
    # You will add your login logic here
    pass


@main_bp.route('/challenges')
@login_required
def challenges():
    """Displays all available challenges."""
    all_challenges = Challenge.query.all()
    solved_ids = [c.id for c in current_user.solved_challenges]
    return render_template('challenges.html', challenges=all_challenges, solved_ids=solved_ids)


@main_bp.route('/api/challenges/<int:challenge_id>/submit', methods=['POST'])
@login_required
def submit_flag(challenge_id):
    """API endpoint for submitting a flag."""
    challenge = Challenge.query.get_or_404(challenge_id)
    submitted_flag = request.json.get('flag')

    if challenge in current_user.solved_challenges:
        return jsonify({'status': 'already_solved'}), 400

    if challenge.check_flag(submitted_flag):
        current_user.solved_challenges.append(challenge)
        db.session.commit()
        return jsonify({'status': 'correct'})
    else:
        return jsonify({'status': 'incorrect'}), 400