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
    page_title="Salud en la Biblia — Dr. Jacob Zumaya Prianti",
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
AUTOR = "Dr. Jacob Zumaya Prianti"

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
                "Fija una hora regular para dormir y apaga toda pantalla luminosa 30 minutos antes de acostarte.",
                "Al respetar el descanso diario se restauran las neuronas, se estabiliza el estado de ánimo y se mantiene vigor claro para servir a Dios. Como afirma Elena G. de White: «Puesto que la mente y el alma hallan expresión por medio del cuerpo, tanto el vigor mental como el espiritual dependen en gran parte de la fuerza y la actividad físicas» (White, 1903, p. 195).",
                "Ignorar la regularidad del sueño altera el metabolismo, debilita la memoria y eleva el riesgo cardiovascular. El neurocientífico Matthew Walker advierte que «la privación crónica de sueño deteriora el sistema inmunológico y duplica el riesgo de enfermedades metabólicas y neurodegenerativas» (Walker, 2017, p. 164).",
            ),
            (
                "¿Cómo proteger mi salud al relacionarme con la naturaleza y los animales? [Preventivo]",
                "«El justo cuida de la vida de su bestia; mas el corazón de los impíos es cruel» (Proverbios 12:10, RV1960).",
                "Busca contacto semanal con luz solar matutina, aire puro y trato compasivo hacia los animales.",
                "El contacto frecuente con la creación calma el sistema nervioso, mejora la síntesis de vitamina D y cultiva ternura de carácter. Elena G. de White señala: «El aire puro, el sol, la abstinencia, el descanso, el ejercicio, un régimen alimenticio conveniente, el agua y la confianza en el poder divino son los verdaderos remedios» (White, 1905, p. 89).",
                "El encierro prolongado y la desconexión con el entorno natural incrementan el cortisol, la ansiedad y el sedentarismo. Estudios de salud ambiental demuestran que «la privación de espacios verdes y luz natural eleva significativamente los marcadores de estrés crónico y depresión urbana» (Bratman et al., 2019, p. 4).",
            ),
            (
                "¿Qué límites físicos estableceré frente a las pantallas y la tecnología? [Preventivo]",
                "«Todas las cosas me son lícitas, mas no todas convienen; todas las cosas me son lícitas, mas yo no me dejaré dominar de ninguna» (1 Corintios 6:12, RV1960).",
                "Realiza pausas visuales y posturales de 5 minutos por cada hora frente a dispositivos digitales.",
                "Gobernar el uso tecnológico protege la vista, preserva la postura cervical y libera tiempo para la familia. Elena G. de White enseña: «La verdadera temperancia nos enseña a abstenernos por completo de lo que es perjudicial, y a usar cuerdamente lo que es saludable» (White, 1890, p. 3).",
                "La exposición continua sin pausas provoca fatiga visual digital, dolor musculoesquelético y fragmentación del sueño. La Organización Mundial de la Salud advierte que «el comportamiento sedentario prolongado frente a pantallas constituye un factor crítico de mortalidad prematura y trastornos metabólicos» (OMS, 2020, p. 12).",
            ),
            (
                "¿Qué efecto tendrá en diez años cuidar hoy mi alimentación e hidratación? [Predictivo]",
                "«Si, pues, coméis o bebéis, o hacéis otra cosa, hacedlo todo para la gloria de Dios» (1 Corintios 10:31, RV1960).",
                "Prioriza agua natural pura, frutas, verduras, cereales integrales y legumbres en cada comida.",
                "Una nutrición sencilla y rica en alimentos integrales fortalece la inmunidad, previene enfermedades crónicas y prolonga la lucidez mental. Elena G. de White destaca: «Los cereales, las frutas, las oleaginosas y las legumbres constituyen el alimento escogido para nosotros por el Creador» (White, 1905, p. 228).",
                "El consumo habitual de ultraprocesados, azúcares refinados y baja hidratación acelera la inflamación sistémica y el envejecimiento celular. Como señala Michael Pollan, «las dietas occidentales dominadas por productos ultraprocesados explican el aumento global de obesidad, diabetes tipo 2 y cardiopatías» (Pollan, 2008, p. 10).",
            ),
            (
                "¿Cómo unir el cuidado corporal con el servicio práctico al prójimo? [Correctivo y predictivo]",
                "«Así que, según tengamos oportunidad, hagamos bien a todos, y mayormente a los de la familia de la fe» (Gálatas 6:10, RV1960).",
                "Emplea tu fuerza física semanalmente para auxiliar a familiares, enfermos o adultos mayores.",
                "Poner la salud al servicio del prójimo multiplica el gozo, fortalece el corazón y cumple la misión cristiana. Elena G. de White afirma: «Hacer el bien es una obra que beneficia tanto al que da como al que recibe» (White, 1905, p. 196).",
                "Vivir centrado únicamente en la estética o comodidad personal conduce al aislamiento y al vacío existencial. La investigación clínica sobre longevidad confirma que «la falta de propósito altruista y participación comunitaria incrementa la vulnerabilidad física y el deterioro cognitivo en la madurez» (Waldinger & Schulz, 2023, p. 88).",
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
            "Bratman, G. N., Anderson, C. B., Berman, M. G., Cochran, B., De Vries, S., Flanders, J., Folke, C., Frumkin, H., Gross, J. J., Hartig, T., Kahn, P. H., Kuo, M., Lawler, J. J., Levin, P. S., Lindahl, T., Meyer-Lindenberg, A., Mitchell, R., Ouyang, Z., Roe, J., ... Daily, G. C. (2019). Nature and mental health: An ecosystem service perspective. Science Advances, 5(7), eaax0903.",
            "Cooper, K. H. (1968). Aerobics. M. Evans and Company.",
            "Hipócrates. (1983). Tratados hipocráticos (Vol. 1). Gredos.",
            "Kellogg, J. H. (1903). Rational hydrotherapy. F. A. Davis Company.",
            "Organización Mundial de la Salud. (2020). Directrices de la OMS sobre actividad física y hábitos sedentarios. OMS.",
            "Pollan, M. (2008). In defense of food: An eater's manifesto. Penguin Press.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "Waldinger, R., & Schulz, M. (2023). The good life: Lessons from the world's longest scientific study of happiness. Simon & Schuster.",
            "Walker, M. (2017). Why we sleep: Unlocking the power of sleep and dreams. Scribner.",
            "White, E. G. (1890). Christian temperance and Bible hygiene. Good Health Publishing Company.",
            "White, E. G. (1903). La educación. ACES.",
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
                "Elimina contenidos violentos, morbosos o alarmistas de tus redes y medios habituales.",
                "Al custodiar las avenidas del alma se conserva la paz interior, la sensibilidad espiritual y la claridad de juicio. Elena G. de White advierte: «Todos debieran vigilar los sentidos, no sea que Satanás obtenga la victoria sobre ellos; porque estas son las avenidas del alma» (White, 1948, p. 324).",
                "La exposición continua a contenidos violentos o sensacionalistas desensibiliza la conciencia y eleva la ansiedad crónica. Investigaciones en psicología de los medios demuestran que «el consumo repetido de noticias alarmistas y violencia audiovisual incrementa el estrés agudo, la hipervigilancia y la desregulación emocional» (Bushman & Anderson, 2009, p. 274).",
            ),
            (
                "¿Cómo desarrollar el hábito de pensar antes de reaccionar ante una provocación? [Preventivo]",
                "«Por esto, mis amados hermanos, todo hombre sea pronto para oír, tardo para hablar, tardo para airarse» (Santiago 1:19, RV1960).",
                "Introduce una pausa consciente de silencio y oración antes de responder en momentos de tensión.",
                "El dominio de la lengua y la reflexión pausada desactivan conflictos familiares y fortalecen la autoridad moral. Elena G. de White enseña: «La mayor evidencia del poder del cristianismo en una persona es el dominio propio; el que no domina su espíritu es como una ciudad derribada y sin muro» (White, 1898, p. 267).",
                "Reaccionar de forma impulsiva activa respuestas automáticas de ataque que nublan el razonamiento lógico. Como explica Daniel Kahneman, «cuando la mente opera bajo ira o prisa, el pensamiento rápido e impulsivo desplaza al juicio analítico deliberado y multiplica los errores interpersonales» (Kahneman, 2011, p. 41).",
            ),
            (
                "¿Qué disciplina de estudio fortalecerá mi discernimiento espiritual y profesional? [Preventivo]",
                "«Procura con diligencia presentarte a Dios aprobado, como obrero que no tiene de qué avergonzarse, que usa bien la palabra de verdad» (2 Timoteo 2:15, RV1960).",
                "Dedica al menos 30 minutos diarios sin teléfono al estudio profundo de las Escrituras y de tu área de servicio.",
                "El estudio concentrado desarrolla la capacidad de análisis, fortalece la memoria y prepara la mente para decisiones trascendentes. Elena G. de White afirma: «La mente humana se eleva y ennoblece al relacionarse con los grandes temas de la revelación divina» (White, 1903, p. 124).",
                "La fragmentación constante de la atención por notificaciones impide la consolidación del aprendizaje complejo. Cal Newport señala que «la multitarea digital permanente reduce de manera persistente la capacidad de concentración profunda y empobrece la calidad del pensamiento» (Newport, 2016, p. 43).",
            ),
            (
                "¿Qué consecuencias traerá renovar mi mente mediante la verdad bíblica? [Predictivo]",
                "«No os conforméis a este siglo, sino transformaos por medio de la renovación de vuestro entendimiento...» (Romanos 12:2, RV1960).",
                "Contrasta tus criterios diarios con los principios eternos de la Palabra de Dios antes de decidir.",
                "La renovación continua del entendimiento produce estabilidad emocional, discernimiento moral y resiliencia frente a las crisis culturales. Elena G. de White declara: «Es una ley de la mente humana que nos transformamos mediante aquello que contemplamos» (White, 1911, p. 512).",
                "Adoptar pasivamente los criterios del entorno sin examen crítico genera vulnerabilidad ante la manipulación y el relativismo. Carol S. Dweck observa que «una mentalidad rígida y condicionada por la aprobación externa limita el aprendizaje, bloquea la autocrítica y debilita la capacidad de adaptación» (Dweck, 2006, p. 18).",
            ),
            (
                "¿Cómo usar mis capacidades mentales para edificar a quienes me rodean? [Correctivo y predictivo]",
                "«...todo lo que es verdadero, todo lo honesto, todo lo justo, todo lo puro, todo lo amable... en esto pensad» (Filipenses 4:8, RV1960).",
                "Orienta tus conversaciones y proyectos hacia soluciones constructivas, gratitud y esperanza.",
                "Cultivar pensamientos nobles transforma el clima emocional del hogar y convierte la mente en instrumento de bendición comunitaria. Elena G. de White expresa: «Educad la mente para que piense en lo puro y noble, y vuestra influencia será un sabor de vida para vida» (White, 1905, p. 391).",
                "Alimentar la rumiación negativa, la queja o el cinismo contamina las relaciones y agota la energía cognitiva. William James ya advertía que «la facultad de traer voluntariamente de vuelta una atención errante hacia ideas constructivas es la raíz misma del juicio, el carácter y la voluntad» (James, 1890, p. 424).",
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
            "Bushman, B. J., & Anderson, C. A. (2009). Comfortably numb: Desensitizing effects of violent media on helping others. Psychological Science, 20(3), 273–277.",
            "Dweck, C. S. (2006). Mindset: The new psychology of success. Random House.",
            "James, W. (1890). The principles of psychology (Vol. 1). Henry Holt.",
            "Kahneman, D. (2011). Thinking, fast and slow. Farrar, Straus and Giroux.",
            "Newport, C. (2016). Deep work: Rules for focused success in a distracted world. Grand Central Publishing.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "White, E. G. (1898). El Deseado de todas las gentes. ACES.",
            "White, E. G. (1903). La educación. ACES.",
            "White, E. G. (1905). El ministerio de curación. ACES.",
            "White, E. G. (1911). El conflicto de los siglos. ACES.",
            "White, E. G. (1948). Testimonios para la iglesia (Tomo 3). ACES.",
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
                "Consagra cada mañana tu voluntad a Cristo en oración personal antes de comenzar tus actividades.",
                "Aceptar a Jesús como Salvador otorga identidad filial, paz profunda y motivación genuina para transformar todo hábito. Elena G. de White declara: «Conságrate a Dios todas las mañanas; haz de esto tu primer trabajo. Sea tu oración: “Tómame, ¡oh Señor!, como enteramente tuyo”» (White, 1892, p. 70).",
                "Intentar reformar la conducta sin una relación viva con Dios produce agotamiento moral y vacío interior. Viktor E. Frankl advierte que «el vacío existencial y la ausencia de un sentido trascendente de vida constituyen el principal detonante de desesperanza y desorientación en la sociedad moderna» (Frankl, 1946, p. 112).",
            ),
            (
                "¿Qué lugar ocupa el estudio diario de la Biblia en mis decisiones cotidianas? [Preventivo]",
                "«Lámpara es a mis pies tu palabra, y lumbrera a mi camino» (Salmo 119:105, RV1960).",
                "Estudia un pasaje de las Escrituras cada mañana con espíritu reflexivo y aplicación práctica.",
                "La lectura bíblica diaria ilumina el juicio moral, fortalece la resiliencia ante las crisis y afianza la fe. Elena G. de White afirma: «Nada hay tan apropiado para vigorizar la inteligencia como el estudio de las Santas Escrituras; ningún otro libro es tan potente para elevar los pensamientos» (White, 1892, p. 90).",
                "Descuidar el alimento espiritual deja el criterio humano a merced de las presiones e impulsos cambiantes del entorno. Investigaciones sobre afrontamiento espiritual señalan que «la carencia de referentes sagrados estables disminuye la capacidad de resiliencia psicológica frente a pérdidas y crisis graves» (Pargament, 1997, p. 298).",
            ),
            (
                "¿Por qué es vital mantener constante mi asistencia y participación en el templo? [Preventivo]",
                "«No dejando de congregarnos, como algunos tienen por costumbre, sino exhortándonos; y tanto más, cuanto veis que aquel día se acerca» (Hebreos 10:25, RV1960).",
                "Participa con regularidad en la adoración congregacional, el estudio grupal y el servicio misionero.",
                "La comunión en el templo fortalece el apoyo mutuo, renueva la esperanza y consolida la fe compartida. Elena G. de White enseña: «Nadie puede descuidar la comunión con los creyentes sin sufrir pérdida espiritual; en el culto unido Dios derrama bendiciones especiales» (White, 1948, p. 114).",
                "El aislamiento religioso debilita la perseverancia y priva al individuo de una red protectora de apoyo moral. El investigador médico Harold G. Koenig concluye que «la participación regular en comunidades de fe se asocia consistentemente con menor incidencia de depresión, mayor esperanza y mayor longevidad» (Koenig, 2012, p. 8).",
            ),
            (
                "¿Cómo transforma mi estilo de vida actual la esperanza en la segunda venida de Cristo? [Predictivo]",
                "«Y si me fuere y os preparare lugar, vendré otra vez, y os tomaré a mí mismo, para que donde yo estoy, vosotros también estéis» (Juan 14:3, RV1960).",
                "Organiza tus prioridades, relaciones y proyectos a la luz del pronto regreso de Jesús.",
                "La esperanza bienaventurada purifica las motivaciones, infunde serenidad ante la incertidumbre y da propósito eterno a cada dimensión de la salud. Elena G. de White expresa: «La venida del Señor ha sido en todas las edades la esperanza de sus verdaderos discípulos» (White, 1911, p. 302).",
                "Vivir sin horizonte eterno fomenta el materialismo, la ansiedad por lo pasajero y la pérdida de propósito ante la finitud. Estudios sobre psicología de la gratitud y la esperanza muestran que «la falta de proyección trascendente erosiona el bienestar subjetivo y aumenta la vulnerabilidad al cinismo» (Emmons, 2007, p. 142).",
            ),
            (
                "¿Qué incoherencia entre mis valores espirituales y mis actos debo corregir esta semana? [Correctivo y predictivo]",
                "«Oh hombre, él te ha declarado lo que es bueno, y qué pide Jehová de ti: solamente hacer justicia, y amar misericordia, y humillarte ante tu Dios» (Miqueas 6:8, RV1960).",
                "Alinea tu trato familiar, laboral y económico con la justicia, la misericordia y la humildad.",
                "La integridad entre fe y práctica produce paz de conciencia, autoridad espiritual y testimonio convincente. Elena G. de White declara: «El argumento más poderoso en favor del evangelio es un cristiano amante y amable» (White, 1905, p. 373).",
                "La incoherencia entre lo que se profesa y lo que se practica genera disonancia interna y descrédito social. La psicología moral advierte que «la fractura sostenida entre valores declarados y conducta cotidiana provoca desgaste emocional y pérdida de confianza interpersonal» (Festinger, 1957, p. 31).",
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
            "Festinger, L. (1957). A theory of cognitive dissonance. Stanford University Press.",
            "Frankl, V. E. (1946). El hombre en busca de sentido. Herder.",
            "Koenig, H. G. (2012). Religion, spirituality, and health: The research and clinical implications. ISRN Psychiatry, 2012, 278730.",
            "Pargament, K. I. (1997). The psychology of religion and coping. Guilford Press.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "White, E. G. (1892). El camino a Cristo. ACES.",
            "White, E. G. (1905). El ministerio de curación. ACES.",
            "White, E. G. (1911). El conflicto de los siglos. ACES.",
            "White, E. G. (1948). Testimonios para la iglesia (Tomo 5). ACES.",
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
                "Equilibra tu agenda diaria combinando planificación ordenada con presencia plena sin mirar el reloj.",
                "Contar los días con sabiduría divina permite cumplir los deberes con puntualidad sin perder el sentido trascendente de cada instante. Elena G. de White enseña: «Nuestro tiempo pertenece a Dios. Cada momento es suyo, y nos hallamos bajo la más solemne obligación de aprovecharlo para su gloria» (White, 1900, p. 277).",
                "Vivir esclavizado únicamente al reloj produce ansiedad crónica, mientras que ignorar toda estructura lleva al caos y al incumplimiento. El filósofo Paul Tillich advierte que «cuando el tiempo cuantitativo (cronos) devora por completo al tiempo cualitativo y pleno de sentido (kairós), la existencia humana se vacía y mecaniza» (Tillich, 1963, p. 369).",
            ),
            (
                "¿Cómo preparar mi semana para santificar el sábado como encuentro sagrado con Dios y la familia? [Preventivo]",
                "«Acuérdate del día de reposo para santificarlo. Seis días trabajarás, y harás toda tu obra; mas el séptimo día es reposo para Jehová tu Dios» (Éxodo 20:8–10, RV1960).",
                "Concluye tus deberes laborales y domésticos antes de la puesta de sol del viernes para recibir el sábado en paz.",
                "La observancia fiel del sábado restaura el vínculo con el Creador, renueva las fuerzas físicas y une a la familia en adoración. Elena G. de White afirma: «El sábado fue hecho para el hombre, para ser una bendición para él, apartando su mente de las labores seculares para contemplar la bondad y gloria de Dios» (White, 1898, p. 255).",
                "Trabajar ininterrumpidamente los siete días de la semana erosiona la salud cardiovascular, la creatividad y la vida familiar. Abraham Joshua Heschel señala que «quien no sabe detener la conquista del espacio durante un día a la semana termina siendo esclavo de las cosas y pierde su libertad interior» (Heschel, 1951, p. 28).",
            ),
            (
                "¿Qué compromisos recurrentes debo eliminar de mi agenda por no aportar valor real? [Preventivo]",
                "«Todo tiene su tiempo, y todo lo que se quiere debajo del cielo tiene su hora» (Eclesiastés 3:1, RV1960).",
                "Renuncia con serenidad a actividades triviales o urgencias ajenas que desplazan a Dios y a tu hogar.",
                "Establecer prioridades claras libera energía para las vocaciones esenciales y previene el desgaste emocional. Elena G. de White aconseja: «Debe haber orden y método en todo lo que emprendemos; muchos malgastan horas preciosas por falta de propósito definido» (White, 1903, p. 206).",
                "Intentar abarcarlo todo sin discernir límites conduce inevitablemente al síndrome de desgaste profesional (*burnout*). Oliver Burkeman observa que «la ilusión de querer hacer caber demandas infinitas en una vida finita es la causa directa de la prisa crónica y la insatisfacción constante» (Burkeman, 2021, p. 34).",
            ),
            (
                "¿Qué fruto producirá en mi hogar y ministerio aplicar la complementariedad C&K? [Predictivo]",
                "«Aprovechando bien el tiempo, porque los días son malos» (Efesios 5:16, RV1960).",
                "Usa Cronos para agendar citas fijas e inamovibles de Kairós con Dios, tu cónyuge y tus hijos.",
                "Integrar estructura y profundidad relacional fortalece la confianza familiar y multiplica la fecundidad del servicio cristiano. Elena G. de White destaca: «El tiempo empleado en cultivar la piedad en el hogar y en instruir a los hijos produce frutos que perduran por la eternidad» (White, 1952, p. 168).",
                "Postergar indefinidamente los encuentros profundos hasta «tener tiempo libre» provoca distanciamiento afectivo irreversible. Peter F. Drucker advierte que «quien no controla y protege su tiempo para las prioridades fundamentales termina disperso en lo trivial sin lograr resultados duraderos» (Drucker, 1967, p. 26).",
            ),
            (
                "¿Cómo discernir el momento oportuno (Kairós) para hablar, actuar o esperar con sabiduría? [Correctivo y predictivo]",
                "«El corazón del sabio discierne el tiempo y el juicio» (Eclesiastés 8:5, RV1960).",
                "Ora y escucha con atención antes de abordar conversaciones delicadas para elegir el momento propicio.",
                "Actuar en el tiempo oportuno de Dios evita confrontaciones estériles y abre puertas a la reconciliación genuina. Elena G. de White expresa: «Una palabra hablada a su debido tiempo, con espíritu manso y amoroso, puede salvar un alma de la ruina» (White, 1905, p. 122).",
                "Forzar decisiones o conversaciones bajo cansancio o enojo destruye la receptividad del interlocutor. Investigaciones sobre toma de decisiones y ritmos biológicos confirman que «el momento del día y el estado emocional determinan drásticamente la calidad del juicio y la apertura al acuerdo» (Pink, 2018, p. 45).",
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
            "Pink, D. H. (2018). When: The scientific secrets of perfect timing. Riverhead Books.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "Tillich, P. (1963). Systematic theology (Vol. 3). University of Chicago Press.",
            "White, E. G. (1898). El Deseado de todas las gentes. ACES.",
            "White, E. G. (1900). Palabras de vida del gran Maestro. ACES.",
            "White, E. G. (1903). La educación. ACES.",
            "White, E. G. (1905). El ministerio de curación. ACES.",
            "White, E. G. (1952). El hogar cristiano. ACES.",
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
                "Escucha con empatía y humildad antes de justificar o defender tu postura.",
                "La escucha compasiva y la lealtad en momentos difíciles consolidan vínculos de confianza duradera y sanan heridas relacionales. Elena G. de White enseña: «La cortesía cristiana y el espíritu de bondad y simpatía constituyen el vínculo que une los corazones en verdadera fraternidad» (White, 1952, p. 386).",
                "Responder constantemente a la defensiva levanta muros emocionales y erosiona la intimidad familiar y comunitaria. El psicólogo John Gottman advierte que «la actitud defensiva crónica y el desprecio constituyen los predictores más certeros de ruptura y deterioro en las relaciones cercanas» (Gottman & Silver, 2015, p. 33).",
            ),
            (
                "¿Cómo establecer límites claros y respetuosos sin caer en agresividad ni sometimiento? [Preventivo]",
                "«Pero sea vuestro hablar: Sí, sí; no, no; porque lo que es más de esto, de mal procede» (Mateo 5:37, RV1960).",
                "Comunica tus acuerdos, tiempos y límites con honestidad, firmeza y serenidad.",
                "La claridad veraz en el hablar genera respeto mutuo, previene malentendidos y protege la paz interior. Elena G. de White afirma: «La integridad transparente y la palabra fiel honran a Dios y inspiran seguridad en todos los tratos humanos» (White, 1903, p. 57).",
                "Evitar los límites por temor al rechazo o imponerlos con hostilidad genera resentimiento acumulado y desgaste relacional. Marshall B. Rosenberg señala que «cuando reprimimos nuestras necesidades reales o las exigimos con juicios agresivos, bloqueamos la conexión empática y alimentamos el conflicto» (Rosenberg, 2015, p. 52).",
            ),
            (
                "¿Qué hábitos de comunicación fortalecen la unidad en el hogar y la congregación? [Preventivo]",
                "«La blanda respuesta quita la ira; mas la palabra áspera hace subir el furor» (Proverbios 15:1, RV1960).",
                "Resuelve cualquier desacuerdo directamente con la persona involucrada, con voz apacible y sin murmurar.",
                "La mansedumbre en el diálogo desactiva la escalada emocional y preserva la armonía espiritual del grupo. Elena G. de White declara: «Nunca debe pronunciarse una palabra áspera en el hogar; la bondad y la paciencia transforman el ambiente familiar en un anticipo del cielo» (White, 1952, p. 14).",
                "El sarcasmo, la crítica pública y el rumor fracturan la cohesión social y destruyen la confianza colectiva. Robert D. Putnam demuestra que «la erosión de la confianza interpersonal y de las normas de reciprocidad debilita el capital social y empobrece la salud cívica y comunitaria» (Putnam, 2000, p. 288).",
            ),
            (
                "¿Qué impacto tendrá en mi entorno cultivar un interés sincero por el bienestar del prójimo? [Predictivo]",
                "«Sobrellevad los unos las cargas de los otros, y cumplid así la ley de Cristo» (Gálatas 6:2, RV1960).",
                "Acompaña de forma práctica y constante a quien atraviesa duelo, enfermedad o soledad.",
                "Compartir las cargas del prójimo refleja el carácter de Cristo, fortalece la red de apoyo mutuo y multiplica la alegría compartida. Elena G. de White expresa: «La verdadera felicidad se encuentra no en la complacencia propia, sino en el servicio abnegado por el bienestar de los demás» (White, 1905, p. 195).",
                "La indiferencia ante el dolor ajeno y el aislamiento social deterioran tanto la salud física como la estabilidad emocional. El estudio longitudinal de Harvard concluye que «la soledad crónica y la falta de vínculos cálidos resultan tan perjudiciales para la salud y la longevidad como el tabaquismo o la hipertensión» (Waldinger & Schulz, 2023, p. 14).",
            ),
            (
                "¿Cómo equilibrar el cuidado de mis propias necesidades con el servicio a los demás? [Correctivo y predictivo]",
                "«Mejores son dos que uno; porque tienen mejor paga de su trabajo» (Eclesiastés 4:9–10, RV1960).",
                "Cultiva primero tu comunión con Dios y tu descanso para servir desde la plenitud y la cooperación.",
                "El equilibrio entre el autocuidado responsable y la ayuda mutua permite sostener un ministerio alegre y duradero sin agotamiento. Elena G. de White aconseja: «Quienes trabajan para Dios deben cuidar fielmente sus propias fuerzas físicas y espirituales para ofrecer un servicio equilibrado y eficaz» (White, 1905, p. 235).",
                "Descuidar por completo las propias necesidades por complacer a todos conduce al agotamiento por compasión y a la amargura. John Bowlby observa que «solo a partir de una base interna segura y equilibrada puede el ser humano brindar cuidado estable y sano a otras personas» (Bowlby, 1988, p. 121).",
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
            "Gottman, J. M., & Silver, N. (2015). The seven principles for making marriage work (Ed. rev.). Harmony Books.",
            "Putnam, R. D. (2000). Bowling alone: The collapse and revival of American community. Simon & Schuster.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "Rosenberg, M. B. (2015). Nonviolent communication: A language of life (3.ª ed.). PuddleDancer Press.",
            "Waldinger, R., & Schulz, M. (2023). The good life: Lessons from the world's longest scientific study of happiness. Simon & Schuster.",
            "White, E. G. (1903). La educación. ACES.",
            "White, E. G. (1905). El ministerio de curación. ACES.",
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
                "Reconoce cuándo el cansancio, el orgullo o la prisa te vuelven hipersensible y elige responder con calma.",
                "Cultivar una identidad arraigada en el amor de Dios elimina la susceptibilidad enfermiza y protege la paz del corazón frente a las fricciones diarias. Elena G. de White enseña: «Quienes aman la ley de Dios tienen una fortaleza interior que no se deja perturbar fácilmente por agravios o malentendidos» (White, 1896, p. 22).",
                "Alimentar la susceptibilidad personal convierte cada desacuerdo en una herida crónica y deteriora la estabilidad afectiva. Daniel Goleman advierte que «el secuestro emocional impulsivo bloquea la corteza prefrontal, impide la empatía y destruye la armonía interpersonal» (Goleman, 1995, p. 24).",
            ),
            (
                "¿Cómo apropiarme hoy del perdón divino para vivir libre de la culpa del pasado? [Correctivo y preventivo]",
                "«Cuanto está lejos el oriente del occidente, hizo alejar de nosotros nuestras rebeliones» (Salmo 103:12, RV1960).",
                "Confiesa tus faltas con sinceridad ante Dios, acepta por fe su perdón pleno y perdónate a ti mismo con humildad.",
                "Recibir el perdón de Dios y perdonarse a uno mismo libera la conciencia, restaura la alegría y permite aprender de los errores sin autocondena. Elena G. de White declara: «Si has entregado tu vida a Cristo, no tienes por qué dudar de su perdón; sus promesas son tan firmes como el trono de Dios» (White, 1892, p. 51).",
                "Vivir atrapado en la vergüenza tóxica y el autorreproche paraliza el crecimiento personal y alimenta estados depresivos. La investigadora Kristin Neff señala que «la autocrítica implacable y la incapacidad de perdonarse a sí mismo incrementan el cortisol, la rumiación ansiosa y el desgaste emocional» (Neff, 2011, p. 64).",
            ),
            (
                "¿Por qué perdonar a quienes me han herido es indispensable para mi salud emocional y espiritual? [Preventivo]",
                "«Soportándoos unos a otros, y perdonándoos unos a otros si alguno tuviere queja contra otro. De la manera que Cristo os perdonó, así también hacedlo vosotros» (Colosenses 3:13, RV1960).",
                "Decide perdonar por gratitud a Cristo, soltando el deseo de venganza mientras mantienes límites sanos.",
                "Perdonar al prójimo rompe la cadena del resentimiento, sana los recuerdos dolorosos y abre el alma a la gracia divina. Elena G. de White afirma: «No somos perdonados porque perdonamos, sino como perdonamos; el espíritu perdonador es el canal por el cual fluye la misericordia de Dios» (White, 1900, p. 199).",
                "Retener el rencor mantiene el organismo en estado permanente de alerta y hostilidad fisiológica. Everett L. Worthington Jr. demuestra que «la falta crónica de perdón eleva la presión arterial, debilita la respuesta inmune y aumenta el riesgo de trastornos cardiovasculares y ansiedad» (Worthington, 2006, p. 47).",
            ),
            (
                "¿Qué frutos traerá vivir plenamente el presente y forjar con libertad mi futuro en Cristo? [Predictivo]",
                "«...olvidando ciertamente lo que queda atrás, y extendiéndome a lo que está delante, prosigo a la meta» (Filipenses 3:13–14, RV1960).",
                "Agradece las oportunidades de hoy y da pasos concretos con esperanza hacia tus metas en Dios.",
                "Aceptar un pasado redimido libera energía emocional para disfrutar el presente con gratitud y construir un futuro lleno de propósito. Elena G. de White expresa: «No debemos permitir que las sombras del ayer oscurezcan el sol de hoy; cada día es un nuevo comienzo en la gracia de Cristo» (White, 1905, p. 194).",
                "Anclarse en la nostalgia dolorosa del pasado o en el temor anticipado del futuro roba la vitalidad del presente. Lisa Feldman Barrett observa que «cuando el cerebro predice continuamente amenazas basadas en heridas pasadas sin actualizar su interpretación en el presente, perpetúa el sufrimiento emocional» (Barrett, 2017, p. 156).",
            ),
            (
                "¿Qué hábito diario de regulación emocional practicaré cuando enfrente estrés o tristeza? [Preventivo]",
                "«Encomienda a Jehová tu camino, y confía en él; y él hará» (Salmo 37:5, RV1960).",
                "Identifica con precisión lo que sientes, haz una pausa de respiración lenta y entrega tu carga a Dios en oración.",
                "Nombrar las emociones y entregarlas en oración transforma la angustia en serenidad y fortalece la confianza en la providencia divina. Elena G. de White aconseja: «Lleva a Dios en oración tus necesidades, tus gozos, tus tristezas, tus cuidados y tus temores; nada es demasiado grande ni demasiado pequeño para su amor» (White, 1892, p. 100).",
                "Reprimir o negar sistemáticamente las emociones difíciles acumula tensión somática y detonantes explosivos. James J. Gross concluye que «la supresión expresiva crónica incrementa la activación fisiológica del estrés, mientras que la reevaluación consciente favorece el equilibrio afectivo» (Gross, 2015, p. 12).",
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
            "White, E. G. (1892). El camino a Cristo. ACES.",
            "White, E. G. (1896). El discurso maestro de Jesucristo. ACES.",
            "White, E. G. (1900). Palabras de vida del gran Maestro. ACES.",
            "White, E. G. (1905). El ministerio de curación. ACES.",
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
                "Registra cada ingreso y gasto diario durante treinta días para detectar fugas y asignar un presupuesto escrito.",
                "Conocer con exactitud el estado financiero del hogar elimina el desperdicio, libera margen para el ahorro y trae paz familiar. Elena G. de White enseña: «Muchos no saben cómo calcular y gastar con economía; deben llevar un registro fiel de sus entradas y salidas para administrar sabiamente los bienes del Señor» (White, 1940, p. 253).",
                "Gastar sin presupuesto ni control provoca fugas invisibles de dinero y estrés crónico incluso con buenos ingresos. La especialista Elizabeth Warren advierte que «la ausencia de un presupuesto equilibrado entre necesidades, deseos y ahorro conduce a la fragilidad financiera y al endeudamiento recurrente» (Warren & Tyagi, 2005, p. 44).",
            ),
            (
                "¿Cómo fortalecer mi vínculo con Dios mediante la fidelidad en el diezmo y las ofrendas? [Preventivo]",
                "«Traed todos los diezmos al alfolí y haya alimento en mi casa; y probadme ahora en esto, dice Jehová de los ejércitos...» (Malaquías 3:10, RV1960).",
                "Aparta en primer lugar el diezmo (10 %) y una ofrenda planificada apenas recibas cualquier ingreso.",
                "Devolver fielmente el diezmo y las ofrendas reconoce a Dios como dueño de todo, vence el egoísmo y ordena todas las prioridades del hogar. Elena G. de White declara: «El sistema especial del diezmo se fundaba en un principio tan duradero como la ley de Dios; este sistema fue una bendición para los judíos, y lo será para los creyentes hasta el fin del tiempo» (White, 1940, p. 72).",
                "Retener lo que pertenece a Dios rompe el vínculo de confianza con la Providencia y fomenta la ansiedad por acumular. Estudios en economía del comportamiento muestran que «cuando las personas postergan sus compromisos éticos o de ahorro para el final del mes, los impulsos inmediatos absorben los recursos» (Thaler, 2015, p. 112).",
            ),
            (
                "¿Cómo cultivar las habilidades con las que Dios me permite generar recursos? [Preventivo]",
                "«Sino acuérdate de Jehová tu Dios, porque él te da el poder para hacer las riquezas...» (Deuteronomio 8:18, RV1960).",
                "Invierte tiempo constante en capacitar tus talentos técnicos y desempeña cada labor con excelencia y honradez.",
                "Desarrollar capacidades útiles honra a Dios, dignifica el trabajo y abre puertas estables de sustento para la familia. Elena G. de White afirma: «Dios nos ha dado facultades que debemos cultivar y mejorar; el trabajo fiel y diligente es una escuela de carácter y utilidad» (White, 1903, p. 214).",
                "Descuidar la formación continua y conformarse con la mediocridad vuelve vulnerable el ingreso familiar ante los cambios tecnológicos. El economista Amartya Sen señala que «la expansión de las capacidades humanas y el aprendizaje continuo constituyen el motor real de la libertad económica y el bienestar sostenible» (Sen, 1999, p. 18).",
            ),
            (
                "¿Qué seguridad brindará a mi familia construir un fondo de emergencia y evitar deudas de consumo? [Predictivo]",
                "«El rico se enseñorea de los pobres, y el que toma prestado es siervo del que presta» (Proverbios 22:7, RV1960).",
                "Ahorra mensualmente hasta acumular un fondo de emergencia equivalente a 3 a 6 meses de gastos básicos y evita compras a crédito por consumo.",
                "Contar con reservas líquidas y vivir libre de deudas de consumo protege la tranquilidad del hogar ante imprevistos médicos o laborales. Elena G. de White aconseja: «Debemos evitar las deudas como se evita la lepra; economizad algo cada semana para estar preparados ante tiempos de necesidad» (White, 1940, p. 257).",
                "Depender del crédito de consumo compromete ingresos futuros y genera angustia constante ante cualquier crisis. Morgan Housel observa que «el ahorro sin un fin específico es el único escudo contra las sorpresas inevitables de la vida, y la deuda excesiva convierte cualquier imprevisto en una catástrofe» (Housel, 2020, p. 98).",
            ),
            (
                "¿Cómo practicar la generosidad sabia hacia los necesitados de mi entorno? [Correctivo y predictivo]",
                "«Cada uno dé como propuso en su corazón: no con tristeza, ni por necesidad, porque Dios ama al dador alegre» (2 Corintios 9:7, RV1960).",
                "Destina un rubro fijo de tu presupuesto mensual para auxiliar con criterio y discreción a personas en necesidad.",
                "La generosidad planificada y alegre libera el corazón de la avaricia, alivia el sufrimiento ajeno y multiplica la gratitud. Elena G. de White expresa: «La benevolencia constante es el remedio ordenado por Dios contra el egoísmo corrosivo del corazón humano» (White, 1940, p. 19).",
                "Aferrarse egoístamente a los bienes endurece el carácter y priva de la satisfacción profunda de servir. Investigaciones sobre bienestar económico confirman que «gastar recursos de forma prosocial en beneficio de otros produce niveles significativamente mayores de felicidad duradera que el consumo personal» (Dunn et al., 2008, p. 1687).",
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
            "Dunn, E. W., Aknin, L. B., & Norton, M. I. (2008). Spending money on others promotes happiness. Science, 319(5870), 1687–1688.",
            "Housel, M. (2020). The psychology of money: Timeless lessons on wealth, greed, and happiness. Harriman House.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "Sen, A. (1999). Development as freedom. Alfred A. Knopf.",
            "Thaler, R. H. (2015). Misbehaving: The making of behavioral economics. W. W. Norton.",
            "Warren, E., & Tyagi, A. W. (2005). All your worth: The ultimate lifetime money plan. Free Press.",
            "White, E. G. (1903). La educación. ACES.",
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
                "Separa la contabilidad personal de la empresarial y establece indicadores escritos de calidad y flujo de efectivo.",
                "La diligencia administrativa y el orden contable permiten tomar decisiones estratégicas acertadas y multiplicar los talentos confiados por Dios. Elena G. de White enseña: «La exactitud y el orden en los negocios son tan esenciales para el éxito como la diligencia; Dios se agrada cuando sus siervos administran con método» (White, 1940, p. 254).",
                "Mezclar las finanzas del hogar con las de la empresa o improvisar sin métricas conduce a crisis de liquidez y quiebras prematuras. Peter F. Drucker advierte que «la mayoría de las empresas que fracasan no caen por falta de esfuerzo, sino por carecer de disciplina administrativa, control de flujo y claridad estratégica» (Drucker, 1967, p. 84).",
            ),
            (
                "¿Cómo diversificar mis fuentes de ingreso y proteger mis inversiones con prudencia? [Preventivo]",
                "«Echa tu pan sobre las aguas; porque después de muchos días lo hallarás. Reparte a siete, y aun a ocho...» (Eclesiastés 11:1–2, RV1960).",
                "Evita apostar todo tu capital a un solo proyecto riesgoso y diversifica en activos productivos con margen de seguridad.",
                "La diversificación prudente y el estudio serio protegen el patrimonio familiar frente a fluctuaciones del mercado y aseguran estabilidad misionera. Elena G. de White aconseja: «No debemos arriesgar los medios del Señor en empresas especulativas e inciertas, sino invertir con sabiduría y cautela» (White, 1940, p. 241).",
                "Concentrar todo el capital en especulaciones rápidas o promesas de ganancia fácil expone a pérdidas devastadoras. Benjamin Graham señala que «una operación de inversión es aquella que, tras un análisis exhaustivo, promete seguridad del principal y un rendimiento adecuado; todo lo demás es especulación» (Graham, 2006, p. 18).",
            ),
            (
                "¿Qué principios éticos deben regir cada contrato, precio y relación laboral en mi empresa? [Preventivo]",
                "«El peso falso es abominación a Jehová; mas la pesa cabal le agrada» (Proverbios 11:1, RV1960).",
                "Garantiza calidad honesta, sueldos justos y puntuales, precios equitativos y cumplimiento íntegro de tus compromisos.",
                "La rectitud comercial honra el nombre de Cristo, genera lealtad duradera en clientes y colaboradores y edifica una reputación sólida. Elena G. de White declara: «La estricta honradez debe regir toda transacción comercial; un cristiano preferirá sufrir pérdida antes que obtener ganancia mediante el engaño» (White, 1952, p. 355).",
                "La competencia desleal, el incumplimiento de contratos o el trato injusto al trabajador destruyen la confianza y la viabilidad empresarial. Michael E. Porter demuestra que «las empresas que buscan beneficios a costa de perjudicar a empleados o clientes erosionan su propia legitimidad y pierden sostenibilidad a largo plazo» (Porter & Kramer, 2011, p. 65).",
            ),
            (
                "¿Qué alcance misionero tendrá expandir mi negocio con una meta explícita de servicio y evangelismo? [Predictivo]",
                "«Y su señor le dijo: Bien, buen siervo y fiel; sobre poco has sido fiel, sobre mucho te pondré...» (Mateo 25:21, RV1960).",
                "Asigna un porcentaje planificado de las utilidades netas de tu empresa para sostener proyectos misioneros y sociales.",
                "Consagrar el crecimiento empresarial al avance del evangelio convierte cada logro económico en una bendición eterna. Elena G. de White expresa: «Dios prosigue confiando capital a sus mayordomos fieles para que, mediante empresas bien dirigidas, sostengan la predicación de la verdad en todo el mundo» (White, 1940, p. 138).",
                "Acumular capital empresarial sin un propósito superior de servicio alimenta la ambición vacía y el desgaste moral. Muhammad Yunus observa que «cuando la actividad empresarial se orienta exclusivamente a maximizar el lucro egoísta sin resolver necesidades humanas reales, pierde su función social» (Yunus, 2007, p. 21).",
            ),
            (
                "¿Cómo formar a otros para delegar y multiplicar el impacto de mi proyecto sin descuidar a mi familia? [Correctivo y predictivo]",
                "«Lo que has oído de mí ante muchos testigos, esto encarga a hombres fieles que sean idóneos para enseñar también a otros» (2 Timoteo 2:2, RV1960).",
                "Documenta tus procesos clave, capacita líderes íntegros y respeta el descanso sabático en toda operación.",
                "Formar colaboradores y delegar con claridad multiplica la capacidad de servicio de la empresa mientras protege tu salud y tu hogar. Elena G. de White enseña: «Es un grave error que un líder intente llevar todas las cargas solo; debe instruir a otros para que compartan la responsabilidad y desarrollen sus talentos» (White, 1948, p. 342).",
                "Centralizar todas las decisiones en una sola persona limita el crecimiento de la organización y provoca el colapso físico del fundador. Estudios sobre liderazgo organizacional confirman que «la incapacidad de delegar y desarrollar sucesores constituye el principal cuello de botella que estanca el crecimiento de las empresas» (Collins, 2001, p. 45).",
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
            "Collins, J. (2001). Good to great: Why some companies make the leap... and others don't. HarperBusiness.",
            "Drucker, P. F. (1967). The effective executive. Harper & Row.",
            "Graham, B. (2006). The intelligent investor (Ed. rev.). HarperBusiness.",
            "Porter, M. E., & Kramer, M. R. (2011). Creating shared value. Harvard Business Review, 89(1/2), 62–77.",
            "Reina-Valera 1960. (1960). Santa Biblia: Antiguo y Nuevo Testamento. Sociedades Bíblicas Unidas.",
            "White, E. G. (1940). Consejos sobre mayordomía cristiana. ACES.",
            "White, E. G. (1948). Testimonios para la iglesia (Tomo 4). ACES.",
            "White, E. G. (1952). El hogar cristiano. ACES.",
            "Yunus, M. (2007). Creating a world without poverty: Social business and the future of capitalism. PublicAffairs.",
        ],
    },
}

