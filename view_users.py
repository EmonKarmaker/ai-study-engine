"""
View All Registered Users
Run this script to see all users in the database.

Usage:
    python view_users.py
"""

import sqlite3
from pathlib import Path

# Get database path (same directory as this script)
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "users.db"

def view_all_users():
    """Display all registered users from the database."""
    print(f"\n📁 Database location: {DB_PATH}")
    print(f"📁 Database exists: {DB_PATH.exists()}\n")
    
    if not DB_PATH.exists():
        print("❌ Database not found!")
        print("👉 Run the app first and sign up a user to create the database.")
        print(f"👉 Expected location: {DB_PATH}\n")
        return
    
    try:
        conn = sqlite3.connect(str(DB_PATH))
        cursor = conn.cursor()
        cursor.execute('SELECT id, email, name, password_hash, created_at FROM users')
        rows = cursor.fetchall()
        conn.close()
        
        if not rows:
            print("📭 No users registered yet.\n")
            return
        
        print("=" * 90)
        print("📋 REGISTERED USERS")
        print("=" * 90)
        print(f"{'ID':<5} {'Email':<30} {'Name':<20} {'Created At':<25}")
        print("-" * 90)
        
        for row in rows:
            user_id, email, name, password_hash, created_at = row
            print(f"{user_id:<5} {email:<30} {name:<20} {str(created_at):<25}")
        
        print("-" * 90)
        print(f"Total Users: {len(rows)}")
        print("=" * 90)
        
        # Show password hashes separately (for debugging)
        print("\n🔐 PASSWORD HASHES (SHA-256):")
        print("-" * 90)
        for row in rows:
            user_id, email, name, password_hash, created_at = row
            print(f"{email}: {password_hash[:40]}...")
        print()
        
    except Exception as e:
        print(f"❌ Error reading database: {e}\n")

if __name__ == "__main__":
    view_all_users()
