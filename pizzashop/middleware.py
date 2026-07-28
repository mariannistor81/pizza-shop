from django.core.exceptions import PermissionDenied


class AdminAccessMiddleware:
    """
    Un user autentificat care NU e staff (adica un cont normal, nu Admin/Super Admin)
    si incearca sa acceseze /admin/ primeste direct pagina 403 Forbidden, in loc sa
    fie trimis la formularul de login al admin-ului.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith('/admin/') and request.user.is_authenticated and not request.user.is_staff:
            raise PermissionDenied('Nu ai permisiunea sa accesezi panoul de administrare.')
        return self.get_response(request)
