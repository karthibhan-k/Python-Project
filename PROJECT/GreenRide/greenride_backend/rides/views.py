from rest_framework import status, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import authenticate, get_user_model
from bson import ObjectId
from .mongodb import rides_col, bookings_col
from .serializers import UserSerializer, RideSerializer, BookingSerializer

User = get_user_model()

class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Account created successfully!"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)
        if user:
            return Response({
                "username": user.username,
                "role": user.role,
                "message": "Login successful!"
            })
        return Response({"error": "Invalid username or password."}, status=status.HTTP_401_UNAUTHORIZED)

class RideListCreateView(APIView):
    permission_classes = [permissions.AllowAny] # For simplicity in this demo

    def get(self, request):
        driver = request.query_params.get('driver')
        source = request.query_params.get('source')
        destination = request.query_params.get('destination')

        query = {}
        if driver:
            query['driver'] = driver
        if source and destination:
            query['source'] = {'$regex': f"^{source}$", '$options': 'i'}
            query['destination'] = {'$regex': f"^{destination}$", '$options': 'i'}
            query['seats'] = {'$gt': 0}

        rides = list(rides_col.find(query))
        for ride in rides:
            ride['_id'] = str(ride['_id'])
        
        serializer = RideSerializer(rides, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data
        ride = {
            "source": data.get("source"),
            "destination": data.get("destination"),
            "date": data.get("date"),
            "time": data.get("time"),
            "seats": int(data.get("seats")),
            "driver": data.get("driver")
        }
        res = rides_col.insert_one(ride)
        return Response({"message": "Ride posted successfully!", "id": str(res.inserted_id)}, status=status.HTTP_201_CREATED)

class BookingView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        passenger = request.query_params.get('passenger')
        if not passenger:
            return Response({"error": "Passenger required."}, status=status.HTTP_400_BAD_REQUEST)
        
        bookings = list(bookings_col.find({"passenger": passenger}))
        for b in bookings:
            b['_id'] = str(b['_id'])
        
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data)

    def post(self, request):
        try:
            ride_id = request.data.get('ride_id')
            passenger = request.data.get('passenger')

            if not ride_id or not passenger:
                return Response({"error": "Ride ID and passenger required."}, status=status.HTTP_400_BAD_REQUEST)

            ride = rides_col.find_one({"_id": ObjectId(ride_id)})
            if not ride:
                return Response({"error": "Ride not found."}, status=status.HTTP_404_NOT_FOUND)

            if int(ride.get('seats', 0)) <= 0:
                return Response({"error": "No seats available."}, status=status.HTTP_400_BAD_REQUEST)

            if bookings_col.find_one({"ride_id": ride_id, "passenger": passenger}):
                return Response({"error": "Already booked."}, status=status.HTTP_409_CONFLICT)

            # Update seats
            rides_col.update_one({"_id": ObjectId(ride_id)}, {"$inc": {"seats": -1}})

            booking = {
                "ride_id": ride_id,
                "passenger": passenger,
                "source": ride["source"],
                "destination": ride["destination"],
                "date": ride["date"],
                "time": ride["time"],
                "driver": ride.get("driver", "Unknown")
            }
            bookings_col.insert_one(booking)
            return Response({"message": "Ride booked successfully!"}, status=status.HTTP_201_CREATED)
        except Exception as e:
            import traceback
            traceback.print_exc()
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
