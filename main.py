from dotenv import load_dotenv
load_dotenv()

from src.agent import DeepResearchAgent

def main():
    print("\n" + "="*70)
    print("🔬 DEEP RESEARCH SYSTEM - Gemini 1.5 Pro con Grounding")
    print("="*70)
    print("\nEste sistema realiza investigación profunda con metodología de 5 etapas:")
    print("  1. Análisis - Interpreta la intención")
    print("  2. Planificación - Desglosa en sub-tareas")
    print("  3. Ejecución - Búsquedas con grounding")
    print("  4. Razonamiento - Evalúa y profundiza")
    print("  5. Síntesis - Genera respuesta final")
    print("\nEl agente puede hacerte preguntas para clarificar tu consulta.")
    print("El proceso puede tomar varios minutos - el agente se toma su tiempo para pensar.\n")
    print("="*70 + "\n")
    
    try:
        agent = DeepResearchAgent()
    except Exception as e:
        print(f"❌ Error al inicializar el agente: {e}")
        print("\nAsegúrate de tener GEMINI_API_KEY en tu archivo .env")
        return
    
    print("✅ Agente inicializado correctamente\n")
    print("Escribe 'salir' para terminar.\n")
    
    while True:
        try:
            query = input("📝 Tu consulta: ").strip()
            
            if not query:
                continue
                
            if query.lower() == "salir":
                print("\n👋 Cerrando Deep Research. Hasta luego.\n")
                break
            
            print("\n" + "="*70)
            print("⏳ Procesando... (esto puede tomar varios minutos)")
            print("="*70 + "\n")
            
            result = agent.research(query)
            
            # Limpiar pantalla y mostrar UNA SOLA respuesta final
            print("\033[2J\033[H", end="")
            
            print("\n" + "="*70)
            print("📊 RESULTADO FINAL DEL DEEP RESEARCH")
            print("="*70)
            
            # Mostrar GAIA y tiempo real
            print(f"\n🎯 GAIA Score: {result['gaia_score']}%")
            time_str = result.get('time_formatted', f"{result['time_elapsed']:.1f}s")
            print(f"⏱️  Tiempo total: {time_str}\n")
            
            print("="*70)
            print("📝 RESPUESTA")
            print("="*70)
            print("\n" + result['answer'] + "\n")
            
            if result.get('links'):
                print("="*70)
                print("🔗 REFERENCIAS")
                print("="*70)
                for i, link in enumerate(result['links'], 1):
                    print(f"{i}. {link}")
                print()
            
            print("="*70 + "\n")
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Proceso interrumpido por el usuario.")
            break
        except Exception as e:
            print(f"\n❌ Error durante la investigación: {e}\n")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    main()
