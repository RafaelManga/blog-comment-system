"""
Flask routes for the blog comment system.
"""
from flask import Flask, render_template, request, redirect, url_for, flash, session
from app.controller import PostController, CommentController, AdminController
from app.utils import (
    validate_post_data, 
    validate_comment_data, 
    login_required, 
    sanitize_input,
    format_datetime
)


def create_app():
    """
    Create and configure the Flask application.
    
    Returns:
        Flask: Configured Flask app
    """
    app = Flask(__name__)
    app.secret_key = 'your-secret-key-change-in-production'  # Change this in production!
    
    # Register custom template filter
    app.jinja_env.filters['format_datetime'] = format_datetime
    
    # Initialize database
    from app.database import init_db, create_default_admin
    init_db()
    create_default_admin()
    
    # Routes
    
    @app.route('/')
    def index():
        """Home page - display all blog posts."""
        posts = PostController.get_all_posts()
        
        # Add comment count to each post
        for post in posts:
            post.comment_count = CommentController.get_comment_count(post.id)
        
        return render_template('index.html', posts=posts)
    
    @app.route('/post/<int:post_id>')
    def view_post(post_id):
        """View a single blog post with its approved comments."""
        post = PostController.get_post_by_id(post_id)
        
        if post is None:
            flash('Post not found', 'error')
            return redirect(url_for('index'))
        
        comments = CommentController.get_comments_by_post(post_id, approved_only=True)
        
        return render_template('post.html', post=post, comments=comments)
    
    @app.route('/post/<int:post_id>/comment', methods=['GET', 'POST'])
    def add_comment(post_id):
        """Add a comment to a blog post."""
        post = PostController.get_post_by_id(post_id)
        
        if post is None:
            flash('Post not found', 'error')
            return redirect(url_for('index'))
        
        if request.method == 'POST':
            author_name = sanitize_input(request.form.get('author_name', ''))
            author_email = sanitize_input(request.form.get('author_email', ''))
            content = sanitize_input(request.form.get('content', ''))
            
            # Validate comment data
            is_valid, error_message = validate_comment_data(author_name, author_email, content)
            
            if not is_valid:
                flash(error_message, 'error')
                return render_template('comment.html', post=post)
            
            # Create the comment
            CommentController.create_comment(post_id, author_name, author_email, content)
            
            flash('Comment submitted successfully! It will appear after admin approval.', 'success')
            return redirect(url_for('view_post', post_id=post_id))
        
        return render_template('comment.html', post=post)
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """Admin login page."""
        if request.method == 'POST':
            username = request.form.get('username', '')
            password = request.form.get('password', '')
            
            admin = AdminController.authenticate(username, password)
            
            if admin:
                session['admin_id'] = admin.id
                session['admin_username'] = admin.username
                flash('Login successful!', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid username or password', 'error')
        
        return render_template('login.html')
    
    @app.route('/logout')
    def logout():
        """Admin logout."""
        session.clear()
        flash('Logged out successfully', 'success')
        return redirect(url_for('index'))
    
    @app.route('/dashboard')
    @login_required
    def dashboard():
        """Admin dashboard - manage posts and comments."""
        posts = PostController.get_all_posts()
        pending_comments = CommentController.get_all_pending_comments()
        
        # Add post titles to comments for display
        for comment in pending_comments:
            comment.post = PostController.get_post_by_id(comment.post_id)
        
        return render_template(
            'dashboard.html', 
            posts=posts, 
            pending_comments=pending_comments
        )
    
    @app.route('/dashboard/post/create', methods=['GET', 'POST'])
    @login_required
    def create_post():
        """Create a new blog post."""
        if request.method == 'POST':
            title = sanitize_input(request.form.get('title', ''))
            content = sanitize_input(request.form.get('content', ''))
            author = session.get('admin_username', 'Admin')
            
            # Validate post data
            is_valid, error_message = validate_post_data(title, content, author)
            
            if not is_valid:
                flash(error_message, 'error')
                return render_template('post_form.html', post=None)
            
            # Create the post
            PostController.create_post(title, content, author)
            
            flash('Post created successfully!', 'success')
            return redirect(url_for('dashboard'))
        
        return render_template('post_form.html', post=None)
    
    @app.route('/dashboard/post/<int:post_id>/edit', methods=['GET', 'POST'])
    @login_required
    def edit_post(post_id):
        """Edit an existing blog post."""
        post = PostController.get_post_by_id(post_id)
        
        if post is None:
            flash('Post not found', 'error')
            return redirect(url_for('dashboard'))
        
        if request.method == 'POST':
            title = sanitize_input(request.form.get('title', ''))
            content = sanitize_input(request.form.get('content', ''))
            
            # Validate post data
            is_valid, error_message = validate_post_data(title, content, post.author)
            
            if not is_valid:
                flash(error_message, 'error')
                return render_template('post_form.html', post=post)
            
            # Update the post
            PostController.update_post(post_id, title, content)
            
            flash('Post updated successfully!', 'success')
            return redirect(url_for('dashboard'))
        
        return render_template('post_form.html', post=post)
    
    @app.route('/dashboard/post/<int:post_id>/delete', methods=['POST'])
    @login_required
    def delete_post(post_id):
        """Delete a blog post."""
        if PostController.delete_post(post_id):
            flash('Post deleted successfully!', 'success')
        else:
            flash('Failed to delete post', 'error')
        
        return redirect(url_for('dashboard'))
    
    @app.route('/dashboard/comment/<int:comment_id>/approve', methods=['POST'])
    @login_required
    def approve_comment(comment_id):
        """Approve a comment."""
        if CommentController.approve_comment(comment_id):
            flash('Comment approved!', 'success')
        else:
            flash('Failed to approve comment', 'error')
        
        return redirect(url_for('dashboard'))
    
    @app.route('/dashboard/comment/<int:comment_id>/delete', methods=['POST'])
    @login_required
    def delete_comment(comment_id):
        """Delete a comment."""
        if CommentController.delete_comment(comment_id):
            flash('Comment deleted!', 'success')
        else:
            flash('Failed to delete comment', 'error')
        
        return redirect(url_for('dashboard'))
    
    return app

