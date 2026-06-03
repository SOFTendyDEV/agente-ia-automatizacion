import os
import random


def leer_archivo(ruta):
    """Lee el contenido de un archivo de texto."""
    try:
        with open(ruta, 'r', encoding='utf-8') as archivo:
            return archivo.read()
    except FileNotFoundError:
        print(f"Error: No se encontro el archivo '{ruta}'")
        return None


def escribir_archivo(ruta, contenido):
    """Guarda el contenido en un archivo de texto."""
    with open(ruta, 'w', encoding='utf-8') as archivo:
        archivo.write(contenido)
    print(f"Resultado guardado en: {ruta}")


def simular_procesamiento_ia(instruccion, contenido):
    """
    Simula el procesamiento de IA para demostracion.
    En produccion, esto se conectaria a una API real.
    """
    oraciones = contenido.replace('\n', ' ').split('. ')
    
    if "resume" in instruccion.lower() or "resumen" in instruccion.lower():
        resumen = '. '.join(oraciones[:3]) + '.'
        return f"[RESUMEN GENERADO POR IA]\n\n{resumen}\n\nInstruccion aplicada: {instruccion}"
    
    elif "punto" in instruccion.lower() or "bullet" in instruccion.lower():
        puntos = [f"- {o.strip()}" for o in oraciones[:5] if o.strip()]
        return f"[PUNTOS CLAVE]\n\n" + "\n".join(puntos) + f"\n\nInstruccion aplicada: {instruccion}"
    
    elif "traduce" in instruccion.lower() or "translate" in instruccion.lower():
        return f"[TRADUCCION SIMULADA]\n\nEste es un simulacro de traduccion del texto original.\n\nTexto original ({len(contenido)} caracteres):\n{contenido[:200]}...\n\nInstruccion: {instruccion}\n\nNOTA: Para traduccion real, conecta la API de Google Translate o DeepL."
    
    else:
        palabras_clave = random.sample(contenido.split(), min(10, len(contenido.split())))
        return f"[PROCESAMIENTO DE IA]\n\nInstruccion: {instruccion}\n\nAnalisis del texto ({len(contenido)} caracteres, {len(oraciones)} oraciones):\n\nPalabras clave detectadas: {', '.join(palabras_clave)}\n\n--- PROCESAMIENTO COMPLETADO ---"


def main():
    """Funcion principal del agente."""
    print("=" * 50)
    print("AGENTE DE IA PARA AUTOMATIZACION - MODO DEMO")
    print("=" * 50)
    print("\nEste es un agente de demostracion que simula procesamiento de IA.")
    print("Funciona 100% offline para pruebas y desarrollo.")
    
    # Crear archivo de ejemplo si no existe
    if not os.path.exists('entrada.txt'):
        print("\nCreando archivo de ejemplo 'entrada.txt'...")
        texto_ejemplo = (
            "La inteligencia artificial (IA) es una rama de la informatica "
            "que se enfoca en crear sistemas capaces de realizar tareas que "
            "normalmente requieren inteligencia humana. Estas tareas incluyen "
            "el reconocimiento de voz, la toma de decisiones, la traduccion de "
            "idiomas y el reconocimiento visual.\n\n"
            "La IA se divide en dos categorias principales: la IA debil, disenada "
            "para tareas especificas como asistentes virtuales, y la IA fuerte, "
            "que teoricamente podria realizar cualquier tarea intelectual que "
            "un humano pueda hacer.\n\n"
            "El aprendizaje automatico (machine learning) es un subconjunto de la IA "
            "que permite a las computadoras aprender de datos sin ser programadas "
            "explicitamente para cada tarea."
        )
        escribir_archivo('entrada.txt', texto_ejemplo)
        print("\nArchivo 'entrada.txt' creado con contenido de ejemplo.")
        print("Vuelve a ejecutar el script para procesarlo.")
        return
    
    print(f"\nArchivo 'entrada.txt' encontrado.")
    
    print("\nTipos de instruccion disponibles:")
    print("  - 'Resume este texto'")
    print("  - 'Puntos clave'")
    print("  - 'Traduce al ingles'")
    print("  - O cualquier otra instruccion")
    
    instruccion = input("\nInstruccion para la IA: ").strip()
    if not instruccion:
        instruccion = "Resume este texto"
    
    ruta_salida = input("Ruta del archivo de salida (ej: salida.txt): ").strip()
    if not ruta_salida:
        ruta_salida = 'salida.txt'
    
    contenido = leer_archivo('entrada.txt')
    if contenido is None:
        return
    
    print(f"\nArchivo leido: {len(contenido)} caracteres")
    print("Procesando con IA...")
    
    resultado = simular_procesamiento_ia(instruccion, contenido)
    
    escribir_archivo(ruta_salida, resultado)
    
    print("\nVista previa del resultado:")
    print("-" * 50)
    print(resultado[:500] + "..." if len(resultado) > 500 else resultado)
    
    print("\n" + "=" * 50)
    print("Para usar IA real, integra la API de OpenAI, HuggingFace o similar.")
    print("=" * 50)


if __name__ == "__main__":
    main()