from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import re

class ActionRespuestaInteligente(Action):
    
    def name(self) -> Text:
        return "action_respuesta_inteligente"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        pregunta = tracker.latest_message.get('text', '').lower()
        
        # Normalizar la pregunta (quitar tildes y corregir errores comunes)
        pregunta = pregunta.replace('á', 'a').replace('é', 'e').replace('í', 'i')
        pregunta = pregunta.replace('ó', 'o').replace('ú', 'u').replace('ñ', 'n')
        
        # Base de conocimiento con detección flexible
        respuesta = None
        
        # MATRÍCULA (detecta: matricula, matriclo, matriculo, matrikula, etc)
        if re.search(r'matr[aeiou]c[uloi]+', pregunta):
            respuesta = """📋 **Información sobre Matrícula**

✅ **Requisitos:**
- No tener deudas con la universidad
- Tener tu usuario y contraseña del sistema
- Estar dentro del periodo de matrícula

✅ **Proceso:**
1. Ingresa al sistema de matrícula en línea
2. Selecciona tus cursos según tu plan de estudios
3. Confirma tu matrícula

📅 **Fechas:** Consulta el calendario académico
📧 **Contacto:** epis@unajma.edu.pe"""
        
        # HORARIOS (detecta: horario, orario, horaio, orarios, etc)
        elif re.search(r'h?or[aei]r[ioea]+', pregunta):
            respuesta = """🕐 **Horarios de Clase**

Puedes consultar tus horarios en:
- Sistema académico en línea (SGA)
- Tablero de anuncios de la EPIS
- Grupos oficiales de tu ciclo

Los horarios se publican al inicio de cada semestre.

📧 Dudas: epis@unajma.edu.pe"""
        
        # TITULACIÓN (detecta: titulo, titulaion, titulacion, graduarme, etc)
        elif re.search(r't[ií]tul|gradu', pregunta):
            respuesta = """🎓 **Requisitos para Titulación**

✅ **Debes cumplir:**
- Haber aprobado TODOS los cursos de tu plan de estudios
- No tener deudas con la universidad
- Presentar trabajo de investigación o tesis
- Aprobar la sustentación
- Pago de derechos de titulación

✅ **Modalidades disponibles:**
- Tesis
- Trabajo de suficiencia profesional
- Examen de suficiencia

⏱️ **Tiempo estimado:** 6 meses a 1 año

📧 **Más información:** Secretaría Académica EPIS"""
        
        # CONTACTOS (detecta: contacto, telefono, email, correo, etc)
        elif re.search(r'contact|tel[eé]fon|email|correo|ubicaci[oó]n|direcci[oó]n', pregunta):
            respuesta = """📞 **Contactos EPIS - UNAJMA**

📧 **Email:** epis@unajma.edu.pe
📱 **Teléfono:** [Insertar número]
🏢 **Ubicación:** [Insertar dirección]

🕐 **Horario de atención:**
Lunes a Viernes: 8:00 AM - 4:00 PM

🌐 **Web:** www.unajma.edu.pe"""
        
        # TRÁMITES (detecta: tramite, documento, certificado, etc)
        elif re.search(r'tr[aá]mit|document|certific|constan', pregunta):
            respuesta = """📝 **Trámites Administrativos**

Para solicitar documentos o hacer trámites:

1. Acércate a Mesa de Partes o Secretaría Académica
2. Presenta tu solicitud con los requisitos
3. Espera el tiempo de proceso indicado

**Documentos comunes:**
- Certificados de estudios
- Constancias de matrícula
- Constancias de egresado
- Sílabos

📧 Consultas: epis@unajma.edu.pe"""
        
        # SILABO (detecta: silabo, syllabus, programa, curso, etc)
        elif re.search(r's[ií]lab|syllab|program.*curso', pregunta):
            respuesta = """📚 **Sílabos de Cursos**

Los sílabos están disponibles:
- Al inicio del semestre con cada docente
- En el aula virtual si el curso lo tiene
- Solicitándolo en Secretaría Académica

Los sílabos incluyen:
✓ Contenido del curso
✓ Metodología de enseñanza
✓ Sistema de evaluación
✓ Bibliografía

📧 Consultas: epis@unajma.edu.pe"""
        
        # Si no reconoce nada, dar opciones
        else:
            respuesta = """🤔 Entiendo que tienes una consulta, pero necesito más claridad.

¿Tu pregunta es sobre alguno de estos temas?

📋 **Matrícula** - Proceso de inscripción a cursos
🕐 **Horarios** - Ver tus horarios de clase
🎓 **Titulación** - Cómo obtener tu título profesional
📞 **Contactos** - Teléfonos y emails de la EPIS
📝 **Trámites** - Certificados y documentos

Por favor, reformula tu pregunta o elige una opción."""
        
        dispatcher.utter_message(text=respuesta)
        return []


class ActionSaludoInteligente(Action):
    
    def name(self) -> Text:
        return "action_saludo_inteligente"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        import datetime
        
        hora = datetime.datetime.now().hour
        
        if 5 <= hora < 12:
            momento = "¡Buenos días!"
        elif 12 <= hora < 19:
            momento = "¡Buenas tardes!"
        else:
            momento = "¡Buenas noches!"
        
        mensaje = f"""{momento} 👋

Soy **Sumabot**, tu asistente virtual de la Escuela Profesional de Ingeniería de Sistemas de la UNAJMA.

Estoy aquí para ayudarte con:
📋 Matrícula
🕐 Horarios
🎓 Titulación
📞 Contactos
📝 Trámites

¿En qué puedo ayudarte hoy?"""
        
        dispatcher.utter_message(text=mensaje)
        return []