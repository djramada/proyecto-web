import os
from urllib.parse import parse_qs

def generate_txt(course, duration, discount):
    # Precios base por curso
    course_prices = {
        "introduccion": 500,
        "avanzado": 1200,
        "decoracion": 800,
    }
    base_price = course_prices.get(course, 0)
    total_price = base_price * int(duration)
    if discount:
        total_price -= (total_price * int(discount) / 100)

    # Crear contenido del archivo de texto
    content = (
        f"Presupuesto de Formación en Diseño de Interiores\n"
        f"Curso seleccionado: {course.capitalize()}\n"
        f"Duración: {duration} meses\n"
        f"Descuento aplicado: {discount}%\n"
        f"Total a pagar: {total_price}€\n"
    )

    # Crear archivo en el directorio actual
    current_dir = os.getcwd()
    file_path = os.path.join("/tmp", "presupuesto.txt")

    # Escribir el archivo usando UTF-8
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)

    return content

def application(environ, start_response):
    if environ['REQUEST_METHOD'] == 'POST':
        try:
            # Leer datos del formulario
            content_length = int(environ.get('CONTENT_LENGTH', 0))
            body = environ['wsgi.input'].read(content_length)
            form_data = parse_qs(body.decode('utf-8'))
            
            # Obtener valores del formulario
            course = form_data.get('course', [''])[0]
            duration = form_data.get('duration', [''])[0]
            discount = form_data.get('discount', ['0'])[0]

            # Generar archivo TXT
            txt_content = generate_txt(course, duration, discount)

            # Responder con el contenido del archivo
            start_response('200 OK', [('Content-Type', 'text/plain; charset=utf-8')])
            return [txt_content.encode('utf-8')]

        except Exception as e:
            # Manejo de errores
            start_response('500 Internal Server Error', [('Content-Type', 'text/plain; charset=utf-8')])
            return [str(e).encode('utf-8')]
    else:
        # Respuesta para métodos no permitidos
        start_response('405 Method Not Allowed', [('Content-Type', 'text/plain; charset=utf-8')])
        return ["Solo se permite el método POST".encode("utf-8")]
