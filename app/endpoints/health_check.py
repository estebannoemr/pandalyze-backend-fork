from flask import Blueprint, jsonify
from flask_cors import cross_origin

from ..extensions import limiter
from ..models.user_model import User

bp = Blueprint('health_check', __name__)

@bp.route('/healthCheck')
@cross_origin()
def index():
    return 'OK!'


@bp.route('/dbHealthCheck')
@cross_origin()
@limiter.limit("30 per minute")
def db_health_check():
    """Hace una lectura real a la base (para el monitor externo y para que
    Supabase cuente actividad). No devuelve datos, solo el estado."""
    try:
        User.query.count()
        return jsonify({"status": "ok"}), 200
    except Exception:
        return jsonify({"status": "error"}), 503
