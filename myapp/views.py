from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['POST'])
def register_user(request):
    name = request.data.get('name')
    email = request.data.get('email')

    # Here you could save to DB, but for now just return what was received
    return Response({
        "status": "success",
        "received": {
            "name": name,
            "email": email
        }
    })