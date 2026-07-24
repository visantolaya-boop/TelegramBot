# Bot de Telegram — Carrusel para TikTok

Bot que arma un carrusel de 2 imágenes (una de `stock/parte1`, otra de `stock/parte2`)
con un texto fijo como caption, listo para que lo subas manualmente a TikTok.

## 1. Instalación

```bash
pip install -r requirements.txt
```

## 2. Configuración

1. Crea un bot con [@BotFather](https://t.me/BotFather) en Telegram y copia el token.
2. Define la variable de entorno con tu token:

   ```bash
   export TELEGRAM_BOT_TOKEN="tu_token_aqui"
   ```

   O edítalo directamente en `config.py`.

3. Abre `config.py` y cambia `TEXTO_FIJO` por el texto que quieres que acompañe
   siempre al carrusel.

## 3. Organiza tu stock de imágenes

- Mete las imágenes del primer tipo en `stock/parte1/`
- Mete las imágenes del segundo tipo en `stock/parte2/`

Formatos válidos: `.jpg`, `.jpeg`, `.png`, `.webp`

## 4. Ejecutar el bot

```bash
python bot.py
```

## 5. Uso

En Telegram, habla con tu bot y usa:

- `/carrusel` → genera un carrusel nuevo (1 imagen de cada carpeta) con el texto fijo.
  No repite imágenes hasta que se agoten todas las de una carpeta; entonces reinicia el ciclo.
- `/reset` → reinicia el historial de imágenes ya usadas (por si quieres empezar de cero).

## 6. Subida a TikTok

El bot **no publica automáticamente** en TikTok (la API oficial requiere una app
revisada por TikTok para publicar directamente como contenido público). El flujo
actual es semi-automático:

1. El bot te manda las 2 imágenes ya elegidas + el texto.
2. Las guardas en tu móvil en orden.
3. Subes tú el carrusel a TikTok pegando el texto como descripción.

Si más adelante quieres automatizar también la subida, necesitarás crear una
developer app en [TikTok for Developers](https://developers.tiktok.com/) y pasar
su proceso de revisión para poder usar el Content Posting API en modo público.

## Estructura del proyecto

```
tiktok-bot/
├── bot.py           # Lógica del bot
├── config.py        # Configuración (token, texto fijo, carpetas)
├── requirements.txt
├── historial.json   # Se crea solo, guarda qué imágenes ya se usaron
└── stock/
    ├── parte1/       # Aquí van tus imágenes del primer tipo
    └── parte2/       # Aquí van tus imágenes del segundo tipo
```
