import os
import django
import random
from datetime import timedelta, date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth.models import User
from trainings.models import Training

def seed():
    print("Creating users...")
    users = []
    # Avoid duplicate username errors by using a random suffix if running multiple times
    for i in range(100):
        username = f"user_{i}_{random.randint(10000, 99999)}"
        email = f"{username}@example.com"
        user = User(username=username, email=email)
        user.set_password('password123')
        users.append(user)
    
    User.objects.bulk_create(users)
    print(f"Created 100 users.")

    print("Creating trainings...")
    created_users = list(User.objects.all())
    trainings = []
    for i in range(100):
        t = Training(
            title=f"Entrenamiento {i+1}",
            description=f"Descripción para el entrenamiento {i+1}. Este es un entrenamiento generado automáticamente.",
            date=date.today() - timedelta(days=random.randint(0, 30)),
            duration=random.choice([30, 45, 60, 90, 120]),
            assigned_user=random.choice(created_users)
        )
        trainings.append(t)
    
    Training.objects.bulk_create(trainings)
    print(f"Created 100 trainings.")

if __name__ == '__main__':
    seed()
