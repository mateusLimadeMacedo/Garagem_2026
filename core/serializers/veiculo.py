from rest_framework.serializers import ModelSerializer

from core.models import Veiculo

class VeiculoSerializer(ModelSerializer):
    
    class Meta:
        modelo = Veiculo
        fields = '__all__'