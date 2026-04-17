# Placeholder - will be implemented in API endpoints task
from rest_framework import generics

class TaskListCreateView(generics.ListCreateAPIView):
    pass

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    pass

class TaskCancelView(generics.GenericAPIView):
    pass

class TaskDepartedView(generics.GenericAPIView):
    pass

class TaskArrivedView(generics.GenericAPIView):
    pass

class TaskStartView(generics.GenericAPIView):
    pass

class TaskFinishView(generics.GenericAPIView):
    pass

class TaskConfirmView(generics.GenericAPIView):
    pass

class TaskDisputeView(generics.GenericAPIView):
    pass

class TaskImageUploadView(generics.CreateAPIView):
    pass

class OfferListCreateView(generics.ListCreateAPIView):
    pass

class OfferAcceptView(generics.GenericAPIView):
    pass

class OfferDetailView(generics.RetrieveDestroyAPIView):
    pass
