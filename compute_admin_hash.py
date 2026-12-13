"""Generate a Werkzeug password hash for the default admin account."""

from werkzeug.security import generate_password_hash
print(generate_password_hash('admin123'))
