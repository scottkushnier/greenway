"""Flask application for 'flask run': just make the app, defined elsewhere."""


from dotenv import load_dotenv
from create_app import create_app

load_dotenv()

if __name__ == '__main__':
    app = create_app()
    app.run(host="0.0.0.0", port=5000)
