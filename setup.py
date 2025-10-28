"""
Setup script for Blog Comment System
Initializes the database and creates default admin user
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import init_db, create_default_admin


def setup():
    """
    Initialize the application database and create default admin.
    """
    print("=" * 60)
    print("Blog Comment System - Setup")
    print("=" * 60)
    print("\n🔧 Initializing database...")
    
    try:
        init_db()
        print("✅ Database tables created successfully!")
        
        create_default_admin()
        print("✅ Default admin user created!")
        
        print("\n" + "=" * 60)
        print("Setup completed successfully! 🎉")
        print("=" * 60)
        print("\n📝 Default admin credentials:")
        print("   Username: admin")
        print("   Password: admin123")
        print("\n💡 Run the application with: python app/main.py")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error during setup: {e}")
        sys.exit(1)


if __name__ == '__main__':
    setup()

