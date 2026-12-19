A multi-color Django 5.2 web application integrated with Firebase Authentication (Email Verification) and Cloud Firestore.

## Features
- **Custom Multi-Color UI:** Responsive Bootstrap 5 layout using template inheritance (`base.html`).
- **Firebase Authentication:** User registration, email link verification, and token verification via `firebase-admin`.
- **Form Validation & Firestore:** Server-side Django form validation saving submissions directly to Cloud Firestore.

## Local Setup
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd myProject
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add your Firebase Admin service account JSON file as `firebase_key.json` in the root directory.
4. Run database migrations and start the server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```