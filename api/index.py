from app import app

# Vercel requires the app itself to be returned or a handler function.
# For Flask, exporting the 'app' object is usually enough if 'vercel.json' is configured correctly.
def handler(request):
    return app
