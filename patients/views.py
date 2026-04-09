from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Patient
from .serializers import PatientSerializer


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def patient_list_create(request):
    if request.method == 'GET':
        patients = Patient.objects.filter(created_by=request.user)
        serializer = PatientSerializer(patients, many=True)
        return Response(serializer.data)

    serializer = PatientSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(created_by=request.user)
        return Response(
            {'message': 'Patient created successfully.', 'patient': serializer.data},
            status=status.HTTP_201_CREATED,
        )
    return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def patient_detail(request, pk):
    try:
        patient = Patient.objects.get(pk=pk, created_by=request.user)
    except Patient.DoesNotExist:
        return Response(
            {'error': 'Patient not found or you do not have permission to access it.'},
            status=status.HTTP_404_NOT_FOUND,
        )

    if request.method == 'GET':
        return Response(PatientSerializer(patient).data)

    if request.method == 'PUT':
        serializer = PatientSerializer(patient, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {'message': 'Patient updated successfully.', 'patient': serializer.data}
            )
        return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    # DELETE
    patient.delete()
    return Response(
        {'message': 'Patient deleted successfully.'},
        status=status.HTTP_200_OK,
    )
