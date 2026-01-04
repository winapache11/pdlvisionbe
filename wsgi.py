from flask import Flask
from flask_cors import CORS
from apis.inquiryapi import inquiry_bp  # Import the inquiryapi blueprint
from apis.accountapi import accounts_bp  # Import the accountapi blueprint

app = Flask(__name__)

# Configure CORS
CORS(app, resources={
    r"/api/*": {
        "origins": [
            "http://145.79.10.6",
            "http://localhost:5175",
            "http://127.0.0.1:5175",
            "https://145.79.10.6",
            "https://localhost",
            "https://127.0.0.1",
            "https://dev.xavierfabrega.com",
            "https://api.xavierfabrega.com",
            "http://xavierfabrega.com",
            "http://www.xavierfabrega.com",
            "https://xavierfabrega.com",
            "https://www.xavierfabrega.com",
        ],
        "methods": ["GET", "POST", "PUT", "OPTIONS", "DELETE"],
        "supports_credentials": True,
        "allow_headers": ["Content-Type", "Authorization"]
    }
}, send_wildcard=False, always_send=True)  # Ensure only a single allowed origin is sent

@app.after_request
def fix_status_code_for_failed_cors(response):
    # Only change status for actual requests, not OPTIONS preflight
    # Allow OPTIONS preflight to always return 200
    from flask import request
    # Remove the custom 403 logic, let Flask-CORS handle CORS responses
    return response

# Register blueprints
app.register_blueprint(inquiry_bp)  # Register the inquiryapi blueprint
app.register_blueprint(accounts_bp)  # Register the accountapi blueprint
print("Blueprints registered: inquiry_bp")  # Debug print
print("Accounts registered: accounts_bp")  # Debug print

# For Gunicorn compatibility
application = app  # This is important for Gunicorn

if __name__ == '__main__':
    # This block won't be used in production with Gunicorn
    app.run(host='0.0.0.0', port=1213)
    