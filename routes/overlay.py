
from flask import Blueprint, jsonify, request
from bson import ObjectId
from models.overlay_model import mongo, make_overlay_doc
from datetime import datetime


overlay_bp = Blueprint("overlay_bp", __name__)


varOcg = lambda: mongo.db.overlays


def serialize(o):
    return {
        "_id": str(o.get("_id")),
        "type": o.get("type"),
        "content": o.get("content"),
        "position": o.get("position"),
        "size": o.get("size"),
        "color": o.get("color"),
        "meta": o.get("meta"),
        "created_at": o.get("created_at").isoformat() if o.get("created_at") else None,
        "updated_at": o.get("updated_at").isoformat() if o.get("updated_at") else None,
    }

@overlay_bp.route("", methods=["POST"])
@overlay_bp.route("/", methods=["POST"])
def create_overlay():
    data = request.get_json(force=True, silent=True)
    if not data or "content" not in data:
        return jsonify({"error": "content is required"}), 400

    doc = make_overlay_doc(data)
    res = varOcg().insert_one(doc)
    created = varOcg().find_one({"_id": res.inserted_id})
    return jsonify(serialize(created)), 201


@overlay_bp.route("", methods=["GET"])
@overlay_bp.route("/", methods=["GET"])
def list_overlays():
    docs = varOcg().find().sort("created_at", -1)
    return jsonify([serialize(d) for d in docs]), 200


@overlay_bp.route("/<id>", methods=["GET"])
def get_overlay(id):
    try:
        o = varOcg().find_one({"_id": ObjectId(id)})
    except:
        return jsonify({"error": "invalid id"}), 400
    if not o:
        return jsonify({"error": "not found"}), 404
    return jsonify(serialize(o)), 200


@overlay_bp.route("/<id>", methods=["PUT"])
def update_overlay(id):
    data = request.get_json(force=True, silent=True)
    if data is None:
        return jsonify({"error": "invalid payload"}), 400
    data["updated_at"] = datetime.utcnow()
    try:
        res = varOcg().update_one({"_id": ObjectId(id)}, {"$set": data})
    except:
        return jsonify({"error": "invalid id"}), 400
    if res.matched_count == 0:
        return jsonify({"error": "not found"}), 404
    o = varOcg().find_one({"_id": ObjectId(id)})
    return jsonify(serialize(o)), 200


@overlay_bp.route("/<id>", methods=["DELETE"])
def delete_overlay(id):
    try:
        res = varOcg().delete_one({"_id": ObjectId(id)})
    except:
        return jsonify({"error": "invalid id"}), 400
    if res.deleted_count == 0:
        return jsonify({"error": "not found"}), 404
    return jsonify({"message": "deleted"}), 200
