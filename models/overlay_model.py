from flask_pymongo import PyMongo
from datetime import datetime

mongo = PyMongo()

def init_db(app):
    mongo.init_app(app)

def make_overlay_doc(data):
    doc = {
      "type": data.get("type", "text"),
      "content": data.get("content", ""),
      "position": data.get("position", {"x": 0, "y": 0}),
      "size": data.get("size", {"width": 100, "height": 50}),
      "color": data.get("color", "white"),
      "meta": data.get("meta", {}),
      "created_at": datetime.utcnow(),
      "updated_at": datetime.utcnow()
    }
    return doc
