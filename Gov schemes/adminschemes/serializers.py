from rest_framework import serializers
from .models import Scheme
import datetime

class SchemeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Scheme
        fields = '__all__'

    def to_internal_value(self, data):
        if 'date' in data:
            original_date = data['date']
            parsed_date = None

            # Try DD-MM-YYYY first
            try:
                parsed_date = datetime.datetime.strptime(original_date, "%d-%m-%Y").date()
            except ValueError:
                try:
                    # Fallback: try YYYY-MM-DD
                    parsed_date = datetime.datetime.strptime(original_date, "%Y-%m-%d").date()
                except ValueError:
                    raise serializers.ValidationError({
                        'date': 'Date must be in DD-MM-YYYY or YYYY-MM-DD format.'
                    })

            data['date'] = parsed_date

        return super().to_internal_value(data)

    def to_representation(self, instance):
        # Always return date in DD-MM-YYYY format
        rep = super().to_representation(instance)
        rep['date'] = instance.date.strftime("%d-%m-%Y")
        return rep
