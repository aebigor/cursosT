"""Configuración de personas y sus certificados.

Cada certificado puede ser completamente diferente. No es necesario registrarlo
antes en ningún catálogo: basta con escribir los datos aquí.

Campos editables por certificado:
- programa
- nivel
- fecha_inicio
- fecha_fin
- organizacion
- sede

El número de documento se configura en la persona porque identifica al usuario.
"""

PERSONAS = [
    {
        "tipo_documento": "CC",
        "numero_documento": "79857364",
        "nombre_completo": "BOYANO BOYANO JOHN FREDY",
        "certificados": [
            {
                "tipo": "Espacios confinados",
                "programa": "ESPACIOS CONFINADOS 40 HORAS TEORICAS",
                "nivel": "BÁSICO",
                "fecha_inicio": "12/07/2025",
                "fecha_fin": "15/07/2025",
                "organizacion": "AGERIS S.A.S.",
                "sede": "AGERIS SEDE PRINCIPAL",
            },
            {
                "tipo": "Primeros auxilios",
                "programa": "PRIMEROS AUXILIOS 15 HORAS ",
                "nivel": "BÁSICO",
                "fecha_inicio": "20/07/2025",
                "fecha_fin": "25/07/2025",
                "organizacion": "CENTROS DE FORMACIÓN EN EMPRESA",
                "sede": "SEDE DE FORMACIÓN PRINCIPAL",
                "categoria": "formacion empresa",
            },
            {
                # Ejemplo de curso completamente nuevo: NO existe en el catálogo.
                "tipo": "Seguridad y salud en el trabajo",
                "programa": "SEGURIDAD Y SALUD EN EL TRABAJO 50 HORAS ",
                "nivel": "REENTRENAMIENTO SECTORIAL 4272",
                "fecha_inicio": "23/04/2026",
                "fecha_fin": "23/04/2026",
                "organizacion": "CERTITAR",
                "sede": "CERTITAR S.A.S.",
            },
        ],
    },

    {
        "tipo_documento": "CC",
        "numero_documento": "987654321",
        "nombre_completo": "María Fernanda López",
        "certificados": [
            {
                "tipo": "espacios_confinados",
                "programa": "Curso en Espacios Confinados",
                "nivel": "ENTRANTE EN ESPACIOS CONFINADOS",
                "fecha_inicio": "10/08/2025",
                "fecha_fin": "12/08/2025",
                "organizacion": "RIESGO CERO-TRABAJOS DE ALTO RIESGO",
                "sede": "RIESGO CERO SEDE PRINCIPAL",
            },
        ],
    },
]
