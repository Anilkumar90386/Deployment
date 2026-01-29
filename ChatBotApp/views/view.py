import logging
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ViewSet

logger = logging.getLogger(__name__)

class ViewViewSet(ViewSet):

    __instance =None
    def __new__(cls, *args, **kwargs):
        if cls.__instance is None:
            cls.__instance = super(ViewSet, cls).__new__(cls)
        return cls.__instance

    def __init__(self, **kwargs):
        if not hasattr(self, 'initialized'):
            super().__init__(**kwargs)
            self.initialized = True

    @action(methods=['get'], detail=False)
    def get_view(self, request):
        try:
            logger.info(f"Request received : {request.data}")
            response = {'message': 'Hello World'}
            return Response(response, status=status.HTTP_200_OK)
        except Exception as e:
            logger.error(e)