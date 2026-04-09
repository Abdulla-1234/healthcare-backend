from rest_framework import serializers
from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Patient
        fields = [
            'id', 'created_by', 'name', 'age', 'gender',
            'contact_number', 'address', 'medical_history',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']

    def validate_age(self, value):
        if value < 0 or value > 150:
            raise serializers.ValidationError("Age must be between 0 and 150.")
        return value

    def validate_gender(self, value):
        valid = [choice[0] for choice in Patient.GENDER_CHOICES]
        if value not in valid:
            raise serializers.ValidationError(
                f"Gender must be one of: {', '.join(valid)}"
            )
        return value
