import os

from ollama import (chat)

llm = 'gemma3:4b'
rl = 'user'
instructions = {
    'role': 'system',
    'language': 'es',
    'content': 'Si el contexto del texto que recibes es una duda, responde "1"; si es una orden responde "2";si no sabes que es responde "3"'
}

historial= [instructions]

def main():
    print('\n\nTu pregunta (o escribe "exit"): ')
    print('1.duda 2. orden 3. otro')
    txt = input()

    if txt.lower() == 'exit':
        os.system('taskkill /f /im ollama.exe >nul 2>&1')
        return

    historial.append({'role': rl, 'content': txt})

    stream = chat(
        model= llm,
        messages=historial,
        stream=True,
        # keep_alive= 0
        options= {
            # 'num_ctx': 2048,
            'temperature': 0.0,
            # 'repeat_penalty': 1.2,
        }
    )
    respuesta_completa = ""

    for chunk in stream:
        contenido = chunk['message']['content']
        print(contenido, end='', flush=True)
        respuesta_completa += contenido

    historial.append({'role': 'assistant', 'content': respuesta_completa})

    main()

if __name__ == '__main__':
    main()