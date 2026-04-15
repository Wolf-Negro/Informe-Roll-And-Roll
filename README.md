# Roll And Roll Performance Dashboard

Monitoreo estratégico de inversión y conversión impulsado por **IGNITE Agency**.

## Configuración Local

1.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configurar variables de entorno:**
    Copia el archivo `.env.example` a `.env` y completa tus credenciales:
    ```bash
    cp .env.example .env
    ```
    - `META_ACCESS_TOKEN`: Token de acceso de Meta Graph API.
    - `META_AD_ACCOUNT_ID`: ID de la cuenta publicitaria.
    - `MOCK_MODE`: `true` para usar datos simulados, `false` para API real.

3.  **Ejecutar la aplicación:**
    ```bash
    python app.py
    ```
    La aplicación estará disponible en `http://localhost:5000`.

## Despliegue en Vercel

1.  Sube este repositorio a **GitHub**.
2.  Importa el proyecto en **Vercel**.
3.  Configura las **Environment Variables** en el panel de Vercel con los mismos nombres que en el `.env`.
4.  Haz clic en **Deploy**.

## Estructura del Proyecto

- `app.py`: Servidor Flask y manejo de rutas.
- `services/`: Lógica de integración con APIs externas.
- `static/`: Archivos CSS, JS e imágenes del dashboard.
- `templates/`: Plantillas HTML.
- `api/index.py`: Adaptador para Vercel Serverless Functions.
- `vercel.json`: Configuración de despliegue para Vercel.
