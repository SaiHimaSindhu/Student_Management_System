import json
from django.http import JsonResponse
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.http import require_http_methods
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_http_methods

from .models import Student

@require_GET
def student_list_api(request):

    students = Student.objects.all()

    data = []

    for student in students:
        data.append({
            "id": student.id,
            "full_name": student.full_name,
            "roll_number": student.roll_number,
            "email": student.email,
            "phone_number": student.phone_number,
            "course": student.course,
            "year": student.year,
            "address": student.address,
            "status": student.status,
            "created_at": student.created_at.isoformat(),
            "updated_at": student.updated_at.isoformat()
        })

    return JsonResponse(data, safe=False)

# POST API - Add a new student
@csrf_exempt
@require_POST
def student_create_api(request):

    try:
        data = json.loads(request.body)

        if not isinstance(data, dict):
            return JsonResponse({
                "error": "JSON data must be an object"
            }, status=400)

        required_fields = [
            "full_name",
            "roll_number",
            "email",
            "phone_number",
            "course",
            "year",
            "address"
        ]

        missing_fields = [
            field for field in required_fields if not data.get(field)
        ]

        if missing_fields:
            return JsonResponse({
                "error": "Missing required fields",
                "fields": missing_fields
            }, status=400)

        student = Student(
            full_name=data["full_name"],
            roll_number=data["roll_number"],
            email=data["email"],
            phone_number=data["phone_number"],
            course=data["course"],
            year=data["year"],
            address=data["address"],
            status=data.get("status", "active")
        )

        student.full_clean()
        student.save()

        return JsonResponse({
            "message": "Student created successfully",
            "student_id": student.id
        }, status=201)

    except json.JSONDecodeError:
        return JsonResponse({
            "error": "Invalid JSON format"
        }, status=400)

    except ValidationError as e:
        return JsonResponse({
            "error": e.message_dict if hasattr(e, "message_dict")
                     else e.messages
        }, status=400)

    except IntegrityError:
        return JsonResponse({
            "error": "A student with this roll number already exists"
        }, status=400)



@csrf_exempt
@require_http_methods(["PUT"])
def student_update_api(request, student_id):

    try:
        student = get_object_or_404(Student, id=student_id)

        data = json.loads(request.body)

        required_fields = [
            "full_name",
            "roll_number",
            "email",
            "phone_number",
            "course",
            "year",
            "address"
        ]

        missing_fields = [
            field for field in required_fields
            if not data.get(field)
        ]

        if missing_fields:
            return JsonResponse({
                "error": "Missing required fields",
                "fields": missing_fields
            }, status=400)

        student.full_name = data["full_name"]
        student.roll_number = data["roll_number"]
        student.email = data["email"]
        student.phone_number = data["phone_number"]
        student.course = data["course"]
        student.year = data["year"]
        student.address = data["address"]
        student.status = data.get("status", student.status)

        student.full_clean()
        student.save()

        return JsonResponse({
            "message": "Student updated successfully",
            "student_id": student.id
        }, status=200)

    except json.JSONDecodeError:
        return JsonResponse({
            "error": "Invalid JSON format"
        }, status=400)

    except ValidationError as e:
        return JsonResponse({
            "error": e.message_dict if hasattr(e, "message_dict")
            else e.messages
        }, status=400)

    except IntegrityError:
        return JsonResponse({
            "error": "Database integrity error"
        }, status=400)


@csrf_exempt
@require_http_methods(["DELETE"])
def student_delete_api(request, student_id):

    try:
        student = Student.objects.get(id=student_id)

        student.delete()

        return JsonResponse({
            "message": "Student deleted successfully",
            "student_id": student_id
        }, status=200)

    except Student.DoesNotExist:
        return JsonResponse({
            "error": "Student not found"
        }, status=404)