from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from celery.result import AsyncResult
from celery import states
from clientapp.scraper import scrape_apollo_testimonials


@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    username = request.data.get("username")
    password = request.data.get("password")
    if not username or not password:
        return Response({"error": "Username and password required"}, status=400)

    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already exists"}, status=400)

    user = User.objects.create_user(username=username, password=password)
    return Response({"message": "User created successfully", "username": user.username})

# @api_view(['POST'])
# @permission_classes([AllowAny])
# def login(request):
#     username = request.data.get("username")
#     password = request.data.get("password")
#     user = authenticate(request._request, username=username, password=password)
#
#     if user is not None:
#         login(request._request, user)
#         return Response({"message": "Login successful"})
#     return Response({"error": "Invalid credentials"}, status=400)

@api_view(['POST'])
@permission_classes([AllowAny])
def login_api(request):
    username = request.data.get("username")
    password = request.data.get("password")
    user = authenticate(request._request, username=username, password=password)

    if user is not None:
        login(request._request, user)   # 2 args: request + user
        return Response({"message": "Login successful"})
    return Response({"error": "Invalid credentials"}, status=400)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_api(request):
    logout(request._request)
    return Response({"message": "Logged out successfully"})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def home(request):
    return Response({"message": f"Welcome {request.user.username}"})

from django.core.cache import cache


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def scrap_post(request):
    try:
        task = scrape_apollo_testimonials.delay()
        return Response(
            {
                "status": "pending",
                "job_id": task.id,
                "message": "Scraping started. Check status with job_id."
            }
        )
    except Exception as e:
        return Response({"status": "error", "message": str(e)}, status=500)

        # data = cache.get("apollo_testimonials")
    # if not check_daily_quota(request.user, request.path, limit=10):
    #     return Response({"detail": "Daily quota exceeded (5 requests max)."}, status=429)
    # try:
    #     data = cache.get("apollo_testimonials")
    #
    #     if not data:
    #         # Trigger background scraping
    #         scrape_apollo_testimonials.delay()
    #         return Response(
    #             {"status": "pending", "message": "Scraping in background. Try again soon."}
    #         )
    #
    #     return Response({"status": "success", "testimonials": data}, safe=False)
    #
    # except Exception as e:
    #     return Response({"status": "error", "message": str(e)}, status=500)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def job_status(request, job_id):
    result = AsyncResult(job_id)
    # result = cache.get(job_id)


    if result.state == states.PENDING:
        return Response({"status": "pending"})
    elif result.state == states.FAILURE:
        return Response({"status": "error", "message": str(result.result)}, status=500)
    elif result.state == states.SUCCESS:
        return Response({"status": "success", "data": result.result})
    else:
        return Response({"status": result.state})