from django.http import JsonResponse
from django.core.cache import caches
from datetime import datetime


class DailyRateLimitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.cache = caches["rate_limit"]
        self.limit = 50

    def __call__(self, request):
        user = request.user if request.user.is_authenticated else None
        identifier = str(user.id) if user else self.get_client_ip(request)

        # 🎯 Tenant-aware key (using schema_name from django-tenants)
        tenant_identifier = getattr(request.tenant, "schema_name", "public")

        today = datetime.now().strftime("%Y-%m-%d")
        key = f"daily-limit:{tenant_identifier}:{identifier}:{today}"

        current = self.cache.get(key, 0)

        if current >= self.limit:
            return JsonResponse({
                "status": "error",
                "message": f"Daily request limit (50) exceeded for tenant '{tenant_identifier}'. Try again tomorrow."
            }, status=429)

        if current == 0:
            # expire key at midnight
            midnight = datetime.now().replace(hour=23, minute=59, second=59)
            ttl = int((midnight - datetime.now()).total_seconds())
            self.cache.set(key, 1, timeout=ttl)
        else:
            self.cache.incr(key)

        return self.get_response(request)

    def get_client_ip(self, request):
        x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
        if x_forwarded_for:
            return x_forwarded_for.split(",")[0]
        return request.META.get("REMOTE_ADDR")
