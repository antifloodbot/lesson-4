from django.db import DatabaseError, connection
from django.http import HttpResponse
from django.utils.html import escape


def index(request):
    """Home page that also checks the PostgreSQL connection."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT version()")
            db_version = cursor.fetchone()[0]
        status, message = 200, f"Connected to PostgreSQL: {db_version}"
    except DatabaseError as exc:
        status, message = 500, f"Database connection failed: {exc}"

    html = (
        "<!DOCTYPE html><html><head><title>Django + PostgreSQL + Nginx</title></head>"
        "<body><h1>Django is running behind Nginx</h1>"
        f"<p>{escape(message)}</p></body></html>"
    )
    return HttpResponse(html, status=status)
