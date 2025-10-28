"""
Data models for the blog comment system.
"""
from datetime import datetime


class Post:
    """
    Represents a blog post.
    """
    def __init__(self, id=None, title='', content='', author='', 
                 created_at=None, updated_at=None):
        self.id = id
        self.title = title
        self.content = content
        self.author = author
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
    
    @classmethod
    def from_db_row(cls, row):
        """Create a Post instance from a database row."""
        if row is None:
            return None
        return cls(
            id=row['id'],
            title=row['title'],
            content=row['content'],
            author=row['author'],
            created_at=row['created_at'],
            updated_at=row['updated_at']
        )
    
    def to_dict(self):
        """Convert the post to a dictionary."""
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'author': self.author,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }


class Comment:
    """
    Represents a comment on a blog post.
    """
    def __init__(self, id=None, post_id=None, author_name='', 
                 author_email='', content='', approved=False, created_at=None):
        self.id = id
        self.post_id = post_id
        self.author_name = author_name
        self.author_email = author_email
        self.content = content
        self.approved = approved
        self.created_at = created_at or datetime.now()
    
    @classmethod
    def from_db_row(cls, row):
        """Create a Comment instance from a database row."""
        if row is None:
            return None
        return cls(
            id=row['id'],
            post_id=row['post_id'],
            author_name=row['author_name'],
            author_email=row['author_email'],
            content=row['content'],
            approved=bool(row['approved']),
            created_at=row['created_at']
        )
    
    def to_dict(self):
        """Convert the comment to a dictionary."""
        return {
            'id': self.id,
            'post_id': self.post_id,
            'author_name': self.author_name,
            'author_email': self.author_email,
            'content': self.content,
            'approved': self.approved,
            'created_at': self.created_at
        }


class Admin:
    """
    Represents an admin user.
    """
    def __init__(self, id=None, username='', password_hash='', created_at=None):
        self.id = id
        self.username = username
        self.password_hash = password_hash
        self.created_at = created_at or datetime.now()
    
    @classmethod
    def from_db_row(cls, row):
        """Create an Admin instance from a database row."""
        if row is None:
            return None
        return cls(
            id=row['id'],
            username=row['username'],
            password_hash=row['password_hash'],
            created_at=row['created_at']
        )

