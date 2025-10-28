"""
Main entry point for the Blog Comment System application.
This module initializes and runs the Flask application.

NOTE: Run 'run.py' from the project root instead of this file directly.
"""
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.routes import create_app


def main():
    """
    Main function to run the Flask application.
    """
    app = create_app()
    
    print("=" * 60)
    print("Blog Comment System - Flask Application")
    print("=" * 60)
    print("\nServer is starting...")
    print("\n📝 Access the application at: http://127.0.0.1:5000")
    print("\n🔐 Default admin credentials:")
    print("   Username: admin")
    print("   Password: admin123")
    print("\n💡 Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    # Run the Flask development server
    app.run(debug=True, host='0.0.0.0', port=5000)


if __name__ == '__main__':
    main()

