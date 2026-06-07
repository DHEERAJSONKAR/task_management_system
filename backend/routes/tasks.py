from flask import Blueprint, request
from config.supabase import supabase

tasks_bp = Blueprint("tasks", __name__)

@tasks_bp.route("/test")
def test_tasks():
    return {
        "message": "Tasks Route Working"
    }
@tasks_bp.route("/", methods=["GET"])
def get_tasks():
    result = supabase.table("tasks").select("*").execute()

    return {
        "success": True,
        "data": result.data
    }

@tasks_bp.route("/create", methods=["POST"])
def create_task():
    try:
        data = request.json

        task = {
            "title": data.get("title"),
            "description": data.get("description"),
            "priority": data.get("priority", "Medium"),
            "status": "Pending"
        }

        result = supabase.table("tasks").insert(task).execute()

        return {
            "success": True,
            "data": result.data
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }, 500

 
    
@tasks_bp.route("/update/<task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.json

    result = (
        supabase.table("tasks")
        .update(data)
        .eq("id", task_id)
        .execute()
    )

    return {
        "success": True,
        "data": result.data
    }











@tasks_bp.route("/delete/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    try:
        result = (
            supabase.table("tasks")
            .delete()
            .eq("id", task_id)
            .execute()
        )

        return {
            "success": True,
            "data": result.data
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }, 500    