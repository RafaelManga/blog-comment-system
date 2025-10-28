"""
Business logic controller for the blog comment system.
"""
from app.database import get_db_connection
from app.models import Post, Comment, Admin
from app.utils import hash_password, check_password


class PostController:
    """
    Controller for managing blog posts.
    """
    
    @staticmethod
    def get_all_posts():
        """
        Retrieve all blog posts ordered by creation date (newest first).
        
        Returns:
            list: List of Post objects
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                'SELECT * FROM posts ORDER BY created_at DESC'
            )
            rows = cursor.fetchall()
            return [Post.from_db_row(row) for row in rows]
    
    @staticmethod
    def get_post_by_id(post_id):
        """
        Retrieve a single post by ID.
        
        Args:
            post_id (int): Post ID
            
        Returns:
            Post: Post object or None if not found
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM posts WHERE id = ?', (post_id,))
            row = cursor.fetchone()
            return Post.from_db_row(row)
    
    @staticmethod
    def create_post(title, content, author):
        """
        Create a new blog post.
        
        Args:
            title (str): Post title
            content (str): Post content
            author (str): Post author
            
        Returns:
            int: ID of the created post
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO posts (title, content, author) VALUES (?, ?, ?)',
                (title, content, author)
            )
            conn.commit()
            return cursor.lastrowid
    
    @staticmethod
    def update_post(post_id, title, content):
        """
        Update an existing blog post.
        
        Args:
            post_id (int): Post ID
            title (str): New title
            content (str): New content
            
        Returns:
            bool: True if successful
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                '''UPDATE posts 
                   SET title = ?, content = ?, updated_at = CURRENT_TIMESTAMP 
                   WHERE id = ?''',
                (title, content, post_id)
            )
            conn.commit()
            return cursor.rowcount > 0
    
    @staticmethod
    def delete_post(post_id):
        """
        Delete a blog post and all its comments.
        
        Args:
            post_id (int): Post ID
            
        Returns:
            bool: True if successful
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM posts WHERE id = ?', (post_id,))
            conn.commit()
            return cursor.rowcount > 0


class CommentController:
    """
    Controller for managing comments.
    """
    
    @staticmethod
    def get_comments_by_post(post_id, approved_only=True):
        """
        Retrieve comments for a specific post.
        
        Args:
            post_id (int): Post ID
            approved_only (bool): If True, only return approved comments
            
        Returns:
            list: List of Comment objects
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            if approved_only:
                cursor.execute(
                    '''SELECT * FROM comments 
                       WHERE post_id = ? AND approved = 1 
                       ORDER BY created_at ASC''',
                    (post_id,)
                )
            else:
                cursor.execute(
                    'SELECT * FROM comments WHERE post_id = ? ORDER BY created_at ASC',
                    (post_id,)
                )
            
            rows = cursor.fetchall()
            return [Comment.from_db_row(row) for row in rows]
    
    @staticmethod
    def get_all_pending_comments():
        """
        Retrieve all pending (unapproved) comments.
        
        Returns:
            list: List of Comment objects
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                'SELECT * FROM comments WHERE approved = 0 ORDER BY created_at DESC'
            )
            rows = cursor.fetchall()
            return [Comment.from_db_row(row) for row in rows]
    
    @staticmethod
    def get_comment_by_id(comment_id):
        """
        Retrieve a single comment by ID.
        
        Args:
            comment_id (int): Comment ID
            
        Returns:
            Comment: Comment object or None if not found
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM comments WHERE id = ?', (comment_id,))
            row = cursor.fetchone()
            return Comment.from_db_row(row)
    
    @staticmethod
    def create_comment(post_id, author_name, author_email, content):
        """
        Create a new comment (unapproved by default).
        
        Args:
            post_id (int): Post ID
            author_name (str): Comment author name
            author_email (str): Comment author email
            content (str): Comment content
            
        Returns:
            int: ID of the created comment
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                '''INSERT INTO comments 
                   (post_id, author_name, author_email, content, approved) 
                   VALUES (?, ?, ?, ?, 0)''',
                (post_id, author_name, author_email, content)
            )
            conn.commit()
            return cursor.lastrowid
    
    @staticmethod
    def approve_comment(comment_id):
        """
        Approve a comment for public display.
        
        Args:
            comment_id (int): Comment ID
            
        Returns:
            bool: True if successful
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                'UPDATE comments SET approved = 1 WHERE id = ?',
                (comment_id,)
            )
            conn.commit()
            return cursor.rowcount > 0
    
    @staticmethod
    def delete_comment(comment_id):
        """
        Delete a comment.
        
        Args:
            comment_id (int): Comment ID
            
        Returns:
            bool: True if successful
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM comments WHERE id = ?', (comment_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    @staticmethod
    def get_comment_count(post_id):
        """
        Get the count of approved comments for a post.
        
        Args:
            post_id (int): Post ID
            
        Returns:
            int: Number of approved comments
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                'SELECT COUNT(*) as count FROM comments WHERE post_id = ? AND approved = 1',
                (post_id,)
            )
            row = cursor.fetchone()
            return row['count'] if row else 0


class AdminController:
    """
    Controller for admin authentication and management.
    """
    
    @staticmethod
    def authenticate(username, password):
        """
        Authenticate an admin user.
        
        Args:
            username (str): Admin username
            password (str): Admin password
            
        Returns:
            Admin: Admin object if authentication successful, None otherwise
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                'SELECT * FROM admins WHERE username = ?',
                (username,)
            )
            row = cursor.fetchone()
            
            if row is None:
                return None
            
            admin = Admin.from_db_row(row)
            
            if check_password(password, admin.password_hash):
                return admin
            
            return None
    
    @staticmethod
    def create_admin(username, password):
        """
        Create a new admin user.
        
        Args:
            username (str): Admin username
            password (str): Admin password
            
        Returns:
            int: ID of the created admin or None if username exists
        """
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Check if username already exists
            cursor.execute('SELECT id FROM admins WHERE username = ?', (username,))
            if cursor.fetchone() is not None:
                return None
            
            password_hash = hash_password(password)
            cursor.execute(
                'INSERT INTO admins (username, password_hash) VALUES (?, ?)',
                (username, password_hash)
            )
            conn.commit()
            return cursor.lastrowid

