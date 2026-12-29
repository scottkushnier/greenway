"""Flask application for 'flask run': just make the app, defined elsewhere."""

from dotenv import load_dotenv
from create_app import create_app
import os

load_dotenv()

if __name__ == '__main__':
    host = os.environ.get('HOST')
    port = os.environ.get('PORT')
    app = create_app()
    app.run(host=host, port=port)
