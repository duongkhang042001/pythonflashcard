# Expose our authentication dependencies
from app.dependencies.authenticate import user
from app.dependencies.route_protection import require_auth, optional_auth