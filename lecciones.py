import base64
from datetime import date
import hashlib
import io
import json
from fpdf import FPDF
from PIL import Image, ImageDraw, ImageFont
import qrcode
import streamlit as st

st.set_page_config(
    page_title="Salud en la Biblia — Prof. Jacob Zumaya Prianti",
    page_icon="favicon.png",
    layout="centered",
)


st.markdown(
    """
    <style>
    header[data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    [data-testid="stStatusWidget"],
    [data-testid="manage-app-button"],
    #MainMenu,
    footer,
    iframe[height="1"],
    div[class*="viewerBadge"],
    div[class*="profileContainer"],
    div[class*="profilePreview"],
    div[class*="_container_gzau3"],
    div[class*="_terminalButton_"],
    a[href*="streamlit.io/cloud"],
    a[href*="share.streamlit.io"],
    a[href*="github.com"] {
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
        pointer-events: none !important;
    }
    .block-container {
        padding-top: 0.8rem !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.iframe(
    """
    <script>
    (function ocultarBadgesCEI() {
        const selectors = [
            '[data-testid="manage-app-button"]',
            '[data-testid="stStatusWidget"]',
            'div[class*="viewerBadge"]',
            'div[class*="profileContainer"]',
            'div[class*="profilePreview"]',
            'div[class*="_container_gzau3"]',
            'div[class*="_terminalButton_"]',
            'a[href*="streamlit.io/cloud"]',
            'a[href*="share.streamlit.io"]',
            'a[href*="github.com"]'
        ];
        function limpiar(doc) {
            if (!doc) return;
            selectors.forEach(sel => {
                doc.querySelectorAll(sel).forEach(el => {
                    el.style.setProperty('display', 'none', 'important');
                    el.style.setProperty('visibility', 'hidden', 'important');
                    el.style.setProperty('opacity', '0', 'important');
                    el.style.setProperty('pointer-events', 'none', 'important');
                });
            });
        }
        const run = () => {
            limpiar(document);
            try { limpiar(window.parent.document); } catch (e) {}
            try { limpiar(window.top.document); } catch (e) {}
        };
        run();
        setInterval(run, 800);
    })();
    </script>
    """,
    height=1,
)



def obtener_link(clave: str) -> str:
    try:
        return st.secrets["links"][clave]
    except Exception:
        return ""

APP_URL = obtener_link("app_url")
STREAMLIT_URL = obtener_link("streamlit_url")
APK_URL = obtener_link("apk_url")
AUTOR = "Prof. Jacob Zumaya Prianti"

LECCIONES = {
    "1. Salud Física": {
        "subtitulo": "El cuerpo como templo y el contacto equilibrado con el entorno",
        "base_biblica": "Génesis 1:26–29; Salmo 19:1; 1 Corintios 6:19–20; 1 Corintios 10:31 (RV1960)",
        "panorama": {
            "explicacion": "La salud física comprende el cuidado integral del organismo mediante el descanso reparador, la alimentación sencilla, la hidratación adecuada, el movimiento diario y el contacto armonioso con la naturaleza, los animales, el prójimo y la tecnología.",
            "historia": "Su estudio evolucionó desde los tratados hipocráticos sobre dieta y ambiente en la antigüedad, pasando por los movimientos de reforma pro salud e hidroterapia del siglo XIX, hasta la medicina contemporánea del estilo de vida.",
            "personajes": "Hipócrates (medicina preventiva y dieta), John Harvey Kellogg (hidroterapia y nutrición), Kenneth H. Cooper (ejercicio aeróbico) y Matthew Walker (neurociencia del sueño).",
            "hallazgos": "La ciencia actual confirma que la sincronización con los ritmos circadianos naturales, la dieta rica en vegetales integrales y la pausa frecuente ante pantallas previenen enfermedades metabólicas y favorecen la neuroplasticidad. Globalmente crece la medicina del estilo de vida y la higiene digital.",
        },
        "preguntas": [
            (
                "¿Qué hábito físico actual deteriora mi energía y cómo corregirlo desde hoy? [Correctivo]",
                "«¿O ignoráis que vuestro cuerpo es templo del Espíritu Santo, el cual está en vosotros, el cual tenéis de Dios, y que no sois vuestros?» (1 Corintios 6:19, RV1960).",
                "Fija una hora regular para dormir y apaga pantallas 30 minutos antes. Positivo: despertar con energía estable. Negativo: fatiga crónica e irritabilidad.",
            ),
            (
                "¿Cómo proteger mi salud al relacionarme con la naturaleza y los animales? [Preventivo]",
                "«El justo cuida de la vida de su bestia; mas el corazón de los impíos es cruel» (Proverbios 12:10, RV1960).",
                "Busca contacto semanal con luz solar, aire puro y trato compasivo a los animales. Positivo: reduce el estrés. Negativo: endurece el carácter.",
            ),
            (
                "¿Qué límites físicos estableceré frente a las pantallas y la tecnología? [Preventivo]",
                "«Todas las cosas me son lícitas, mas no todas convienen; todas las cosas me son lícitas, mas yo no me dejaré dominar de ninguna» (1 Corintios 6:12, RV1960).",
                "Haz pausas visuales y posturales de 5 minutos cada hora. Positivo: previene fatiga visual y cervical. Negativo: contracturas e insomnio.",
            ),
            (
                "¿Qué efecto tendrá en diez años cuidar hoy mi alimentación e hidratación? [Predictivo]",
                "«Si, pues, coméis o bebéis, o hacéis otra cosa, hacedlo todo para la gloria de Dios» (1 Corintios 10:31, RV1960).",
                "Prioriza agua natural, frutas, verduras, cereales integrales y legumbres. Positivo: fuerza y longevidad funcional. Negativo: inflamación crónica.",
            ),
            (
                "¿Cómo unir el cuidado corporal con el servicio práctico al prójimo? [Correctivo y predictivo]",
                "«Así que, según tengamos oportunidad, hagamos bien a todos, y mayormente a los de la familia de la fe» (Gálatas 6:10, RV1960).",
                "Usa tu vigor físico para apoyar a familiares, enfermos o adultos mayores. Positivo: multiplica tu vitalidad. Negativo: egoísmo y aislamiento.",
            ),
        ],
        "likert": [
            "Duermo entre 7 y 8 horas con un horario regular entre semana y fin de semana.",
            "Realizo al menos 30 minutos de movimiento físico moderado casi todos los días.",
            "Tomo suficiente agua natural durante toda la jornada.",
            "Incluyo frutas, verduras, legumbres y cereales integrales en mis comidas diarias.",
            "Dedico tiempo cada semana a estar en contacto con la naturaleza y la luz solar.",
            "Trato con respeto, cuidado y compasión a los animales de mi entorno.",
            "Hago pausas posturales y visuales cada hora cuando uso dispositivos digitales.",
            "Apago las pantallas luminosas al menos 30 minutos antes de acostarme.",
            "Evito sustancias estimulantes o nocivas que dañan mi sistema nervioso.",
            "Pongo mi energía física al servicio concreto de mi familia y de mi prójimo.",
        ],
        "compromiso_base": "Hoy me comprometo conmigo y con Dios a honrar mi cuerpo como templo del Espíritu Santo mediante",
        "glosario": [
            "Templo (1 Corintios 6:19): Morada sagrada consagrada a la presencia de Dios; el cuerpo pertenece al Creador (CBA).",
            "Dominio propio (1 Corintios 9:25): Capacidad dada por el Espíritu Santo para gobernar apetitos y hábitos (CBA).",
        ],
        "bibliografia": [
            "Asociación General de los Adventistas del Séptimo Día. (2015). Creencias de los Adventistas del Séptimo Día. ACES.",
            "Cooper, K. H. (1968). Aerobics. M. Evans and Company.",
            "Hipócrates. (1983). Tratados hipocráticos (Vol. 1). Gredos.",
            "Kellogg, J. H. (1903). Rational hydrotherapy. F. A. Davis Company.",
            "Pollan, M. (2008). In defense of food: An eater's manifesto. Penguin Press.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "Walker, M. (2017). Why we sleep: Unlocking the power of sleep and dreams. Scribner.",
            "White, E. G. (1905). El ministerio de curación. ACES.",
        ],
    },
    "2. Salud Mental": {
        "subtitulo": "Disciplina de lo que aprendemos y sabiduría al responder",
        "base_biblica": "Filipenses 4:8; Romanos 12:2; Proverbios 4:23; Santiago 1:19 (RV1960)",
        "panorama": {
            "explicacion": "La salud mental abarca la selección rigurosa de lo que leemos, vemos y oímos, la claridad de pensamiento, el aprendizaje continuo y la forma sabia en que respondemos a los estímulos diarios.",
            "historia": "Desde la psicología experimental de finales del siglo XIX hasta la ciencia cognitiva y la neurociencia actual, se ha comprobado que los hábitos de atención moldean las redes cerebrales y el juicio moral.",
            "personajes": "William James (atención voluntaria), Daniel Kahneman (sesgos y pensamiento deliberado), Carol S. Dweck (mentalidad de crecimiento) y Cal Newport (trabajo profundo).",
            "hallazgos": "La investigación reciente demuestra que la multitarea digital fragmenta la memoria de trabajo y eleva la fatiga cognitiva, mientras que la lectura profunda y la pausa sin pantallas fortalecen la reserva mental. Globalmente crece la higiene de la atención.",
        },
        "preguntas": [
            (
                "¿Qué contenidos digitales o audiovisuales debo filtrar hoy para proteger mi mente? [Correctivo]",
                "«Sobre toda cosa guardada, guarda tu corazón; porque de él mana la vida» (Proverbios 4:23, RV1960).",
                "Elimina contenidos violentos, morbosos o alarmistas. Positivo: claridad de juicio. Negativo: ansiedad y dispersión.",
            ),
            (
                "¿Cómo desarrollar el hábito de pensar antes de reaccionar ante una provocación? [Preventivo]",
                "«Por esto, mis amados hermanos, todo hombre sea pronto para oír, tardo para hablar, tardo para airarse» (Santiago 1:19, RV1960).",
                "Introduce una pausa consciente antes de responder. Positivo: desactiva conflictos. Negativo: palabras hirientes.",
            ),
            (
                "¿Qué disciplina de estudio fortalecerá mi discernimiento espiritual y profesional? [Preventivo]",
                "«Procura con diligencia presentarte a Dios aprobado, como obrero que no tiene de qué avergonzarse, que usa bien la palabra de verdad» (2 Timoteo 2:15, RV1960).",
                "Dedica 30 minutos diarios sin teléfono al estudio profundo. Positivo: comprensión sólida. Negativo: superficialidad.",
            ),
            (
                "¿Qué consecuencias traerá renovar mi mente mediante la verdad bíblica? [Predictivo]",
                "«No os conforméis a este siglo, sino transformaos por medio de la renovación de vuestro entendimiento...» (Romanos 12:2, RV1960).",
                "Contrasta tus hábitos con las Escrituras. Positivo: decisiones sabias en crisis. Negativo: confusión moral.",
            ),
            (
                "¿Cómo usar mis capacidades mentales para edificar a quienes me rodean? [Correctivo y predictivo]",
                "«...todo lo que es verdadero, todo lo honesto, todo lo justo, todo lo puro, todo lo amable... en esto pensad» (Filipenses 4:8, RV1960).",
                "Orienta tus palabras hacia soluciones constructivas. Positivo: inspira confianza. Negativo: contamina el hogar.",
            ),
        ],
        "likert": [
            "Selecciono con criterio lo que leo, veo y escucho cada día.",
            "Logro concentrarme en una sola tarea importante sin revisar el celular por impulso.",
            "Separo los hechos comprobados de las suposiciones antes de emitir un juicio.",
            "Dedico tiempo semanal a aprender una habilidad o tema útil.",
            "Analizo las situaciones difíciles buscando soluciones en lugar de quejarme.",
            "Alterno el esfuerzo intelectual con pausas reales de descanso sin pantallas.",
            "Escucho con apertura opiniones fundamentadas distintas a la mía.",
            "Evito conversaciones centradas en rumores, críticas o negatividad.",
            "Contrasto mis decisiones importantes con principios bíblicos claros.",
            "Mantengo mi mente enfocada en pensamientos verdaderos, nobles y constructivos.",
        ],
        "compromiso_base": "Hoy me comprometo conmigo y con Dios a guardar mi mente y renovar mi entendimiento mediante",
        "glosario": [
            "Entendimiento (Romanos 12:2): Facultad racional y moral iluminada por el Espíritu Santo para discernir la voluntad divina (CBA).",
            "Sabiduría (Proverbios 4:7): Aplicación práctica del conocimiento de Dios a las decisiones diarias (CBA).",
        ],
        "bibliografia": [
            "Dweck, C. S. (2006). Mindset: The new psychology of success. Random House.",
            "James, W. (1890). The principles of psychology (Vol. 1). Henry Holt.",
            "Kahneman, D. (2011). Thinking, fast and slow. Farrar, Straus and Giroux.",
            "Newport, C. (2016). Deep work: Rules for focused success in a distracted world. Grand Central Publishing.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "White, E. G. (1903). La educación. ACES.",
        ],
    },
    "3. Salud Espiritual": {
        "subtitulo": "Jesús como Salvador, estudio bíblico, templo y segunda venida",
        "base_biblica": "Juan 1:12; Salmo 119:105; Hebreos 10:25; Juan 14:3 (RV1960)",
        "panorama": {
            "explicacion": "La salud espiritual constituye el eje que da sentido a todas las mejoras en las demás dimensiones del ser, fundamentada en aceptar a Jesús como Salvador personal, estudiar diariamente la Biblia, congregarse en el templo y vivir con la esperanza de su segunda venida.",
            "historia": "A lo largo de la revelación bíblica y de la psicología del sentido en el siglo XX, se ha observado que una fe viva y valores trascendentes sostienen la integridad humana aun en pruebas extremas.",
            "personajes": "Viktor E. Frankl (logoterapia y sentido de vida), Robert A. Emmons (ciencia de la gratitud), Harold G. Koenig (religiosidad y salud) y Kenneth I. Pargament (afrontamiento espiritual).",
            "hallazgos": "Estudios longitudinales actuales confirman que la práctica devocional diaria, el estudio bíblico y la participación comunitaria en el templo reducen la desesperanza y fortalecen la coherencia moral. Globalmente crece el interés por el bienestar espiritual integrado.",
        },
        "preguntas": [
            (
                "¿Cómo renovar hoy mi aceptación personal de Jesús como mi Salvador y Señor? [Correctivo]",
                "«Mas a todos los que le recibieron, a los que creen en su nombre, les dio potestad de ser hechos hijos de Dios» (Juan 1:12, RV1960).",
                "Entrega cada mañana tu voluntad a Cristo en oración. Positivo: paz y motivación genuina. Negativo: agotamiento espiritual.",
            ),
            (
                "¿Qué lugar ocupa el estudio diario de la Biblia en mis decisiones cotidianas? [Preventivo]",
                "«Lámpara es a mis pies tu palabra, y lumbrera a mi camino» (Salmo 119:105, RV1960).",
                "Estudia un pasaje bíblico cada mañana antes de iniciar tus deberes. Positivo: dirección clara. Negativo: vulnerabilidad al error.",
            ),
            (
                "¿Por qué es vital mantener constante mi asistencia y participación en el templo? [Preventivo]",
                "«No dejando de congregarnos, como algunos tienen por costumbre, sino exhortándonos; y tanto más, cuanto veis que aquel día se acerca» (Hebreos 10:25, RV1960).",
                "Participa con regularidad en la adoración, el estudio grupal y la misión. Positivo: apoyo fraterno. Negativo: enfriamiento espiritual.",
            ),
            (
                "¿Cómo transforma mi estilo de vida actual la esperanza en la segunda venida de Cristo? [Predictivo]",
                "«Y si me fuere y os preparare lugar, vendré otra vez, y os tomaré a mí mismo, para que donde yo estoy, vosotros también estéis» (Juan 14:3, RV1960).",
                "Vive con vigilancia, integridad y servicio misionero. Positivo: propósito eterno en todo. Negativo: apego a lo pasajero.",
            ),
            (
                "¿Qué incoherencia entre mis valores espirituales y mis actos debo corregir esta semana? [Correctivo y predictivo]",
                "«Oh hombre, él te ha declarado lo que es bueno, y qué pide Jehová de ti: solamente hacer justicia, y amar misericordia, y humillarte ante tu Dios» (Miqueas 6:8, RV1960).",
                "Alinea tu trato familiar y laboral con la justicia y la misericordia. Positivo: testimonio vivo. Negativo: conflicto interior.",
            ),
        ],
        "likert": [
            "Acepto y reafirmo cada día a Jesús como mi Salvador personal y Señor.",
            "Dedico tiempo diario a estudiar y meditar en la Biblia con oración.",
            "Asisto con fidelidad y gozo al templo para adorar y estudiar en comunidad.",
            "Vivo cada día con la esperanza activa en la segunda venida de Cristo.",
            "Permito que mi fe en Jesús dé sentido a mis mejoras físicas, mentales y financieras.",
            "Practico la gratitud diaria reconociendo la bondad de Dios en mi vida.",
            "Mantengo coherencia entre los valores bíblicos que profeso y mi conducta diaria.",
            "Busco la dirección del Espíritu Santo antes de tomar decisiones importantes.",
            "Comparto mi fe y esperanza con otras personas mediante palabras y servicio.",
            "Encuentro paz y propósito en Dios aun en medio de pruebas difíciles.",
        ],
        "compromiso_base": "Hoy me comprometo conmigo y con Dios a aceptar a Jesús como mi Salvador, estudiar la Biblia, congregarme y esperar su venida mediante",
        "glosario": [
            "Salvación (Juan 1:12): Restauración a la comunión con Dios por la gracia mediante la fe en Cristo (CBA).",
            "Segunda venida (Juan 14:3): Regreso literal, visible y glorioso de Jesús para redimir a su pueblo (CBA).",
        ],
        "bibliografia": [
            "Asociación General de los Adventistas del Séptimo Día. (2015). Creencias de los Adventistas del Séptimo Día. ACES.",
            "Emmons, R. A. (2007). Thanks! How the new science of gratitude can make you happier. Houghton Mifflin.",
            "Frankl, V. E. (1946). El hombre en busca de sentido. Herder.",
            "Koenig, H. G. (2012). Religion, spirituality, and health: The research and clinical implications. ISRN Psychiatry, 2012, 278730.",
            "Pargament, K. I. (1997). The psychology of religion and coping. Guilford Press.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "White, E. G. (1892). El camino a Cristo. ACES.",
        ],
    },
    "4. Salud Temporal": {
        "subtitulo": "Modelos temporales Cronos y Kairós y complementariedad C&K",
        "base_biblica": "Éxodo 20:8–11; Eclesiastés 3:1; Salmo 90:12; Efesios 5:16 (RV1960)",
        "panorama": {
            "explicacion": "La salud temporal armoniza la administración ordenada del tiempo medible del reloj (Cronos) con la vivencia profunda del tiempo oportuno y sagrado (Kairós), teniendo en el sábado semanal la plenitud de la complementariedad C&K.",
            "historia": "Desde la institución del sábado en la Creación y la distinción filosófica griega entre cronos y kairós hasta la cronobiología y la gestión contemporánea del tiempo, se ha estudiado la necesidad humana de alternar estructura y reposo.",
            "personajes": "Abraham Joshua Heschel (teología del sábado como arquitectura en el tiempo), Paul Tillich (análisis de cronos y kairós), Peter F. Drucker (eficacia ejecutiva) y Oliver Burkeman (finitud y atención plena).",
            "hallazgos": "La investigación sobre el agotamiento laboral demuestra que las pausas semanales completas de desconexión digital y laboral restauran la creatividad y protegen el corazón. Globalmente crece el movimiento del descanso sabático semanal.",
        },
        "preguntas": [
            (
                "¿Qué modelo temporal (Cronos o Kairós) predomina hoy en mi vida y qué desequilibrio me genera? [Correctivo]",
                "«Enséñanos de tal modo a contar nuestros días, que traigamos al corazón sabiduría» (Salmo 90:12, RV1960).",
                "Equilibra agenda ordenada con presencia plena sin mirar el reloj. Positivo: eficacia y paz. Negativo: ansiedad o desorden.",
            ),
            (
                "¿Cómo preparar mi semana para santificar el sábado como encuentro sagrado con Dios y la familia? [Preventivo]",
                "«Acuérdate del día de reposo para santificarlo. Seis días trabajarás, y harás toda tu obra; mas el séptimo día es reposo para Jehová tu Dios» (Éxodo 20:8–10, RV1960).",
                "Concluye tus preparativos antes de la puesta de sol del viernes. Positivo: reposo gozoso. Negativo: prisa en día santo.",
            ),
            (
                "¿Qué compromisos recurrentes debo eliminar de mi agenda por no aportar valor real? [Preventivo]",
                "«Todo tiene su tiempo, y todo lo que se quiere debajo del cielo tiene su hora» (Eclesiastés 3:1, RV1960).",
                "Suelta actividades triviales que roban tiempo a Dios y a tu hogar. Positivo: margen libre. Negativo: agotamiento.",
            ),
            (
                "¿Qué fruto producirá en mi hogar y ministerio aplicar la complementariedad C&K? [Predictivo]",
                "«Aprovechando bien el tiempo, porque los días son malos» (Efesios 5:16, RV1960).",
                "Usa Cronos para proteger citas fijas de Kairós con Dios y tu familia. Positivo: vínculos profundos. Negativo: distanciamiento.",
            ),
            (
                "¿Cómo discernir el momento oportuno (Kairós) para hablar, actuar o esperar con sabiduría? [Correctivo y predictivo]",
                "«El corazón del sabio discierne el tiempo y el juicio» (Eclesiastés 8:5, RV1960).",
                "Ora antes de conversaciones delicadas para elegir el momento propicio. Positivo: acuerdos sinceros. Negativo: choques innecesarios.",
            ),
        ],
        "likert": [
            "Planifico mi semana con horarios realistas para el trabajo, el descanso y la familia.",
            "Reconozco qué modelo temporal (Cronos o Kairós) predomina en mí y busco equilibrarlos.",
            "Preparo mis deberes antes de la puesta de sol del viernes para recibir el sábado en paz.",
            "Guardo el sábado como un día especial de adoración, descanso y servicio cristiano.",
            "Evito mirar el reloj o el teléfono cuando comparto un momento importante con alguien.",
            "Dejo margen libre en mi agenda para atender imprevistos sin perder la calma.",
            "Respeto los tiempos de maduración de los procesos personales y familiares.",
            "Cumplo con puntualidad los compromisos que asumo con otras personas.",
            "Sé decir «no» a actividades urgentes pero triviales que desplazan lo importante.",
            "Evalúo cada día tanto lo que logré hacer como lo que viví con sentido eterno.",
        ],
        "compromiso_base": "Hoy me comprometo conmigo y con Dios a administrar mi tiempo en armonía C&K y a santificar el sábado mediante",
        "glosario": [
            "Sábado (Éxodo 20:8–11): Séptimo día instituido por Dios como memorial de la Creación y redención (CBA).",
            "Tiempo oportuno (Efesios 5:16): Ocasión provista por Dios para hacer el bien con sabiduría (CBA).",
        ],
        "bibliografia": [
            "Burkeman, O. (2021). Four thousand weeks: Time management for mortals. Farrar, Straus and Giroux.",
            "Drucker, P. F. (1967). The effective executive. Harper & Row.",
            "Heschel, A. J. (1951). The Sabbath: Its meaning for modern man. Farrar, Straus and Young.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "Tillich, P. (1963). Systematic theology (Vol. 3). University of Chicago Press.",
            "White, E. G. (1900). Palabras de vida del gran Maestro. ACES.",
        ],
    },
    "5. Salud Social": {
        "subtitulo": "Madurez personal e interés genuino por la felicidad de los demás",
        "base_biblica": "Proverbios 17:17; Eclesiastés 4:9–10; Gálatas 6:2; Mateo 5:37 (RV1960)",
        "panorama": {
            "explicacion": "La salud social consiste en alcanzar la madurez para atender nuestras necesidades integrales y cultivar un interés sincero por el bienestar, la dignidad y la felicidad de los demás.",
            "historia": "Desde la ética relacional clásica y la sociología comunitaria del siglo XX hasta los estudios longitudinales del desarrollo adulto, la ciencia ha comprobado que la calidad de los vínculos humanos sostiene la salud y la longevidad.",
            "personajes": "John Bowlby (teoría del apego), Robert D. Putnam (capital social), Marshall B. Rosenberg (comunicación no violenta) y Robert Waldinger (Estudio de Harvard sobre el Desarrollo Adulto).",
            "hallazgos": "La investigación clínica reciente confirma que el aislamiento crónico eleva el riesgo cardiovascular, mientras que las comunidades de confianza y apoyo mutuo fortalecen la resiliencia mental y espiritual. Globalmente crece la búsqueda de vínculos presenciales auténticos.",
        },
        "preguntas": [
            (
                "¿Qué actitud egoísta o defensiva daña hoy mis relaciones cercanas y cómo corregirla? [Correctivo]",
                "«En todo tiempo ama el amigo, y es como un hermano en tiempo de angustia» (Proverbios 17:17, RV1960).",
                "Escucha con empatía antes de defenderte. Positivo: fortalece la confianza. Negativo: resentimiento silencioso.",
            ),
            (
                "¿Cómo establecer límites claros y respetuosos sin caer en agresividad ni sometimiento? [Preventivo]",
                "«Pero sea vuestro hablar: Sí, sí; no, no; porque lo que es más de esto, de mal procede» (Mateo 5:37, RV1960).",
                "Comunica tus compromisos con honestidad y serenidad. Positivo: relaciones transparentes. Negativo: incumplimiento y desgaste.",
            ),
            (
                "¿Qué hábitos de comunicación fortalecen la unidad en el hogar y la congregación? [Preventivo]",
                "«La blanda respuesta quita la ira; mas la palabra áspera hace subir el furor» (Proverbios 15:1, RV1960).",
                "Resuelve las diferencias cara a cara y sin rumores. Positivo: crecimiento mutuo. Negativo: división comunitaria.",
            ),
            (
                "¿Qué impacto tendrá en mi entorno cultivar un interés sincero por el bienestar del prójimo? [Predictivo]",
                "«Sobrellevad los unos las cargas de los otros, y cumplid así la ley de Cristo» (Gálatas 6:2, RV1960).",
                "Acompaña y apoya activamente a quien atraviesa necesidad. Positivo: red de apoyo sólida. Negativo: aislamiento.",
            ),
            (
                "¿Cómo equilibrar el cuidado de mis propias necesidades con el servicio a los demás? [Correctivo y predictivo]",
                "«Mejores son dos que uno; porque tienen mejor paga de su trabajo» (Eclesiastés 4:9–10, RV1960).",
                "Cuida tu comunión con Dios y tu descanso para servir desde la plenitud. Positivo: servicio alegre. Negativo: amargura.",
            ),
        ],
        "likert": [
            "Escucho con atención completa cuando alguien me habla, sin interrumpir ni mirar el teléfono.",
            "Expreso mis necesidades y límites con respeto, claridad y serenidad.",
            "Mantengo relaciones cercanas basadas en el respeto, la lealtad y el apoyo mutuo.",
            "Resuelvo los desacuerdos directamente con la persona involucrada y con espíritu humilde.",
            "Evito participar en chismes, críticas destructivas o conversaciones divisivas.",
            "Dedico tiempo presencial de calidad a mi familia y amistades cada semana.",
            "Me intereso sinceramente por el bienestar y la felicidad de quienes me rodean.",
            "Sé pedir ayuda cuando la necesito sin orgullo ni temor.",
            "Participo activamente en proyectos de servicio dentro de mi comunidad o iglesia.",
            "Trato con cortesía, justicia y dignidad a todas las personas sin distinción.",
        ],
        "compromiso_base": "Hoy me comprometo conmigo y con Dios a cultivar vínculos sanos, límites respetuosos y servicio genuino mediante",
        "glosario": [
            "Prójimo (Lucas 10:29–37): Todo ser humano que necesita compasión, ayuda y respeto (CBA).",
            "Comunión (1 Juan 1:7): Participación mutua en la fe, el amor y el servicio cristiano (CBA).",
        ],
        "bibliografia": [
            "Bowlby, J. (1988). A secure base: Parent-child attachment and healthy human development. Basic Books.",
            "Putnam, R. D. (2000). Bowling alone: The collapse and revival of American community. Simon & Schuster.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "Rosenberg, M. B. (2015). Nonviolent communication: A language of life (3.ª ed.). PuddleDancer Press.",
            "Waldinger, R., & Schulz, M. (2023). The good life: Lessons from the world's longest scientific study of happiness. Simon & Schuster.",
            "White, E. G. (1952). El hogar cristiano. ACES.",
        ],
    },
    "6. Salud Emocional": {
        "subtitulo": "Susceptibilidad a la ofensa, triple perdón y libertad interior",
        "base_biblica": "Colosenses 3:13; Efesios 4:31–32; Salmo 103:12; Filipenses 3:13–14 (RV1960)",
        "panorama": {
            "explicacion": "La salud emocional integra el gobierno de las emociones, la conciencia de nuestra susceptibilidad para sentirnos ofendidos, el poder del perdón divino, el propio y hacia otros, así como la libertad de aceptar un pasado perdonado, disfrutar el presente y forjar el futuro.",
            "historia": "Desde la reflexión clásica sobre las pasiones hasta la teoría de la inteligencia emocional, la regulación afectiva y la psicología del perdón, se ha demostrado que las emociones no gestionadas alteran los sistemas nervioso, endocrino e inmune.",
            "personajes": "Daniel Goleman (inteligencia emocional), Lisa Feldman Barrett (granularidad emocional), James J. Gross (regulación afectiva), Everett L. Worthington Jr. (ciencia del perdón) y Kristin Neff (autocompasión).",
            "hallazgos": "Estudios clínicos recientes confirman que practicar el perdón y reevaluar cognitivamente las ofensas reduce la presión arterial, disminuye la rumiación ansiosa y mejora el descanso. Globalmente crece la educación emocional preventiva.",
        },
        "preguntas": [
            (
                "¿Qué situaciones detonan mi susceptibilidad a sentirme ofendido y cómo responder con madurez? [Correctivo]",
                "«Mucha paz tienen los que aman tu ley, y no hay para ellos tropiezo» (Salmo 119:165, RV1960).",
                "Reconoce cuando el cansancio o el orgullo te hacen hipersensible. Positivo: paz interior. Negativo: pleitos constantes.",
            ),
            (
                "¿Cómo apropiarme hoy del perdón divino para vivir libre de la culpa del pasado? [Correctivo y preventivo]",
                "«Cuanto está lejos el oriente del occidente, hizo alejar de nosotros nuestras rebeliones» (Salmo 103:12, RV1960).",
                "Confiesa tus faltas a Dios y acepta por fe su perdón completo. Positivo: alegría renovada. Negativo: parálisis por culpa.",
            ),
            (
                "¿Por qué perdonar a quienes me han herido es indispensable para mi salud emocional y espiritual? [Preventivo]",
                "«Soportándoos unos a otros, y perdonándoos unos a otros si alguno tuviere queja contra otro. De la manera que Cristo os perdonó, así también hacedlo vosotros» (Colosenses 3:13, RV1960).",
                "Decide perdonar por gratitud a Cristo manteniendo límites sanos. Positivo: libera recuerdos tóxicos. Negativo: rencor crónico.",
            ),
            (
                "¿Qué frutos traerá vivir plenamente el presente y forjar con libertad mi futuro en Cristo? [Predictivo]",
                "«...olvidando ciertamente lo que queda atrás, y extendiéndome a lo que está delante, prosigo a la meta» (Filipenses 3:13–14, RV1960).",
                "Agradece el hoy y actúa con esperanza hacia el mañana. Positivo: creatividad y paz. Negativo: nostalgia o temor.",
            ),
            (
                "¿Qué hábito diario de regulación emocional practicaré cuando enfrente estrés o tristeza? [Preventivo]",
                "«Encomienda a Jehová tu camino, y confía en él; y él hará» (Salmo 37:5, RV1960).",
                "Nombra tu emoción, ora y haz una pausa de respiración lenta. Positivo: respuestas serenas. Negativo: estallidos de ira.",
            ),
        ],
        "likert": [
            "Identifico con claridad qué emoción estoy sintiendo antes de actuar.",
            "Reconozco mi susceptibilidad a ofenderme y elijo responder con calma y madurez.",
            "Acepto por fe el perdón de Dios sobre mi pasado sin vivir atormentado por culpas antiguas.",
            "Me perdono a mí mismo con humildad cuando cometo un error y aprendo de él.",
            "Perdono de corazón a quienes me ofenden, tal como Cristo me perdonó.",
            "Disfruto con gratitud las oportunidades y relaciones de mi presente.",
            "Actúo con esperanza y libertad para construir un futuro fiel a Dios.",
            "Aplico pausas de respiración y oración cuando experimento enojo o ansiedad.",
            "Expreso mis sentimientos difíciles de manera respetuosa y constructiva.",
            "Mantengo paz interior estable aun en circunstancias cambiantes o adversas.",
        ],
        "compromiso_base": "Hoy me comprometo conmigo y con Dios a recibir su perdón, perdonarme y perdonar a otros, disfrutando mi presente y forjando mi futuro mediante",
        "glosario": [
            "Perdón (Colosenses 3:13): Remisión gratuita de la culpa concedida por Dios en Cristo y extendida al prójimo (CBA).",
            "Paz de Dios (Filipenses 4:7): Serenidad profunda del corazón que guarda la mente en Cristo (CBA).",
        ],
        "bibliografia": [
            "Barrett, L. F. (2017). How emotions are made: The secret life of the brain. Houghton Mifflin Harcourt.",
            "Goleman, D. (1995). Emotional intelligence. Bantam Books.",
            "Gross, J. J. (2015). Emotion regulation: Current status and future prospects. Psychological Inquiry, 26(1), 1–26.",
            "Neff, K. (2011). Self-compassion: The proven power of being kind to yourself. William Morrow.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "White, E. G. (1896). El discurso maestro de Jesucristo. ACES.",
            "Worthington, E. L., Jr. (2006). Forgiveness and reconciliation: Theory and application. Routledge.",
        ],
    },
    "7. Salud Económica": {
        "subtitulo": "Generación sabia de riqueza, diezmo fiel y administración justa",
        "base_biblica": "Deuteronomio 8:18; Malaquías 3:10; 2 Corintios 9:7; Proverbios 27:23 (RV1960)",
        "panorama": {
            "explicacion": "La salud económica reconoce a Dios como fuente de sabiduría para generar ingresos honestos, establece el diezmo y las ofrendas como vínculo sagrado con el Creador, y promueve el presupuesto ordenado, el ahorro preventivo y la generosidad sabia.",
            "historia": "Desde los principios bíblicos de mayordomía, primicias y justicia económica hasta la economía del comportamiento y la educación financiera doméstica moderna, se ha comprobado que la disciplina y los valores éticos pesan más que el nivel de ingreso.",
            "personajes": "Amartya Sen (capacidades y desarrollo humano), Richard H. Thaler (economía del comportamiento), Morgan Housel (psicología del dinero) y Elizabeth Warren (presupuesto equilibrado).",
            "hallazgos": "Investigaciones recientes demuestran que automatizar el ahorro, registrar gastos y practicar la generosidad planificada reducen el estrés financiero y fortalecen la estabilidad del hogar. Globalmente crece la educación financiera personal y el consumo consciente.",
        },
        "preguntas": [
            (
                "¿Qué fuga de dinero o desorden presupuestal debo corregir este mes en mi economía? [Correctivo]",
                "«Sé diligente en conocer el estado de tus ovejas, y mira con cuidado por tus rebaños» (Proverbios 27:23, RV1960).",
                "Registra cada ingreso y gasto durante treinta días. Positivo: libera margen para ahorrar. Negativo: deudas recurrentes.",
            ),
            (
                "¿Cómo fortalecer mi vínculo con Dios mediante la fidelidad en el diezmo y las ofrendas? [Preventivo]",
                "«Traed todos los diezmos al alfolí y haya alimento en mi casa; y probadme ahora en esto, dice Jehová de los ejércitos...» (Malaquías 3:10, RV1960).",
                "Aparta primero el diezmo (10 %) y una ofrenda agradecida. Positivo: ordena prioridades. Negativo: temor y egoísmo.",
            ),
            (
                "¿Cómo cultivar las habilidades con las que Dios me permite generar recursos? [Preventivo]",
                "«Sino acuérdate de Jehová tu Dios, porque él te da el poder para hacer las riquezas...» (Deuteronomio 8:18, RV1960).",
                "Capacítate y trabaja con excelencia y honradez. Positivo: puertas laborales estables. Negativo: estancamiento.",
            ),
            (
                "¿Qué seguridad brindará a mi familia construir un fondo de emergencia y evitar deudas de consumo? [Predictivo]",
                "«El rico se enseñorea de los pobres, y el que toma prestado es siervo del que presta» (Proverbios 22:7, RV1960).",
                "Ahorra mensualmente hasta cubrir 3 a 6 meses de gastos básicos. Positivo: tranquilidad ante crisis. Negativo: esclavitud financiera.",
            ),
            (
                "¿Cómo practicar la generosidad sabia hacia los necesitados de mi entorno? [Correctivo y predictivo]",
                "«Cada uno dé como propuso en su corazón: no con tristeza, ni por necesidad, porque Dios ama al dador alegre» (2 Corintios 9:7, RV1960).",
                "Presupuesta un rubro fijo para ayudar con criterio. Positivo: multiplica gratitud. Negativo: dureza de corazón.",
            ),
        ],
        "likert": [
            "Reconozco a Dios como la fuente de la sabiduría y fuerza para generar mis ingresos.",
            "Aparto fielmente mi diezmo como acto de adoración y reconocimiento a Dios.",
            "Entrego ofrendas voluntarias, planificadas y alegres para apoyar la obra de Dios.",
            "Llevo un registro claro y actualizado de mis ingresos y gastos mensuales.",
            "Vivo dentro de mis posibilidades reales sin gastar más de lo que gano.",
            "Mantengo o construyo activamente un fondo de emergencia para imprevistos.",
            "Evito deudas innecesarias y pago puntualmente mis compromisos financieros.",
            "Invierto tiempo en mejorar mis habilidades para generar valor económico honesto.",
            "Evalúo mis compras con calma para evitar gastos impulsivos o por apariencia.",
            "Comparto con generosidad y sabiduría con personas en necesidad.",
        ],
        "compromiso_base": "Hoy me comprometo conmigo y con Dios a administrar con sabiduría los recursos y honrarlo con mis diezmos y ofrendas mediante",
        "glosario": [
            "Diezmo (Malaquías 3:10): Décima parte de todo ingreso que pertenece a Dios para el sostén del ministerio (CBA).",
            "Mayordomía (1 Corintios 4:2): Administración fiel y responsable de los bienes confiados por Dios (CBA).",
        ],
        "bibliografia": [
            "Housel, M. (2020). The psychology of money: Timeless lessons on wealth, greed, and happiness. Harriman House.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "Sen, A. (1999). Development as freedom. Alfred A. Knopf.",
            "Thaler, R. H. (2015). Misbehaving: The making of behavioral economics. W. W. Norton.",
            "Warren, E., & Tyagi, A. W. (2005). All your worth: The ultimate lifetime money plan. Free Press.",
            "White, E. G. (1940). Consejos sobre mayordomía cristiana. ACES.",
        ],
    },

    "8. Salud Financiera": {
        "subtitulo": "Desarrollo y expansión empresarial para glorificar a Dios y predicar",
        "base_biblica": "Mateo 25:14–21; Proverbios 22:29; Eclesiastés 11:1–2; Mateo 28:19–20 (RV1960)",
        "panorama": {
            "explicacion": "La salud financiera impulsa el desarrollo y expansión ética de empresas y proyectos para glorificar a Dios, crear empleo digno y sostener el avance del evangelio, aplicando diversificación prudente, transparencia y delegación.",
            "historia": "Desde la parábola bíblica de los talentos y el emprendimiento ético hasta la teoría moderna de la estrategia empresarial, la innovación con propósito y las finanzas sostenibles, se ha estudiado cómo las organizaciones prosperan cuando crean valor genuino y sirven a la sociedad.",
            "personajes": "Peter F. Drucker (innovación y gestión empresarial), Benjamin Graham (inversión prudente y margen de seguridad), Michael E. Porter (estrategia y creación de valor compartido) y Muhammad Yunus (emprendimiento social).",
            "hallazgos": "Las tendencias actuales muestran que las empresas con propósito ético claro, transparencia financiera y diversificación prudente logran mayor confianza de clientes y sostenibilidad a largo plazo.",
        },
        "preguntas": [
            (
                "¿Qué debilidad administrativa o falta de visión frena hoy el crecimiento sano de mis proyectos? [Correctivo]",
                "«¿Has visto hombre solícito en su trabajo? Delante de los reyes estará; no estará delante de los de baja condición» (Proverbios 22:29, RV1960).",
                "Separa la contabilidad personal de la empresarial y estandariza procesos. Positivo: crecimiento sólido. Negativo: desorden y cierre.",
            ),
            (
                "¿Cómo diversificar mis fuentes de ingreso y proteger mis inversiones con prudencia? [Preventivo]",
                "«Echa tu pan sobre las aguas; porque después de muchos días lo hallarás. Reparte a siete, y aun a ocho...» (Eclesiastés 11:1–2, RV1960).",
                "Diversifica en activos reales con margen de seguridad. Positivo: protege el patrimonio. Negativo: pérdidas especulativas.",
            ),
            (
                "¿Qué principios éticos deben regir cada contrato, precio y relación laboral en mi empresa? [Preventivo]",
                "«El peso falso es abominación a Jehová; mas la pesa cabal le agrada» (Proverbios 11:1, RV1960).",
                "Garantiza calidad honesta, sueldos justos y cumplimiento fiscal. Positivo: testimonio cristiano. Negativo: descrédito.",
            ),
            (
                "¿Qué alcance misionero tendrá expandir mi negocio con una meta explícita de servicio y evangelismo? [Predictivo]",
                "«Y su señor le dijo: Bien, buen siervo y fiel; sobre poco has sido fiel, sobre mucho te pondré...» (Mateo 25:21, RV1960).",
                "Asigna un porcentaje planificado de utilidades a proyectos misioneros. Positivo: propósito eterno. Negativo: vanidad empresarial.",
            ),
            (
                "¿Cómo formar a otros para delegar y multiplicar el impacto de mi proyecto sin descuidar a mi familia? [Correctivo y predictivo]",
                "«Lo que has oído de mí ante muchos testigos, esto encarga a hombres fieles que sean idóneos para enseñar también a otros» (2 Timoteo 2:2, RV1960).",
                "Capacita colaboradores y respeta el descanso sabático en tu empresa. Positivo: escala sostenible. Negativo: agotamiento del líder.",
            ),
        ],
        "likert": [
            "Tengo una visión clara de cómo mi trabajo o empresa glorifica a Dios y sirve al prójimo.",
            "Mantengo separadas y ordenadas mis finanzas personales de las de mis proyectos o negocios.",
            "Planifico metas financieras y empresariales concretas a 1, 3 y 5 años.",
            "Evalúo los riesgos y busco asesoría seria antes de realizar cualquier inversión.",
            "Practico la transparencia, la justicia y la excelencia en cada trato comercial.",
            "Diversifico mis capacidades e ingresos para no depender de una sola fuente frágil.",
            "Destino parte planificada de mis ganancias a apoyar la predicación del evangelio.",
            "Capacito a otras personas y delego responsabilidades para multiplicar resultados.",
            "Respeto el descanso sabático y los horarios familiares dentro de mi actividad empresarial.",
            "Veo mis talentos administrativos como una herramienta confiada por Dios para la misión.",
        ],
        "compromiso_base": "Hoy me comprometo conmigo y con Dios a expandir mis proyectos con integridad para glorificar su nombre y predicar el evangelio mediante",
        "glosario": [
            "Talentos (Mateo 25:15): Dones, capacidades y capital que Dios confía para multiplicar en su servicio (CBA).",
            "Misión (Mateo 28:19–20): Encargo de Cristo de compartir el evangelio eterno a todas las naciones (CBA).",
        ],
        "bibliografia": [
            "Drucker, P. F. (1967). The effective executive. Harper & Row.",
            "Graham, B. (2006). The intelligent investor (Ed. rev.). HarperBusiness.",
            "Porter, M. E., & Kramer, M. R. (2011). Creating shared value. Harvard Business Review, 89(1/2), 62–77.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "White, E. G. (1940). Consejos sobre mayordomía cristiana. ACES.",
            "Yunus, M. (2007). Creating a world without poverty: Social business and the future of capitalism. PublicAffairs.",
        ],
    },
}

class LibroPDF(FPDF):
    def __init__(self, mostrar_pie: bool = True):
        super().__init__(orientation="P", unit="mm", format="Letter")
        self.mostrar_pie = mostrar_pie

    def footer(self):
        if not self.mostrar_pie or self.page_no() == 1:
            return
        self.set_y(-15)
        self.set_font("Times", "I", 9)
        self.set_text_color(100, 100, 100)
        self.cell(
            0,
            8,
            limpiar_texto_pdf(f"Enseñanzas Bíblicas para la Salud Integral — Página {self.page_no()}"),
            align="C",
        )

def limpiar_texto_pdf(texto: str) -> str:
    reemplazos = {
        "«": '"',
        "»": '"',
        "—": "-",
        "–": "-",
        "’": "'",
        "‘": "'",
        "“": '"',
        "”": '"',
        "…": "...",
    }
    for k, v in reemplazos.items():
        texto = texto.replace(k, v)
    return texto.encode("latin-1", "replace").decode("latin-1")

def extraer_firma_png(dim: str) -> bytes | None:
    raw = st.session_state.get(f"firma_png_{dim}")
    if isinstance(raw, (bytes, bytearray)) and len(raw) > 0:
        return bytes(raw)
    return None

def evaluar_estado_leccion(dim: str) -> tuple[bool, list[str], int]:
    datos = LECCIONES[dim]
    faltantes = []

    for idx in range(1, 6):
        if not st.session_state.get(f"resp_{dim}_{idx}", "").strip():
            faltantes.append(f"Pregunta {idx}")

    comp_txt = st.session_state.get(f"comp_{dim}", "").strip()
    base = datos["compromiso_base"].strip()
    if not comp_txt or comp_txt == base or comp_txt == f"{base} ...":
        faltantes.append("Texto de compromiso")

    if not st.session_state.get(f"acepto_{dim}", False):
        faltantes.append("Casilla de aceptación del compromiso")

    if not st.session_state.get(f"firma_nombre_{dim}", "").strip():
        faltantes.append("Nombre del firmante")

    if extraer_firma_png(dim) is None:
        faltantes.append("Trazo o firma caligráfica")

    if not st.session_state.get(f"pc_{dim}", "").strip():
        faltantes.append("Plan corto plazo")
    if not st.session_state.get(f"pm_{dim}", "").strip():
        faltantes.append("Plan mediano plazo")
    if not st.session_state.get(f"pl_{dim}", "").strip():
        faltantes.append("Plan largo plazo")

    puntajes = [st.session_state.get(f"lik_{dim}_{i}", 3) for i in range(1, 11)]
    return (len(faltantes) == 0), faltantes, sum(puntajes)

def escribir_contenido_leccion(pdf: FPDF, dim: str, contestada: bool = True):
    datos = LECCIONES[dim]
    pan = datos["panorama"]

    def bloque_texto(texto: str, h: float = 5.0, align: str = "J"):
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(
            pdf.epw,
            h,
            limpiar_texto_pdf(texto),
            align=align,
            new_x="LMARGIN",
            new_y="NEXT",
        )

    def linea_simple(texto: str, h: float = 5.5, align: str = "L"):
        pdf.set_x(pdf.l_margin)
        pdf.cell(
            pdf.epw,
            h,
            limpiar_texto_pdf(texto),
            align=align,
            new_x="LMARGIN",
            new_y="NEXT",
        )

    pdf.set_font("Times", "B", 10)
    pdf.set_text_color(140, 105, 35)
    linea_simple("ENSEÑANZAS BÍBLICAS PARA LA SALUD INTEGRAL", h=5, align="C")

    pdf.set_font("Times", "B", 15.5)
    pdf.set_text_color(15, 41, 66)
    linea_simple(dim, h=8.5, align="C")

    pdf.set_font("Times", "I", 10.5)
    pdf.set_text_color(60, 60, 60)
    linea_simple(datos["subtitulo"], h=5.5, align="C")

    pdf.set_font("Times", "", 9.5)
    linea_simple(f"{AUTOR} | Base bíblica: {datos['base_biblica']}", h=5, align="C")
    pdf.ln(2.5)
    pdf.set_draw_color(15, 41, 66)
    pdf.line(pdf.l_margin, pdf.get_y(), pdf.w - pdf.r_margin, pdf.get_y())
    pdf.ln(3.5)

    # Panorama general en 4 subapartados
    pdf.set_font("Times", "B", 11.5)
    pdf.set_text_color(15, 41, 66)
    linea_simple("Panorama general", h=6)
    pdf.set_font("Times", "", 10)
    pdf.set_text_color(25, 25, 25)
    subpan = [
        ("Explicación del tema: ", pan["explicacion"]),
        ("Breve historia de su estudio: ", pan["historia"]),
        ("Personajes principales que han aportado a la ciencia: ", pan["personajes"]),
        ("Últimos hallazgos y tendencias globales: ", pan["hallazgos"]),
    ]
    for etiqueta, texto in subpan:
        bloque_texto(f"- {etiqueta}{texto}", h=5, align="J")
    pdf.ln(2.5)

    # Sección I
    pdf.set_font("Times", "B", 11.5)
    pdf.set_text_color(15, 41, 66)
    linea_simple("Sección I. Preguntas de aplicación práctica", h=6)
    pdf.ln(1)

    for idx, (preg, cita, orientacion) in enumerate(datos["preguntas"], start=1):
        pdf.set_font("Times", "B", 10.2)
        pdf.set_text_color(20, 20, 20)
        bloque_texto(f"{idx}. {preg}", h=5, align="J")

        if contestada:
            resp = st.session_state.get(f"resp_{dim}_{idx}", "").strip()
            pdf.set_font("Times", "", 10.2)
            pdf.set_text_color(15, 41, 66)
            bloque_texto(f"Respuesta: {resp}", h=5, align="J")
        else:
            pdf.set_font("Times", "", 10)
            pdf.set_text_color(70, 70, 70)
            linea_simple("Respuesta: ___________________________________________________________________", h=5.5)
            linea_simple("______________________________________________________________________________", h=5.5)
            linea_simple("______________________________________________________________________________", h=5.5)

        pdf.set_font("Times", "I", 9.5)
        pdf.set_text_color(65, 65, 65)
        bloque_texto(f"Cita bíblica: {cita}", h=4.7, align="J")
        pdf.set_font("Times", "", 9.2)
        bloque_texto(f"Orientación práctica: {orientacion}", h=4.6, align="J")
        pdf.ln(2)

    # Sección II
    pdf.set_font("Times", "B", 11.5)
    pdf.set_text_color(15, 41, 66)
    linea_simple("Sección II. Diagnóstico de la Salud Integral (Escala Likert 1 a 5)", h=6)
    pdf.set_font("Times", "", 9.8)
    pdf.set_text_color(25, 25, 25)

    puntajes = [st.session_state.get(f"lik_{dim}_{i}", 3) for i in range(1, 11)]
    for idx, (item, pts) in enumerate(zip(datos["likert"], puntajes), start=1):
        marca = f"[{pts} / 5 pts]" if contestada else "[ 1 ]  [ 2 ]  [ 3 ]  [ 4 ]  [ 5 ]"
        bloque_texto(f"{idx}. {item}  {marca}", h=4.8, align="L")

    pdf.ln(1.5)
    pdf.set_font("Times", "B", 10)
    pdf.set_text_color(15, 41, 66)
    if contestada:
        total_pts = sum(puntajes)
        prom = total_pts / 10.0
        nivel = (
            "Atención urgente"
            if total_pts <= 20
            else ("En formación" if total_pts <= 32 else ("Desarrollo firme" if total_pts <= 42 else "Mayordomía madura"))
        )
        linea_simple(f"Resultado: {total_pts} / 50 puntos | Promedio: {prom:.1f} / 5.0 | Nivel: {nivel}", h=5.5)
    else:
        linea_simple("Puntaje obtenido: ____ / 50 | Promedio: ____ / 5.0 (10-20 Urgente | 21-32 Formación | 33-42 Firme | 43-50 Madura)", h=5.5)
    pdf.ln(2.5)

    # Sección III
    pdf.set_font("Times", "B", 11.5)
    pdf.set_text_color(15, 41, 66)
    linea_simple("Sección III. Mi compromiso personal y con Dios", h=6)
    pdf.set_font("Times", "", 10)
    pdf.set_text_color(25, 25, 25)

    if contestada:
        compromiso = st.session_state.get(f"comp_{dim}", "").strip()
        firma_nombre = st.session_state.get(f"firma_nombre_{dim}", "").strip()
        fecha_comp = str(st.session_state.get(f"fecha_{dim}", date.today()))
        bloque_texto(compromiso, h=5.2, align="J")
        pdf.ln(2)
        firma_bytes = extraer_firma_png(dim)
        if firma_bytes:
            if pdf.get_y() > 235:
                pdf.add_page()
            y_img = pdf.get_y()
            pdf.image(io.BytesIO(firma_bytes), x=pdf.l_margin + 3, y=y_img, w=58, h=18)
            pdf.set_y(y_img + 19)
        pdf.set_font("Times", "B", 10)
        linea_simple(f"Firmado por: {firma_nombre}   |   Fecha: {fecha_comp}", h=5.5)
    else:
        bloque_texto(f"{datos['compromiso_base']} ___________________________________________________________", h=5.2, align="J")
        pdf.ln(8)
        linea_simple("Firma personal: ____________________________________   Fecha: __________________", h=5.5)
    pdf.ln(2.5)

    # Sección IV
    pdf.set_font("Times", "B", 11.5)
    pdf.set_text_color(15, 41, 66)
    linea_simple("Sección IV. Plan de acción", h=6)
    pdf.set_font("Times", "", 10)
    pdf.set_text_color(25, 25, 25)
    if contestada:
        bloque_texto(f"- Corto plazo (1 a 4 semanas): {st.session_state.get(f'pc_{dim}', '').strip()}", h=5, align="J")
        bloque_texto(f"- Mediano plazo (2 a 6 meses): {st.session_state.get(f'pm_{dim}', '').strip()}", h=5, align="J")
        bloque_texto(f"- Largo plazo (1 año o más): {st.session_state.get(f'pl_{dim}', '').strip()}", h=5, align="J")
    else:
        linea_simple("- Corto plazo (1 a 4 semanas): _________________________________________________", h=5.5)
        linea_simple("- Mediano plazo (2 a 6 meses): _________________________________________________", h=5.5)
        linea_simple("- Largo plazo (1 año o más): ___________________________________________________", h=5.5)
    pdf.ln(2.5)

    # Glosario y Bibliografía de la lección
    pdf.set_font("Times", "B", 11)
    pdf.set_text_color(15, 41, 66)
    linea_simple("Glosario de términos principales", h=5.5)
    pdf.set_font("Times", "", 9.5)
    pdf.set_text_color(30, 30, 30)
    for g in datos["glosario"]:
        bloque_texto(f"- {g}", h=4.7, align="J")
    pdf.ln(2)

    pdf.set_font("Times", "B", 11)
    pdf.set_text_color(15, 41, 66)
    linea_simple("Bibliografía de la lección", h=5.5)
    pdf.set_font("Times", "", 9.2)
    pdf.set_text_color(35, 35, 35)
    for ref in datos["bibliografia"]:
        bloque_texto(ref, h=4.6, align="L")

def generar_leccion_pdf(dim: str) -> bytes:
    pdf = LibroPDF(mostrar_pie=True)
    pdf.set_margins(22, 20, 22)
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    escribir_contenido_leccion(pdf, dim, contestada=True)
    return bytes(pdf.output())
def _renderizar_libro_pasada(contestadas: bool, mapa_paginas: dict[str, int]) -> tuple[bytes, dict[str, int]]:
    pdf = LibroPDF(mostrar_pie=True)
    pdf.set_margins(22, 20, 22)
    pdf.set_auto_page_break(auto=True, margin=20)

    # Página 1: Portada
    pdf.add_page()
    pdf.set_draw_color(15, 41, 66)
    pdf.set_line_width(1.2)
    pdf.rect(14, 14, 187.9, 251.4)
    pdf.set_draw_color(180, 142, 62)
    pdf.set_line_width(0.5)
    pdf.rect(17, 17, 181.9, 245.4)

    pdf.set_y(55)
    pdf.set_font("Times", "B", 12)
    pdf.set_text_color(140, 105, 35)
    pdf.cell(pdf.epw, 7, limpiar_texto_pdf("OBRA DE ESTUDIO Y AUTOEVALUACIÓN INTEGRAL"), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(6)
    pdf.set_font("Times", "B", 24)
    pdf.set_text_color(15, 41, 66)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(pdf.epw, 12, limpiar_texto_pdf("ENSEÑANZAS BÍBLICAS PARA LA SALUD INTEGRAL"), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(4)
    pdf.set_font("Times", "I", 13)
    pdf.set_text_color(60, 60, 60)
    etiqueta_ed = "Edición de Estudio Contestada y Firmada" if contestadas else "Cuaderno de Estudio para Contestar"
    pdf.cell(pdf.epw, 8, limpiar_texto_pdf(f"Principios Bíblicos para la Salud Integral · {etiqueta_ed}"), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(18)
    pdf.set_draw_color(180, 142, 62)
    pdf.line(55, pdf.get_y(), 160.9, pdf.get_y())
    pdf.ln(10)

    pdf.set_font("Times", "B", 14)
    pdf.set_text_color(15, 41, 66)
    pdf.cell(pdf.epw, 8, limpiar_texto_pdf(AUTOR), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Times", "", 11.5)
    pdf.set_text_color(70, 70, 70)
    pdf.cell(pdf.epw, 7, limpiar_texto_pdf("Enfoque filosófico y teológico"), align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(pdf.epw, 7, limpiar_texto_pdf(f"Fecha de emisión: {date.today()}"), align="C", new_x="LMARGIN", new_y="NEXT")

    # Página 2: Índice temático con números de página
    pdf.add_page()
    pdf.set_font("Times", "B", 17)
    pdf.set_text_color(15, 41, 66)
    pdf.cell(pdf.epw, 10, limpiar_texto_pdf("ÍNDICE TEMÁTICO POR DIMENSIONES"), align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.set_draw_color(15, 41, 66)
    pdf.line(22, pdf.get_y(), 193.9, pdf.get_y())
    pdf.ln(6)

    pdf.set_font("Times", "B", 10.5)
    pdf.cell(145, 7, limpiar_texto_pdf("Dimensión y temática"), border="B")
    pdf.cell(26.9, 7, limpiar_texto_pdf("Página"), border="B", align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    for dim, info in LECCIONES.items():
        pag_num = mapa_paginas.get(dim, 0)
        pdf.set_x(pdf.l_margin)
        pdf.set_font("Times", "B", 10.5)
        pdf.set_text_color(15, 41, 66)
        pdf.cell(145, 6, limpiar_texto_pdf(dim))
        pdf.cell(26.9, 6, f"p. {pag_num}", align="R", new_x="LMARGIN", new_y="NEXT")

        pdf.set_x(pdf.l_margin)
        pdf.set_font("Times", "I", 9.5)
        pdf.set_text_color(70, 70, 70)
        pdf.multi_cell(150, 4.8, limpiar_texto_pdf(info["subtitulo"]), align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2.5)

    # Páginas de las 8 lecciones
    paginas_reales: dict[str, int] = {}
    for dim in LECCIONES:
        pdf.add_page()
        paginas_reales[dim] = pdf.page_no()
        escribir_contenido_leccion(pdf, dim, contestada=contestadas)

    return bytes(pdf.output()), paginas_reales

def generar_libro_completo_pdf(contestadas: bool) -> bytes:
    _, mapa = _renderizar_libro_pasada(contestadas=contestadas, mapa_paginas={})
    pdf_final, _ = _renderizar_libro_pasada(contestadas=contestadas, mapa_paginas=mapa)
    return pdf_final

def generar_qr_png(url: str, tamano_px: int = 512) -> bytes:
    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=12,
        border=3,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#0F2942", back_color="white").convert("RGB")
    img = img.resize((tamano_px, tamano_px), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()

def generar_certificado_bautismo_pdf(
    nombre_candidato: str,
    fecha_bautismo: str,
    iglesia: str,
    distrito: str,
    ministro: str,
    anciano: str,
    cita_elegida: str,
) -> tuple[bytes, str]:
    huella = hashlib.sha256(
        f"{nombre_candidato}|{fecha_bautismo}|{iglesia}|{ministro}".encode("utf-8")
    ).hexdigest()[:12].upper()
    folio = f"SB-BAU-{fecha_bautismo.replace('-', '')}-{huella}"

    qr_destino = f"{APP_URL}?folio={folio}" if APP_URL else f"Folio:{folio}"
    qr_bytes = generar_qr_png(qr_destino, tamano_px=300)
    qr_stream = io.BytesIO(qr_bytes)

    pdf = FPDF(orientation="L", unit="mm", format="Letter")
    pdf.set_auto_page_break(auto=False)
    pdf.add_page()

    pdf.set_draw_color(15, 41, 66)
    pdf.set_line_width(1.2)
    pdf.rect(10, 10, 259.4, 195.9)
    pdf.set_draw_color(180, 142, 62)
    pdf.set_line_width(0.5)
    pdf.rect(13.5, 13.5, 252.4, 188.9)

    pdf.set_y(21)
    pdf.set_font("Times", "B", 11)
    pdf.set_text_color(140, 105, 35)
    pdf.cell(0, 6, limpiar_texto_pdf("ENSEÑANZAS BÍBLICAS PARA LA SALUD INTEGRAL · MINISTERIO DE DISCIPULADO"), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Times", "B", 26)
    pdf.set_text_color(15, 41, 66)
    pdf.cell(0, 13, "CERTIFICADO DE BAUTISMO", align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Times", "I", 12)
    pdf.set_text_color(70, 70, 70)
    pdf.cell(0, 7, limpiar_texto_pdf("«Por tanto, id, y haced discípulos a todas las naciones, bautizándolos en el nombre del Padre, y del Hijo, y del Espíritu Santo» (Mateo 28:19)"), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(5)
    pdf.set_font("Times", "", 13)
    pdf.set_text_color(30, 30, 30)
    pdf.cell(0, 8, limpiar_texto_pdf("Por medio del presente documento se hace constar solemne y públicamente que"), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(2)
    pdf.set_font("Times", "B", 23)
    pdf.set_text_color(15, 41, 66)
    pdf.cell(0, 12, limpiar_texto_pdf(nombre_candidato.upper()), align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_draw_color(180, 142, 62)
    pdf.line(55, pdf.get_y(), 224.4, pdf.get_y())

    pdf.ln(4)
    pdf.set_font("Times", "", 12.5)
    pdf.set_text_color(30, 30, 30)
    texto_cuerpo = (
        f"habiendo aceptado a Jesucristo como su Salvador personal, completado su preparación doctrinal "
        f"en las dimensiones de la Salud Integral y profesado su fe en las verdades eternas de la Santa Biblia, "
        f"fue bautizado(a) por inmersión el día {fecha_bautismo} en la congregación «{iglesia}», "
        f"correspondiente al distrito «{distrito}»."
    )
    pdf.set_x(26)
    pdf.multi_cell(227.4, 7, limpiar_texto_pdf(texto_cuerpo), align="C")

    pdf.ln(3)
    pdf.set_font("Times", "I", 11)
    pdf.set_text_color(55, 55, 55)
    pdf.set_x(30)
    pdf.multi_cell(219.4, 6, limpiar_texto_pdf(f"Texto bíblico de consagración: {cita_elegida}"), align="C")

    y_firmas = 156
    pdf.set_draw_color(50, 50, 50)
    pdf.set_line_width(0.35)
    pdf.line(28, y_firmas, 92, y_firmas)
    pdf.line(106, y_firmas, 170, y_firmas)

    pdf.set_font("Times", "B", 10.5)
    pdf.set_text_color(15, 41, 66)
    pdf.set_xy(28, y_firmas + 2)
    pdf.cell(64, 5, limpiar_texto_pdf(ministro), align="C")
    pdf.set_xy(106, y_firmas + 2)
    pdf.cell(64, 5, limpiar_texto_pdf(anciano), align="C")

    pdf.set_font("Times", "", 9.5)
    pdf.set_text_color(80, 80, 80)
    pdf.set_xy(28, y_firmas + 7)
    pdf.cell(64, 5, "Ministro Oficiante", align="C")
    pdf.set_xy(106, y_firmas + 7)
    pdf.cell(64, 5, "Primer Anciano / Secretario(a)", align="C")

    pdf.set_draw_color(15, 41, 66)
    pdf.set_line_width(0.6)
    pdf.rect(182, 134, 83, 62)
    pdf.image(qr_stream, x=185, y=137, w=28, h=28)

    pdf.set_font("Times", "B", 8.5)
    pdf.set_text_color(15, 41, 66)
    pdf.set_xy(215, 137)
    pdf.multi_cell(48, 4.2, "TIMBRE DIGITAL DE AUTENTICIDAD", align="L")

    pdf.set_font("Courier", "", 7.5)
    pdf.set_text_color(40, 40, 40)
    pdf.set_xy(215, 146)
    pdf.multi_cell(48, 3.8, limpiar_texto_pdf(f"Folio:\n{folio}\nAutor: {AUTOR}"), align="L")

    pdf.set_font("Times", "I", 7.5)
    pdf.set_text_color(85, 85, 85)
    pdf.set_xy(185, 168)
    pdf.multi_cell(77, 3.8, limpiar_texto_pdf(f"Verificable en línea mediante QR:\n{APP_URL}"), align="L")

    return bytes(pdf.output()), folio
# ==============================================================================
# INTERFAZ PRINCIPAL DE STREAMLIT
# ==============================================================================
st.title("Enseñanzas Bíblicas para la Salud Integral")
st.caption(f"{AUTOR} | Enfoque filosófico y teológico")

contestadas = []
faltantes_lista = []
filas_revision = []

for dim_nombre in LECCIONES:
    ok, pend, pts_dim = evaluar_estado_leccion(dim_nombre)
    if ok:
        contestadas.append(dim_nombre)
        estado_txt = "✅ Contestada"
        detalle_txt = "Lista para PDF"
    else:
        faltantes_lista.append(dim_nombre)
        estado_txt = "⏳ Faltante"
        detalle_txt = f"Falta: {', '.join(pend[:3])}{'...' if len(pend) > 3 else ''}"
    filas_revision.append(
        {
            "Lección": dim_nombre,
            "Estado": estado_txt,
            "Diagnóstico": f"{pts_dim} / 50 pts",
            "Detalle": detalle_txt,
        }
    )

todas_listas = len(contestadas) == len(LECCIONES)

if todas_listas:
    tab_lecciones, tab_bautismo, tab_qr = st.tabs(
        ["📘 Lecciones y Libros PDF", "🕊️ Certificado Timbrado", "📲 QR Expansible"]
    )
else:
    tab_lecciones, tab_qr = st.tabs(
        ["📘 Lecciones y Libros PDF", "📲 QR Expansible"]
    )
    tab_bautismo = None

# ------------------------------------------------------------------------------
# PESTAÑA 1: LECCIONES, FIRMA EN TIEMPO REAL Y DESCARGA DE LIBROS COMPLETOS
# ------------------------------------------------------------------------------
with tab_lecciones:
    with st.expander(
        f"📊 Revisión de avance y descarga de libro completo ({len(contestadas)} / {len(LECCIONES)} contestadas)",
        expanded=False,
    ):
        st.progress(len(contestadas) / len(LECCIONES))
        c_rev1, c_rev2 = st.columns(2)
        with c_rev1:
            st.markdown("**Lecciones contestadas:**")
            for c in contestadas:
                st.markdown(f"- ✅ {c}")
            if not contestadas:
                st.caption("Aún no has completado ninguna lección.")
        with c_rev2:
            st.markdown("**Lecciones faltantes por contestar:**")
            for f in faltantes_lista:
                st.markdown(f"- ⏳ {f}")
            if not faltantes_lista:
                st.success("¡Has completado las 8 lecciones! Ya tienes disponible tu Certificado Timbrado.")

        st.table(filas_revision)

        st.markdown("#### Descargar todas las lecciones (con portada, índice paginado y numeración)")
        col_lib1, col_lib2 = st.columns(2)
        with col_lib1:
            st.download_button(
                "📖 Libro Completo: Lecciones para Contestar (PDF)",
                data=generar_libro_completo_pdf(contestadas=False),
                file_name="Libro_Salud_Integral_Para_Contestar.pdf",
                mime="application/pdf",
            )
        with col_lib2:
            pdf_todas_cont = generar_libro_completo_pdf(contestadas=True) if todas_listas else b""
            st.download_button(
                "📕 Libro Completo: Lecciones Contestadas (PDF)",
                data=pdf_todas_cont,
                file_name="Libro_Salud_Integral_Contestadas.pdf",
                mime="application/pdf",
                disabled=not todas_listas,
            )
        if not todas_listas:
            st.caption("El botón de **Lecciones Contestadas (PDF)** y el **Certificado Timbrado** se habilitarán al completar y firmar las 8 dimensiones.")

    dimension = st.selectbox("Selecciona la dimensión de estudio:", list(LECCIONES.keys()))
    datos = LECCIONES[dimension]
    pan = datos["panorama"]

    st.subheader(dimension)
    st.markdown(f"**{datos['subtitulo']}**")
    st.info(f"**Base bíblica:** {datos['base_biblica']}")

    with st.expander("Panorama general de la dimensión", expanded=True):
        st.markdown(f"**Explicación del tema:** {pan['explicacion']}")
        st.markdown(f"**Breve historia de su estudio:** {pan['historia']}")
        st.markdown(f"**Personajes principales que han aportado a la ciencia:** {pan['personajes']}")
        st.markdown(f"**Últimos hallazgos y tendencias globales:** {pan['hallazgos']}")

    st.markdown("### Sección I. Preguntas de aplicación práctica")
    respuestas_abiertas = []
    for idx, (preg, cita, orientacion) in enumerate(datos["preguntas"], start=1):
        st.markdown(f"**{idx}. {preg}**")
        resp = st.text_area(
            f"Respuesta {idx}:",
            key=f"resp_{dimension}_{idx}",
            placeholder="Escribe aquí tu respuesta reflexiva...",
            height=80,
        )
        st.markdown(f"> *Cita bíblica:* {cita}")
        st.caption(f"**Orientación práctica:** {orientacion}")
        respuestas_abiertas.append({"pregunta": preg, "respuesta": resp})

    st.divider()
    st.markdown("### Sección II. Diagnóstico de la Salud Integral (Escala Likert 1 a 5)")
    st.caption("1 = Totalmente en desacuerdo | 2 = En desacuerdo | 3 = Neutral | 4 = De acuerdo | 5 = Totalmente de acuerdo")

    puntajes = []
    for idx, item in enumerate(datos["likert"], start=1):
        val = st.slider(f"{idx}. {item}", min_value=1, max_value=5, value=3, key=f"lik_{dimension}_{idx}")
        puntajes.append(val)

    total_pts = sum(puntajes)
    promedio_pts = total_pts / 10.0
    nivel = (
        "Atención urgente"
        if total_pts <= 20
        else ("En formación" if total_pts <= 32 else ("Desarrollo firme" if total_pts <= 42 else "Mayordomía madura"))
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Puntaje total", f"{total_pts} / 50")
    c2.metric("Promedio", f"{promedio_pts:.1f} / 5.0")
    c3.metric("Nivel actual", nivel)

    st.divider()
    st.markdown("### Sección III. Mi compromiso personal y con Dios")
    compromiso = st.text_area(
        "Completa tu pacto:",
        value=f"{datos['compromiso_base']} ...",
        key=f"comp_{dimension}",
        height=85,
    )
    acepto_compromiso = st.checkbox(
        "Acepto este compromiso delante de Dios y me dispongo a practicarlo con su ayuda.",
        key=f"acepto_{dimension}",
    )

    col_f1, col_f2 = st.columns(2)
    firma_nombre = col_f1.text_input("Nombre completo del firmante:", key=f"firma_nombre_{dimension}")
    fecha_comp = col_f2.date_input("Fecha:", value=date.today(), key=f"fecha_{dimension}")

    st.markdown("**Recuadro de firma en tiempo real (dibuja tu firma con el dedo o ratón):**")
    firma_key = f"firma_png_{dimension}"
    if firma_key not in st.session_state:
        st.session_state[firma_key] = b""

    html_firma = """
    <div style="font-family: sans-serif; border: 1.5px solid #0F2942; border-radius: 8px; padding: 10px; background: #F8FAFC; max-width: 440px;">
      <canvas id="pad" width="410" height="130" style="background: #FFFFFF; border: 1px dashed #94A3B8; border-radius: 4px; touch-action: none; width: 100%; cursor: crosshair;"></canvas>
      <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 8px; gap: 8px;">
        <button type="button" onclick="limpiar()" style="padding: 6px 12px; border: 1px solid #CBD5E1; background: #FFFFFF; border-radius: 5px; cursor: pointer; font-size: 13px;">Limpiar trazo</button>
        <button type="button" onclick="copiarFirma()" style="padding: 6px 14px; border: none; background: #0F2942; color: #FFFFFF; border-radius: 5px; cursor: pointer; font-size: 13px; font-weight: 600;">Confirmar firma</button>
      </div>
      <p id="msg" style="margin: 6px 0 0 0; font-size: 12px; color: #0F2942;"></p>
    </div>
    <script>
      const canvas = document.getElementById("pad");
      const ctx = canvas.getContext("2d");
      ctx.fillStyle = "#FFFFFF";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.strokeStyle = "#0F2942";
      ctx.lineWidth = 2.4;
      ctx.lineCap = "round";
      let dibujando = false, tieneTrazo = false;

      function pos(e) {
        const r = canvas.getBoundingClientRect();
        const t = e.touches ? e.touches[0] : e;
        return {
          x: (t.clientX - r.left) * (canvas.width / r.width),
          y: (t.clientY - r.top) * (canvas.height / r.height)
        };
      }
      function iniciar(e) { dibujando = true; tieneTrazo = true; const p = pos(e); ctx.beginPath(); ctx.moveTo(p.x, p.y); e.preventDefault(); }
      function mover(e) { if (!dibujando) return; const p = pos(e); ctx.lineTo(p.x, p.y); ctx.stroke(); e.preventDefault(); }
      function terminar() { dibujando = false; }

      canvas.addEventListener("mousedown", iniciar);
      canvas.addEventListener("mousemove", mover);
      window.addEventListener("mouseup", terminar);
      canvas.addEventListener("touchstart", iniciar, { passive: false });
      canvas.addEventListener("touchmove", mover, { passive: false });
      canvas.addEventListener("touchend", terminar);

      function limpiar() {
        ctx.fillStyle = "#FFFFFF";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        tieneTrazo = false;
        document.getElementById("msg").innerText = "Lienzo limpio.";
      }
      function copiarFirma() {
        if (!tieneTrazo) {
          document.getElementById("msg").innerText = "Por favor traza tu firma antes de confirmar.";
          return;
        }
        const b64 = canvas.toDataURL("image/png");
        navigator.clipboard.writeText(b64).then(() => {
          document.getElementById("msg").innerText = "Firma lista. Pégala abajo o usa la firma caligráfica automática.";
        }).catch(() => {
          document.getElementById("msg").innerText = "Firma trazada.";
        });
      }
    </script>
    """
    st.iframe(html_firma, height=205)

    col_sig1, col_sig2 = st.columns([2, 1])
    with col_sig1:
        b64_input = st.text_input(
            "Código de firma (pega aquí tras pulsar 'Confirmar firma' o deja vacío para firma caligráfica automática):",
            key=f"b64_firma_{dimension}",
            placeholder="data:image/png;base64,...",
        )
    with col_sig2:
        usar_caligrafica = st.checkbox(
            "Generar firma caligráfica con mi nombre",
            value=True,
            key=f"calig_{dimension}",
        )

    if b64_input.startswith("data:image/png;base64,"):
        st.session_state[firma_key] = base64.b64decode(b64_input.split(",", 1)[1])
    elif usar_caligrafica and firma_nombre.strip():
        img_f = Image.new("RGB", (420, 120), "white")
        draw = ImageDraw.Draw(img_f)
        draw.line([(20, 92), (400, 92)], fill="#94A3B8", width=2)
        try:
            fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf", 34)
        except Exception:
            fnt = ImageFont.load_default()
        draw.text((30, 38), firma_nombre.strip(), fill="#0F2942", font=fnt)
        buf_f = io.BytesIO()
        img_f.save(buf_f, format="PNG")
        st.session_state[firma_key] = buf_f.getvalue()
    else:
        st.session_state[firma_key] = b""

    if st.session_state[firma_key]:
        st.image(st.session_state[firma_key], caption="Vista previa de firma que irá en el PDF", width=260)

    st.markdown("### Sección IV. Plan de acción")
    plan_corto = st.text_input("Corto plazo (1 a 4 semanas):", key=f"pc_{dimension}")
    plan_mediano = st.text_input("Mediano plazo (2 a 6 meses):", key=f"pm_{dimension}")
    plan_largo = st.text_input("Largo plazo (1 año o más):", key=f"pl_{dimension}")

    with st.expander("Glosario de términos principales (CBA)"):
        for g in datos["glosario"]:
            st.markdown(f"- {g}")

    with st.expander("Bibliografía de la lección"):
        for ref in datos["bibliografia"]:
            st.markdown(f"- {ref}")

    st.divider()
    leccion_completa, elementos_faltantes, _ = evaluar_estado_leccion(dimension)

    if not leccion_completa:
        st.warning(f"Para habilitar la descarga en PDF de esta lección, completa: **{', '.join(elementos_faltantes)}**.")

    col_d1, col_d2 = st.columns(2)
    with col_d1:
        pdf_leccion_bytes = generar_leccion_pdf(dimension) if leccion_completa else b""
        st.download_button(
            "⬇️ Descargar Lección Contestada (PDF)",
            data=pdf_leccion_bytes,
            file_name=f"{dimension[:14].replace(' ', '_').replace('.', '')}_contestada.pdf",
            mime="application/pdf",
            disabled=not leccion_completa,
        )
    with col_d2:
        resumen_json = {
            "autor": AUTOR,
            "dimension": dimension,
            "contestada": leccion_completa,
            "puntaje_total": total_pts,
            "promedio": promedio_pts,
            "nivel": nivel,
            "respuestas": respuestas_abiertas,
            "compromiso": compromiso,
            "compromiso_aceptado": acepto_compromiso,
            "firmante": firma_nombre,
            "fecha": str(fecha_comp),
            "plan_accion": {"corto": plan_corto, "mediano": plan_mediano, "largo": plan_largo},
        }
        st.download_button(
            "Descargar respaldo (JSON)",
            data=json.dumps(resumen_json, ensure_ascii=False, indent=2).encode("utf-8"),
            file_name=f"evaluacion_{dimension[:12].replace(' ', '_').lower()}.json",
            mime="application/json",
        )
# ------------------------------------------------------------------------------
# PESTAÑA 2: CERTIFICADO DE BAUTISMO TIMBRADO (VISIBLE SOLO AL COMPLETAR LAS 8)
# ------------------------------------------------------------------------------
if tab_bautismo is not None:
    with tab_bautismo:
        st.subheader("Certificado de Bautismo Timbrado")
        st.write(
            "¡Felicidades por completar las 8 dimensiones! Genera tu certificado oficial en PDF con sello digital y folio único."
        )

        with st.form("form_certificado"):
            nombre_cand = st.text_input(
                "Nombre completo del bautizado(a):", placeholder="Ej. Juan Pérez López"
            )
            col_b1, col_b2 = st.columns(2)
            fecha_bau = col_b1.date_input("Fecha de bautismo:", value=date.today())
            iglesia_bau = col_b2.text_input(
                "Iglesia o congregación:", placeholder="Ej. Iglesia Central"
            )
            col_b3, col_b4 = st.columns(2)
            distrito_bau = col_b3.text_input(
                "Distrito / Asociación:", placeholder="Ej. Distrito Norte"
            )
            ministro_bau = col_b4.text_input(
                "Ministro oficiante:", placeholder="Ptr. Nombre Apellido"
            )
            anciano_bau = st.text_input(
                "Primer anciano o secretario(a):", placeholder="Nombre completo"
            )
            cita_bau = st.selectbox(
                "Texto bíblico de consagración:",
                [
                    "«Porque somos sepultados juntamente con él para muerte por el bautismo, a fin de que como Cristo resucitó de los muertos por la gloria del Padre, así también nosotros andemos en vida nueva» (Romanos 6:4, RV1960).",
                    "«Ahora, pues, ¿por qué te detienes? Levántate y bautízate, y lava tus pecados, invocando su nombre» (Hechos 22:16, RV1960).",
                    "«El que creyere y fuere bautizado, será salvo» (Marcos 16:16, RV1960).",
                ],
            )
            generar_btn = st.form_submit_button("Generar Certificado Timbrado")

        if generar_btn:
            if not nombre_cand.strip():
                st.error("Por favor escribe el nombre completo del candidato(a).")
            else:
                pdf_bytes, folio_gen = generar_certificado_bautismo_pdf(
                    nombre_candidato=nombre_cand.strip(),
                    fecha_bautismo=str(fecha_bau),
                    iglesia=iglesia_bau.strip() or "Congregación Local",
                    distrito=distrito_bau.strip() or "Distrito Misionero",
                    ministro=ministro_bau.strip() or "Ministro Oficiante",
                    anciano=anciano_bau.strip() or "Secretaría de Iglesia",
                    cita_elegida=cita_bau,
                )
                st.success(f"Certificado timbrado emitido con folio **{folio_gen}**.")
                st.download_button(
                    "⬇️ Descargar Certificado de Bautismo Timbrado (PDF)",
                    data=pdf_bytes,
                    file_name=f"Certificado_Bautismo_{nombre_cand.strip().replace(' ', '_')}.pdf",
                    mime="application/pdf",
                )

# ------------------------------------------------------------------------------
# PESTAÑA 3: QR EXPANSIBLES OCULTOS EN DESPLEGABLES INDEPENDIENTES
# ------------------------------------------------------------------------------
with tab_qr:
    st.subheader("Códigos QR de la Aplicación")
    st.write(
        "Despliega únicamente el código QR que necesites escanear, expandir o descargar en alta resolución:"
    )

    with st.expander("🌐 Mostrar QR para abrir en Navegador (Web / iPhone / PC)", expanded=False):
        if APP_URL:
            tamano_web = st.slider(
                "Expandir tamaño del QR Web (píxeles):",
                min_value=250,
                max_value=1200,
                value=500,
                step=50,
                key="slider_qr_web",
            )
            qr_web_png = generar_qr_png(APP_URL, tamano_px=tamano_web)
            st.image(
                qr_web_png,
                caption=f"QR Navegador ({tamano_web}x{tamano_web} px)",
                width=min(tamano_web, 650),
            )
            st.download_button(
                f"⬇️ Descargar QR Navegador en PNG ({tamano_web}x{tamano_web} px)",
                data=qr_web_png,
                file_name=f"QR_Web_Salud_Biblia_{tamano_web}px.png",
                mime="image/png",
                key="dl_qr_web",
            )
        else:
            st.info("Configura `app_url` en los Secrets de Streamlit.")

    with st.expander("🤖 Mostrar QR para descargar SaBi.apk (Solo Android)", expanded=False):
        if APK_URL:
            tamano_apk = st.slider(
                "Expandir tamaño del QR SaBi.apk (píxeles):",
                min_value=250,
                max_value=1200,
                value=500,
                step=50,
                key="slider_qr_apk",
            )
            qr_apk_png = generar_qr_png(APK_URL, tamano_px=tamano_apk)
            st.image(
                qr_apk_png,
                caption=f"QR Instalador Android SaBi.apk ({tamano_apk}x{tamano_apk} px)",
                width=min(tamano_apk, 650),
            )
            col_apk1, col_apk2 = st.columns(2)
            with col_apk1:
                st.download_button(
                    f"⬇️ Descargar QR SaBi.apk en PNG ({tamano_apk}x{tamano_apk} px)",
                    data=qr_apk_png,
                    file_name=f"QR_APK_SaBi_{tamano_apk}px.png",
                    mime="image/png",
                    key="dl_qr_apk",
                )
            with col_apk2:
                st.link_button(
                    "📲 Descarga directa SaBi.apk",
                    url=APK_URL,
                    type="primary",
                )
        else:
            st.info("Configura `apk_url` en los Secrets de Streamlit.")