class LibroPDF(FPDF):
    def __init__(self, mostrar_encabezado: bool = True):
        super().__init__(orientation="P", unit="mm", format="Letter")
        self.mostrar_encabezado = mostrar_encabezado

    def header(self):
        if not self.mostrar_encabezado:
            return
        self.set_y(12.7)
        self.set_font("Times", "", 11)
        self.set_text_color(40, 40, 40)
        self.cell(0, 6, f"{self.page_no()}", align="R")
        self.set_y(25.4)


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


def escribir_referencia_apa7(pdf: FPDF, ref: str):
    sangria_mm = 12.7
    ancho_util = pdf.epw
    palabras = limpiar_texto_pdf(ref).split(" ")
    lineas = []
    linea_actual = ""

    for palabra in palabras:
        limite = ancho_util if len(lineas) == 0 else (ancho_util - sangria_mm)
        prueba = f"{linea_actual} {palabra}".strip()
        if pdf.get_string_width(prueba) <= limite:
            linea_actual = prueba
        else:
            lineas.append(linea_actual)
            linea_actual = palabra
    if linea_actual:
        lineas.append(linea_actual)

    for i, l in enumerate(lineas):
        pdf.set_x(pdf.l_margin if i == 0 else pdf.l_margin + sangria_mm)
        pdf.cell(0, 6.2, l, align="L", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1.2)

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

    for idx, (preg, cita, orientacion, principio_ben, consecuencias_ign) in enumerate(datos["preguntas"], start=1):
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
        pdf.set_text_color(30, 30, 30)
        bloque_texto(f"- Orientación práctica: {orientacion}", h=4.6, align="J")
        bloque_texto(f"- El principio bíblico y sus beneficios: {principio_ben}", h=4.6, align="J")
        bloque_texto(f"- Posibles consecuencias de ignorar el principio bíblico: {consecuencias_ign}", h=4.6, align="J")
        pdf.ln(2.5)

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
        bloque_texto(
            "Puntaje obtenido: ____ / 50 | Promedio: ____ / 5.0 (10-20 Urgente | 21-32 Formación | 33-42 Firme | 43-50 Madura)",
            h=5.2,
            align="L",
        )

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
    pdf = LibroPDF(mostrar_encabezado=True)
    pdf.set_margins(32.0, 25.4, 25.4)  # Izquierdo 32 mm (engargolado), Superior 25.4 mm, Derecho 25.4 mm
    pdf.set_auto_page_break(auto=True, margin=25.4)

    pdf.add_page()
    escribir_contenido_leccion(pdf, dim, contestada=True)
    return bytes(pdf.output())

