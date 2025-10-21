import os
import sys
import django
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.management import call_command
from django.conf import settings

def create_database():
    try:
        conn = psycopg2.connect(
            host=settings.DATABASES['default']['HOST'],
            port=settings.DATABASES['default']['PORT'],
            user=settings.DATABASES['default']['USER'],
            password=settings.DATABASES['default']['PASSWORD'],
            database='postgres'
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (settings.DATABASES['default']['NAME'],))
        exists = cursor.fetchone()
        
        if not exists:
            print(f"Creating database '{settings.DATABASES['default']['NAME']}'...")
            cursor.execute(f"CREATE DATABASE {settings.DATABASES['default']['NAME']}")
            print("Database created successfully!")
        else:
            print("Database already exists!")
            
        cursor.close()
        conn.close()
        
    except psycopg2.Error as e:
        print(f"Error creating database: {e}")
        print("Please make sure PostgreSQL is running and accessible.")
        sys.exit(1)

def init_database():
    print("Initializing database...")
    
    print("1. Creating database if not exists...")
    create_database()
    
    print("2. Creating migrations...")
    call_command('makemigrations')
    
    print("3. Applying migrations...")
    call_command('migrate')
    
    print("4. Loading fixtures...")
    call_command('loaddata', 'fixtures/roles.json')
    call_command('loaddata', 'fixtures/business_elements.json')
    call_command('loaddata', 'fixtures/access_rules.json')
    
    print("5. Creating admin user...")
    from apps.authentication.models import User, Role
    
    admin_role = Role.objects.get(name='admin')
    admin_user, created = User.objects.get_or_create(
        email='admin@example.com',
        defaults={
            'first_name': 'Admin',
            'last_name': 'User',
            'is_active': True,
            'role': admin_role
        }
    )
    
    if created:
        admin_user.set_password('admin123')
        admin_user.save()
        print("   Admin user created: admin@example.com / admin123")
    else:
        print("   Admin user already exists")
    
    print("6. Creating test users...")
    user_role = Role.objects.get(name='user')
    manager_role = Role.objects.get(name='manager')
    
    test_users = [
        {'email': 'user@example.com', 'role': user_role, 'name': 'Test User'},
        {'email': 'manager@example.com', 'role': manager_role, 'name': 'Test Manager'},
    ]
    
    for user_data in test_users:
        user, created = User.objects.get_or_create(
            email=user_data['email'],
            defaults={
                'first_name': user_data['name'].split()[0],
                'last_name': user_data['name'].split()[1],
                'is_active': True,
                'role': user_data['role']
            }
        )
        
        if created:
            user.set_password('test123')
            user.save()
            print(f"   {user_data['name']} created: {user_data['email']} / test123")
        else:
            print(f"   {user_data['name']} already exists")
    
    print("\nDatabase initialization completed!")
    print("\nAvailable users:")
    print("- admin@example.com / admin123 (Admin)")
    print("- user@example.com / test123 (User)")
    print("- manager@example.com / test123 (Manager)")

if __name__ == '__main__':
    init_database()
