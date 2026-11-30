<?php
// Configuración de la página (puede incluir configuraciones adicionales)
$title = "Aula Virtual - Interiores";
?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?php echo $title; ?></title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header>
        <h1>Aula Virtual</h1>
        <p>Accede a recursos exclusivos y gestiona tu aprendizaje con Interiores</p>
    </header>
    <main>
        <section class="intro">
            <p>
                Bienvenido al Aula Virtual. Aquí encontrarás materiales, recursos y herramientas para aprovechar al máximo los cursos en los que estás inscrito.
            </p>
        </section>
        <section class="features">
            <article>
                <h2>Acceso a Materiales</h2>
                <p>Descarga materiales del curso, incluyendo presentaciones, vídeos y ejercicios.</p>
                <a href="materiales.php" class="btn">Ver Materiales</a>
            </article>
            <article>
                <h2>Calendario de Clases</h2>
                <p>Consulta el cronograma de tus clases, talleres y actividades del curso.</p>
                <a href="calendario.php" class="btn">Ver Calendario</a>
            </article>
            <article>
                <h2>Soporte Técnico</h2>
                <p>¿Tienes algún problema? Ponte en contacto con nuestro equipo de soporte para recibir ayuda.</p>
                <a href="soporte.php" class="btn">Obtener Ayuda</a>
            </article>
        </section>
    </main>
    <footer>
        <section class="contact">
            <h3>Contacto</h3>
            <p>Email: <a href="mailto:aula@interiores.es">aula@interiores.es</a></p>
            <p>Teléfono: <a href="tel:+34911222333">+34 911 222 333</a></p>
        </section>
        <p>© 2024 Interiores. Todos los derechos reservados.</p>
    </footer>
</body>
</html>

