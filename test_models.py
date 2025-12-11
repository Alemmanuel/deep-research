"""Script para verificar qué modelos de Gemini están disponibles"""
import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("ERROR: GEMINI_API_KEY no esta definida en .env")
    exit(1)

genai.configure(api_key=api_key)

print("Listando TODOS los modelos disponibles:\n")

available_model_names = []
try:
    models = list(genai.list_models())
    print(f"Total de modelos encontrados: {len(models)}\n")
    
    for m in models:
        model_info = {}
        if hasattr(m, 'name'):
            model_info['name'] = m.name
        if hasattr(m, 'display_name'):
            model_info['display_name'] = m.display_name
        if hasattr(m, 'supported_generation_methods'):
            model_info['methods'] = m.supported_generation_methods
        
        # Mostrar información del modelo
        if hasattr(m, 'name'):
            model_name = m.name
            display_name = model_name.split('/')[-1] if '/' in model_name else model_name
            print(f"  [MODELO] {display_name}")
            print(f"     Nombre completo: {model_name}")
            
            if hasattr(m, 'display_name'):
                print(f"     Display: {m.display_name}")
            
            if hasattr(m, 'supported_generation_methods'):
                print(f"     Metodos: {m.supported_generation_methods}")
                if 'generateContent' in m.supported_generation_methods:
                    available_model_names.append(display_name)
                    print(f"     [OK] Soporta generateContent")
            print()
except Exception as e:
    print(f"ERROR al listar modelos: {e}")
    import traceback
    traceback.print_exc()

print(f"\nModelos que soportan generateContent: {available_model_names}\n")

print("Probando modelos disponibles:\n")

# Probar primero los modelos que encontramos
test_models = available_model_names[:5] if available_model_names else []

# Agregar también algunos nombres comunes por si acaso
test_models.extend([
    'gemini-1.5-flash',
    'gemini-1.5-flash-latest',
    'gemini-1.5-pro-latest',
    'gemini-1.5-pro',
    'gemini-pro',
])

# Eliminar duplicados
test_models = list(dict.fromkeys(test_models))

working_models = []
for model_name in test_models:
    try:
        print(f"Probando: {model_name}...", end=" ")
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(
            "Hola", 
            generation_config={"max_output_tokens": 5}
        )
        print(f"✅ FUNCIONA")
        working_models.append(model_name)
    except Exception as e:
        error_msg = str(e)
        if "404" in error_msg:
            print(f"❌ No encontrado")
        else:
            print(f"❌ Error: {error_msg[:60]}")

print(f"\n🎯 Modelos que funcionan: {working_models}")
if working_models:
    print(f"\n💡 Usa este modelo en tu código: {working_models[0]}")
else:
    print("\n⚠️  No se encontraron modelos funcionales. Verifica tu API key y permisos.")