def _renderizar_libro_pasada(contestadas: bool, mapa_paginas: dict[str, int]) -> tuple[bytes, dict[str, int]]:
    pdf = LibroPDF(mostrar_encabezado=True)
    pdf.set_margins(32.0, 25.4, 25.4)  # Izquierdo 32 mm (engargolado), Superior 25.4 mm, Derecho 25.4 mm
    pdf.set_auto_page_break(auto=True, margin=25.4)


    # Página 1: Portada (con espacio izquierdo de 24 mm para engargolado)
    pdf.add_page()
    pdf.set_draw_color(15, 41, 66)
    pdf.set_line_width(1.2)
    pdf.rect(24.0, 14.0, 177.9, 251.4)
    pdf.set_draw_color(180, 142, 62)
    pdf.set_line_width(0.5)
    pdf.rect(27.0, 17.0, 171.9, 245.4)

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

    # Página 2: Índice temático con números de página (incluye Referencias APA 7)
    pdf.add_page()
    pdf.set_font("Times", "B", 16)
    pdf.set_text_color(15, 41, 66)
    pdf.cell(pdf.epw, 10, limpiar_texto_pdf("ÍNDICE TEMÁTICO POR DIMENSIONES"), align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.set_draw_color(15, 41, 66)
    pdf.line(pdf.l_margin, pdf.get_y(), pdf.w - pdf.r_margin, pdf.get_y())
    pdf.ln(6)

    ancho_col_izq = pdf.epw - 25.0
    pdf.set_font("Times", "B", 10.5)
    pdf.cell(ancho_col_izq, 7, limpiar_texto_pdf("Dimensión y temática"), border="B")
    pdf.cell(25.0, 7, limpiar_texto_pdf("Página"), border="B", align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    for dim, info in LECCIONES.items():
        pag_num = mapa_paginas.get(dim, 0)
        pdf.set_x(pdf.l_margin)
        pdf.set_font("Times", "B", 10.5)
        pdf.set_text_color(15, 41, 66)
        pdf.cell(ancho_col_izq, 6, limpiar_texto_pdf(dim))
        pdf.cell(25.0, 6, f"p. {pag_num}", align="R", new_x="LMARGIN", new_y="NEXT")

        pdf.set_x(pdf.l_margin)
        pdf.set_font("Times", "I", 9.5)
        pdf.set_text_color(70, 70, 70)
        pdf.multi_cell(ancho_col_izq, 4.8, limpiar_texto_pdf(info["subtitulo"]), align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2.5)

    # Entrada de Referencias en el índice
    pag_refs = mapa_paginas.get("Referencias", 0)
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Times", "B", 10.5)
    pdf.set_text_color(15, 41, 66)
    pdf.cell(ancho_col_izq, 6, limpiar_texto_pdf("Referencias"))
    pdf.cell(25.0, 6, f"p. {pag_refs}", align="R", new_x="LMARGIN", new_y="NEXT")

    # Páginas de las 8 lecciones
    paginas_reales: dict[str, int] = {}
    for dim in LECCIONES:
        pdf.add_page()
        paginas_reales[dim] = pdf.page_no()
        escribir_contenido_leccion(pdf, dim, contestada=contestadas)

    # Sección final consolidada: Referencias (APA 7 con sangría francesa)
    pdf.add_page()
    paginas_reales["Referencias"] = pdf.page_no()
    pdf.set_font("Times", "B", 13)
    pdf.set_text_color(15, 41, 66)
    pdf.cell(pdf.epw, 8, "Referencias", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    todas_refs = sorted(
        {ref for info in LECCIONES.values() for ref in info["bibliografia"]},
        key=lambda x: x.lower(),
    )
    pdf.set_font("Times", "", 11)
    pdf.set_text_color(20, 20, 20)
    for ref in todas_refs:
        escribir_referencia_apa7(pdf, ref)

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
    for idx, (preg, cita, orientacion, principio_ben, consecuencias_ign) in enumerate(datos["preguntas"], start=1):
        st.markdown(f"**{idx}. {preg}**")
        st.text_area(
            f"Respuesta {idx}:",
            key=f"resp_{dimension}_{idx}",
            placeholder="Escribe aquí tu respuesta reflexiva...",
            height=80,
        )
        st.markdown(f"> *Cita bíblica:* {cita}")
        st.markdown(f"- **Orientación práctica:** {orientacion}")
        st.markdown(f"- **El principio bíblico y sus beneficios:** {principio_ben}")
        st.markdown(f"- **Posibles consecuencias de ignorar el principio bíblico:** {consecuencias_ign}")
        st.markdown("")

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

    pdf_leccion_bytes = generar_leccion_pdf(dimension) if leccion_completa else b""
    st.download_button(
        "⬇️ Descargar Lección Contestada (PDF)",
        data=pdf_leccion_bytes,
        file_name=f"{dimension[:14].replace(' ', '_').replace('.', '')}_contestada.pdf",
        mime="application/pdf",
        disabled=not leccion_completa,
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
