from flask import Flask, request, render_template, redirect, url_for, flash, session, jsonify, send_file, send_from_directory, abort
from livereload import Server
from datetime import date, datetime, timedelta
from sqlalchemy import create_engine, text, func, extract, case, and_, or_
import os
from functools import wraps
from io import BytesIO
import requests
import re

server = Flask(__name__)
server.jinja_env.auto_reload = True
server.secret_key = os.urandom(24)

# CACHE CONTROL FOR STATIC FILES
cache_bypass = False

if cache_bypass or os.getenv("FLASK_ENV") == "production":
    server.config['SEND_FILE_MAX_AGE_DEFAULT'] = 31536000
else:
    server.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0


#? -------------------- NAVIGATIONS -------------------- ?#

@server.route('/')
def landing_page():
    env = os.getenv("FLASK_ENV", "development")

    if env == "production":
        env_label = "Live"
    elif env == "staging":
        env_label = "Staging"
    else:
        env_label = "Development"

    return render_template('dashboard.html', env=env_label)

@server.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@server.route('/logs')
def logs():
    return render_template('logs.html')

@server.route('/tasks')
def tasks():
    return render_template('tasks.html')

@server.route('/reports')
def reports():
    return render_template('reports.html')

@server.route('/settings')
def settings():
    return render_template('settings.html')

#? -------------------- AUTHENTICATION ROUTES -------------------- ?#

@server.route('/login')
def login():
    return render_template('login.html')

@server.route('/register')
def register():
    return render_template('register.html')

@server.route('/auth-base')
def auth_base():
    return render_template('auth_base.html')

#? -------------------- END -------------------- ?#


if __name__ == '__main__':

    print("FLASK_ENV:", os.getenv("FLASK_ENV"))

    env = os.getenv("FLASK_ENV", "development")

    if env == "production":
        # production mode (no livereload)
        server.run(host="0.0.0.0", port=5000, debug=False)
    else:
        # development mode with live reload
        flask_server = Server(server.wsgi_app)
        flask_server.watch('static/*.*')
        flask_server.watch('templates/*.html')
        flask_server.serve(port=5000, host="127.0.0.1")