from django.http import HttpResponse
from reportlab.pdfgen import canvas
from django.core.mail import send_mail


def generar_pdf(request):

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        'attachment; filename="reporte_destinos.pdf"'
    )

    pdf = canvas.Canvas(response)

    pdf.setTitle("Reporte de Destinos")

    pdf.drawString(
        100,
        800,
        "REPORTE DE DESTINOS TURISTICOS"
    )

    pdf.drawString(
        100,
        770,
        "Laboratorio 09 - Django"
    )

    pdf.drawString(
        100,
        730,
        "Karen Alexandra Alvarez Molina"
    )

    pdf.save()

    return response


def enviar_email(request):

    send_mail(
        'Prueba Django',
        'Este es un correo enviado desde Django.',
        'admin@django.com',
        ['destino@correo.com'],
        fail_silently=False,
    )

    return HttpResponse(
        'Correo enviado correctamente'
    )