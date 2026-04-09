from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from patients.models import Patient
from .models import PatientDoctorMapping
from .serializers import MappingSerializer


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def mapping_list_create(request):
    if request.method == 'GET':
        mappings = PatientDoctorMapping.objects.all()
        serializer = MappingSerializer(mappings, many=True)
        return Response(serializer.data)

    serializer = MappingSerializer(data=request.data)
    if serializer.is_valid():
        # Ensure the patient belongs to the requesting user
        patient = serializer.validated_data['patient']
        if patient.created_by != request.user:
            return Response(
                {'error': 'You can only assign doctors to your own patients.'},
                status=status.HTTP_403_FORBIDDEN,
            )
        serializer.save()
        return Response(
            {'message': 'Doctor assigned to patient successfully.', 'mapping': serializer.data},
            status=status.HTTP_201_CREATED,
        )
    return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def mapping_by_patient(request, patient_id):
    try:
        patient = Patient.objects.get(pk=patient_id, created_by=request.user)
    except Patient.DoesNotExist:
        return Response(
            {'error': 'Patient not found or you do not have permission to view their records.'},
            status=status.HTTP_404_NOT_FOUND,
        )
    mappings = PatientDoctorMapping.objects.filter(patient=patient)
    serializer = MappingSerializer(mappings, many=True)
    return Response(serializer.data)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def mapping_delete(request, pk):
    try:
        mapping = PatientDoctorMapping.objects.get(pk=pk)
    except PatientDoctorMapping.DoesNotExist:
        return Response({'error': 'Mapping not found.'}, status=status.HTTP_404_NOT_FOUND)

    # Only the owner of the patient can remove the mapping
    if mapping.patient.created_by != request.user:
        return Response(
            {'error': 'You do not have permission to remove this mapping.'},
            status=status.HTTP_403_FORBIDDEN,
        )

    mapping.delete()
    return Response({'message': 'Doctor removed from patient successfully.'}, status=status.HTTP_200_OK)
