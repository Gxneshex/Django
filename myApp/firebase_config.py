import firebase_admin
from firebase_admin import credentials, firestore
from django.conf import settings
import os

key_path = os.path.join(settings.BASE_DIR, 'firebase_key.json')

if not firebase_admin._apps:
    cred = credentials.Certificate(key_path)
    firebase_admin.initialize_app(cred)

db = firestore.client()
