# Textos de interfaz en español + página de inicio. Solo datos visibles en la app real / ficha del App Store.
# Sin valoraciones, citas, cifras de usuarios ni precios inventados.

HOME = dict(
    name="Español", locale="es_ES", badge="es-es",
    hubs=dict(use="/es/usos/", bg="/es/fondos/", tip="/es/guias/", crop="/es/recortar-foto/", check="/es/test-foto-profesional/"),
    title="Headshot Maker: foto profesional con IA desde un selfie (LinkedIn y CV)",
    desc=("Convierte un selfie en una foto profesional de estudio para LinkedIn, tu CV o tu web. Elige fondo blanco, "
          "negro, neutro u oficina y obtén el resultado en segundos en tu iPhone."),
    nav=dict(use="Fotos para…", bg="Fondos", tip="Guías", crop="Recortador gratis", get="Descargar la app"),
    eyebrow="Generador de fotos profesionales con IA para iPhone y iPad",
    h1="Una foto profesional a partir de un selfie.",
    sub=("Sube una foto informal, elige un fondo y Headshot Maker la convierte en un retrato limpio, con aspecto de estudio, "
         "para LinkedIn, tu currículum, tu web o la página de tu equipo. Sin estudio y sin cita previa."),
    compat="Descarga gratuita · compras dentro de la app · iPhone y iPad (iOS {min_os}+) · sin cuenta · app en inglés",
    qr="Escanea con la cámara del móvil para descargar la app",
    ba_h2="La misma persona. Un selfie. Cuatro fondos.",
    ba_lead="Un ejemplo real de la app: la foto informal de la izquierda se convirtió en cada una de estas fotos profesionales.",
    before="Antes: selfie informal", after="Después",
    bgs=dict(neutral="Neutro", white="Blanco", black="Negro", office="Oficina"),
    use_h2="Fotos profesionales para cada uso",
    use_lead="Cada uso tiene sus propias reglas de encuadre, fondo y ropa. Elige el tuyo y consulta una guía rápida.",
    bg_h2="Elige tu fondo",
    bg_lead="El fondo marca el tono: nítido y corporativo, elegante y contrastado o cercano. Descubre cuál encaja en tu sector.",
    tools_h2="Herramientas gratuitas",
    crop_h2="Recortador de fotos", crop_p="Recorta cualquier foto al tamaño de LinkedIn, CV, formato carné o redes sociales en tu navegador. No se sube nada.",
    crop_btn="Recortar una foto",
    check_h2="¿Tu foto profesional está lista?", check_p="Ocho preguntas rápidas sobre luz, encuadre, expresión y ropa, con consejos para corregir lo que falte.",
    check_btn="Revisar mi foto",
    tip_h2="Consejos y guías",
    how_h2="Cómo funciona",
    steps=[("Añade un selfie", "Usa una foto de frente, bien iluminada y en la que tu cara se vea con claridad. Una foto casual sirve."),
           ("Elige un fondo", "White, Black, Neutral, Office y más. Toca Create Headshot."),
           ("Guarda y comparte", "Guárdala en Fotos o compártela al momento. Todos los resultados quedan en Headshot History.")],
    features_h2="Lo que obtienes",
    features=[("Resultado de estudio", "Luz limpia, enfoque nítido y aspecto profesional a partir de una foto cotidiana."),
              ("Estilos de fondo", "Blanco, negro, gris neutro, oficina y más para adaptarte a tu sector."),
              ("Ropa de trabajo", "Tu foto sale con un aspecto cuidado y profesional, con americana y camisa."),
              ("Historial", "Todas tus fotos en un solo lugar, con el fondo y la fecha."),
              ("Guardar y compartir", "Un toque para guardarla en Fotos o enviarla a LinkedIn, por correo o a un compañero."),
              ("Sin cuenta", "Empieza al instante, sin registrarte.")],
    shots_h2="Dentro de la app",
    shots_alt=["Pantalla de inicio de Headshot Maker con los estilos de fondo White, Black y Neutral",
               "Pantalla de resultado: tu nueva foto profesional con fondo neutro, Save to Photos y Share",
               "Headshot History con resultados Office, Black, White y Neutral"],
    faq_h2="Preguntas frecuentes",
    faq=[("¿Cómo funciona Headshot Maker?", "Añades un selfie, eliges un estilo de fondo como White, Black, Neutral u Office y tocas Create Headshot. La IA genera una foto profesional con aspecto de estudio que puedes guardar o compartir."),
         ("¿Qué tipo de foto debo subir?", "Funciona mejor una foto clara, de frente, con luz uniforme y sin nada que tape la cara. No hace falta que sea formal: el ejemplo de esta página salió de una foto casual hecha en casa."),
         ("¿Puedo usar la foto en LinkedIn y en mi CV?", "Sí, para eso está pensada. Usa el recortador gratuito de esta web para conseguir el tamaño cuadrado o vertical adecuado."),
         ("¿Necesito crear una cuenta?", "No. Puedes empezar sin registrarte."),
         ("¿Headshot Maker es gratis?", "La app se descarga gratis y ofrece compras dentro de la app. Consulta la página del App Store para ver las opciones actuales."),
         ("¿Está en español?", "La interfaz de la app está en inglés, pero es muy sencilla: subir un selfie, elegir fondo y tocar Create Headshot. Las guías y herramientas de esta web están en español."),
         ("¿Está disponible para Android?", "Todavía no. Headshot Maker está en el App Store para iPhone y iPad. El recortador, el test y las guías de esta web funcionan en cualquier dispositivo.")],
    cta_h2="Mejora tu foto de perfil hoy",
    cta_p="Un selfie. Una foto profesional en segundos.",
    footer_app="App", footer_use="Fotos para", footer_more="Guías", footer_legal="Legal",
    privacy="Política de privacidad", terms="Términos de uso", copyright="Headshot Maker: AI Photo",
    sticky="Crear mi foto profesional",
    home="Inicio", related="Más guías", updated="Actualizado",
    inline_cta="¿Quieres este resultado sin sesión de fotos? Sube un selfie y obtén una foto profesional en segundos.",
    back="Volver al inicio",
    example="Ejemplo real hecho con Headshot Maker",
    hub=dict(
        use=("Fotos profesionales para LinkedIn, CV, empresa y más", "Guías de fotos profesionales por uso: LinkedIn, CV y currículum, web de empresa, inmobiliarias, sanidad, apps de citas, videollamadas y más.",
             "Fotos profesionales para cada uso", "Lo que funciona en LinkedIn no siempre sirve para un CV o para la web del equipo. Elige tu uso."),
        bg=("Fondo para foto profesional: ¿blanco, negro, gris u oficina?", "¿Qué fondo elegir para tu foto profesional? Comparamos fondo blanco, negro, gris neutro y oficina con ejemplos reales de la app.",
            "Fondos para fotos profesionales", "Ejemplos reales de la app y cuándo usar cada uno."),
        tip=("Consejos de foto profesional: ropa, luz, poses y foto en el CV", "Guías prácticas: qué ponerse, cómo hacer el selfie ideal para una foto con IA, iluminación, expresiones y la foto en el CV según el país.",
             "Guías para tu foto profesional", "Todo lo que necesitas para una foto de trabajo mejor."),
    ),
    crop=dict(
        title="Recortar foto gratis: tamaño LinkedIn, CV y formato carné",
        desc="Recorta tu foto al tamaño correcto para LinkedIn, un CV, formato carné 35×45 o redes sociales. Gratis, en tu navegador y sin subir nada a ningún servidor.",
        h1="Recortador de fotos gratuito",
        intro="Elige una foto, selecciona un formato, arrastra y haz zoom para encuadrar tu cara y descárgala. Todo ocurre en tu dispositivo.",
        pick="Elegir una foto", formats="Formato", zoom="Zoom", download="Descargar", guide="Coloca los ojos cerca de la línea superior y la barbilla por encima de la línea inferior.",
        empty="Elige una foto para empezar", note="Tu foto nunca sale de tu dispositivo: el recorte se hace en el navegador.",
        presets=[("square", "Cuadrado 1:1 (LinkedIn, la mayoría de perfiles)", 1, 1, 800, 800),
                 ("cv", "Foto para CV 3:4", 3, 4, 900, 1200),
                 ("passport", "Formato carné 35×45 mm", 35, 45, 827, 1063),
                 ("portrait", "Vertical 4:5 (Instagram)", 4, 5, 1080, 1350),
                 ("wide", "Banner 4:1 (portada de LinkedIn)", 4, 1, 1584, 396)],
        body="""<h2>Cómo recortar una foto profesional</h2>
<ul>
<li><b>Cabeza y hombros:</b> la cara debería ocupar aproximadamente entre la mitad y dos tercios de la altura, con un poco de aire sobre la cabeza.</li>
<li><b>Ojos a un tercio del borde superior:</b> la línea guía superior marca ese punto. Resulta natural y dirige la mirada hacia tus ojos.</li>
<li><b>Centrada para perfiles:</b> las fotos de perfil circulares recortan las esquinas, así que mantén la cara centrada en los recortes cuadrados.</li>
<li><b>No recortes de más:</b> cortar la parte superior de la cabeza o la barbilla parece un descuido en casi todas las plataformas.</li>
</ul>
<h2>Sobre los formatos</h2>
<p>El cuadrado sirve para LinkedIn y para la mayoría de fotos de perfil, que suelen mostrarse en círculo. El vertical 3:4 es una proporción habitual para la foto del CV. El formato carné de 35×45 mm coincide con la forma que se usa en muchos países, pero las fotos oficiales para DNI, pasaporte o visado tienen normas estrictas (fondo liso, expresión neutra, sin retoques), así que consulta siempre los requisitos del organismo correspondiente: una imagen generada con IA no es válida para documentos oficiales.</p>""",
        faq=[("¿Se sube mi foto a algún sitio?", "No. El recortador usa el canvas de tu navegador; la foto se queda en tu dispositivo y no se envía a ningún servidor."),
             ("¿Qué tamaño tiene la foto de perfil de LinkedIn?", "LinkedIn usa una imagen cuadrada que se muestra en círculo. Un recorte cuadrado de al menos 400×400 píxeles funciona bien; esta herramienta exporta 800×800."),
             ("¿Puedo usar una foto con IA para el DNI o el pasaporte?", "No. Las fotos del DNI y del pasaporte deben ser recientes, sin editar y cumplir las normas oficiales. Usa las fotos con IA para perfiles, CV y webs.")],
    ),
    check=dict(
        title="Test de foto profesional: ¿tu foto de perfil da buena imagen?",
        desc="Responde 8 preguntas rápidas sobre la luz, el encuadre, el fondo, la expresión y la ropa de tu foto. Obtén una puntuación y consejos concretos para mejorarla.",
        h1="¿Tu foto profesional está lista? Test de 8 puntos",
        intro="Mira tu foto de perfil actual y responde con sinceridad. Obtendrás una puntuación y los cambios que más se notan.",
        btn="Ver mi puntuación", result="Puntuación de tu foto", yes="Sí", no="No",
        levels=[(8, "Lista para usar", "Tu foto cumple todos los puntos. Mantenla al día: actualízala cuando cambie tu aspecto."),
                (6, "Casi lista", "Un par de ajustes la harán parecer mucho más profesional."),
                (0, "Toca una foto nueva", "Faltan varios aspectos básicos. Una foto nueva causará una primera impresión mucho mejor.")],
        qs=[("light", "¿Tu cara está iluminada de forma uniforme, sin sombras duras ni un lado oscuro?", "Colócate frente a una ventana o una luz suave; evita las luces del techo y el sol directo."),
            ("sharp", "¿La foto es nítida y está enfocada en tus ojos?", "Limpia la lente, toca la pantalla para enfocar los ojos y sujeta el móvil con firmeza."),
            ("frame", "¿Es un plano de cabeza y hombros en el que tu cara ocupa buena parte del encuadre?", "Recórtala a cabeza y hombros con el recortador gratuito."),
            ("eyes", "¿Miras a la cámara?", "Mira al objetivo, no a la pantalla."),
            ("smile", "¿Pareces cercano y relajado?", "Una sonrisa ligera y natural funciona en casi todos los sectores. Relaja los hombros y suelta el aire antes de la foto."),
            ("bg", "¿El fondo es liso o está suavemente desenfocado, sin objetos que distraigan?", "Usa una pared lisa o deja que la IA cambie el fondo por blanco, gris, negro u oficina."),
            ("outfit", "¿Vas vestido como irías a una reunión importante de tu sector?", "Colores lisos, sin estampados llamativos ni logotipos."),
            ("recent", "¿La foto es de los últimos dos años y se parece a ti hoy?", "La gente debería reconocerte cuando te conozca en persona.")],
        body="""<h2>¿Por qué estos ocho puntos?</h2>
<p>Seleccionadores, clientes y compañeros se forman una opinión rápido. Una foto nítida y bien iluminada, en la que miras a la cámara con expresión relajada, transmite seguridad y confianza. El desorden, las sombras y las fotos antiguas desvían la atención de ti.</p>
<h2>Los arreglos más rápidos</h2>
<ol class="checks">
<li><b>Luz:</b> ponte de frente a una ventana durante el día.</li>
<li><b>Encuadre:</b> cámara a la altura de los ojos, cabeza y hombros dentro del plano.</li>
<li><b>Fondo:</b> una pared lisa, o sustitúyelo por un fondo de estudio limpio.</li>
<li><b>Expresión:</b> haz una ráfaga de fotos y quédate con aquella en la que también sonríen tus ojos.</li>
</ol>""",
        faq=[("¿Qué hace que una foto parezca profesional?", "Luz uniforme, ojos bien enfocados, encuadre de cabeza y hombros, fondo limpio, mirada a cámara y ropa adecuada."),
             ("¿Cada cuánto debo actualizar mi foto profesional?", "Cuando tu aspecto cambie de forma notable o, más o menos, cada dos o tres años."),
             ("¿Se guardan mis respuestas?", "No. El test funciona en tu navegador y no se almacena ni se envía nada.")],
    ),
    disclaimer="Los consejos son orientativos. Los requisitos de las fotos oficiales (DNI, pasaporte, visados) los fijan las autoridades; las imágenes generadas con IA no son válidas para ellos.",
    not_found=("Página no encontrada", "Esta página no existe. Prueba con las guías o con el recortador gratuito."),
)
