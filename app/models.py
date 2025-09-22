# app/models.py
from . import db  # Import the db instance from app/__init__.py
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
import datetime

# Association table for successful solves
solves = db.Table('solves',
    db.Column('user_id', db.Integer, db.ForeignKey('user.id'), primary_key=True),
    db.Column('challenge_id', db.Integer, db.ForeignKey('challenge.id'), primary_key=True),
    db.Column('timestamp', db.DateTime, default=datetime.datetime.utcnow)
)

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256))
    is_admin = db.Column(db.Boolean, default=False)
    
    solved_challenges = db.relationship('Challenge', secondary=solves, lazy='subquery',
        backref=db.backref('solvers', lazy=True))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Challenge(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(80), nullable=False)
    points = db.Column(db.Integer, nullable=False)
    flag_hash = db.Column(db.String(256), nullable=False)

    def set_flag(self, flag):
        self.flag_hash = generate_password_hash(flag)
    
    def check_flag(self, flag):
        return check_password_hash(self.flag_hash, flag)