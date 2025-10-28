"""
Utility functions and validators for the blog comment system.
"""
import re
import bcrypt
from functools import wraps
from flask import session, redirect, url_for, flash


def validate_email(email):
    """
    Validate email format using regex.
    
    Args:
        email (str): Email address to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_post_data(title, content, author):
    """
    Validate blog post data.
    
    Args:
        title (str): Post title
        content (str): Post content
        author (str): Post author
        
    Returns:
        tuple: (bool, str) - (is_valid, error_message)
    """
    if not title or len(title.strip()) < 3:
        return False, "Title must be at least 3 characters long"
    
    if not content or len(content.strip()) < 10:
        return False, "Content must be at least 10 characters long"
    
    if not author or len(author.strip()) < 2:
        return False, "Author name must be at least 2 characters long"
    
    return True, ""


def validate_comment_data(author_name, author_email, content):
    """
    Validate comment data.
    
    Args:
        author_name (str): Comment author name
        author_email (str): Comment author email
        content (str): Comment content
        
    Returns:
        tuple: (bool, str) - (is_valid, error_message)
    """
    if not author_name or len(author_name.strip()) < 2:
        return False, "Name must be at least 2 characters long"
    
    if not author_email or not validate_email(author_email):
        return False, "Please provide a valid email address"
    
    if not content or len(content.strip()) < 5:
        return False, "Comment must be at least 5 characters long"
    
    return True, ""


def hash_password(password):
    """
    Hash a password using bcrypt.
    
    Args:
        password (str): Plain text password
        
    Returns:
        bytes: Hashed password
    """
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())


def check_password(password, password_hash):
    """
    Verify a password against its hash.
    
    Args:
        password (str): Plain text password
        password_hash (bytes or str): Hashed password
        
    Returns:
        bool: True if password matches, False otherwise
    """
    if isinstance(password_hash, str):
        password_hash = password_hash.encode('utf-8')
    
    return bcrypt.checkpw(password.encode('utf-8'), password_hash)


def login_required(f):
    """
    Decorator to require admin login for a route.
    
    Args:
        f: Function to decorate
        
    Returns:
        Decorated function
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session:
            flash('Please log in to access this page', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


def sanitize_input(text):
    """
    Sanitize user input to prevent basic XSS attacks.
    
    Args:
        text (str): Input text
        
    Returns:
        str: Sanitized text
    """
    if not text:
        return ""
    
    # Remove potentially dangerous characters
    text = text.strip()
    return text


def format_datetime(dt_string):
    """
    Format datetime string for display.
    
    Args:
        dt_string (str): Datetime string from database
        
    Returns:
        str: Formatted datetime
    """
    from datetime import datetime
    
    try:
        dt = datetime.fromisoformat(dt_string)
        return dt.strftime('%B %d, %Y at %I:%M %p')
    except:
        return dt_string

