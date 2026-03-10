# LlamaTest

Aplicación de consola para interactuar con modelos de IA local mediante Ollama directamente desde la terminal.

## ¿Qué hace?

Permite enviar mensajes y recibir respuestas de modelos de lenguaje que se ejecutan localmente, sin necesidad de conexión a internet ni servicios externos.

## Tecnologías

- **Python**
- **Ollama** — ejecución de modelos de IA en local

## Requisitos

- Python 3.x
- [Ollama](https://ollama.com/) instalado y en ejecución con el modelo gemma3:4b descargado (`ollama pull gemma3:4b`)

## Instalación

```bash
git clone https://github.com/Alowster/LlamaTest.git
cd LlamaTest
```

## Uso

```bash
python main.py
```

Escribe tu mensaje en la consola y el modelo responderá en tiempo real.

## Autor

[Alowster](https://github.com/Alowster)
