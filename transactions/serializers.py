from rest_framework import serializers
from .models import AppointmentModel, CustomerModel

# Creamos esta clase ya que no tenemos un view de Customer, y se tendrá que mandar en el body de Appoitment.
class CustomerSerializer (serializers.ModelSerializer):
    class Meta:
        model = CustomerModel
        fields = '__all__'

class AppointmentSerializer(serializers.ModelSerializer):
    customer = CustomerSerializer() # Le indicamos que no se espera un ID, si no, un objeto de tipo Customer.

    class Meta:
        model = AppointmentModel
        fields = '__all__'

    def create(self, validated_data):
        customer = validated_data.pop('customer')

        # Realizamos busqueda a través del método get_or_create():
        customer, _ = CustomerModel.objects.get_or_create(
            email=customer.get('email'),
            document_number=customer.get('docuement_number'),
            defaults=customer
        )

        #Aquí devolvemos el resto de datos, fuera de customer. 
        appointment = AppointmentModel.objects.create(
            customer=customer,
            **validated_data
        )

        return appointment