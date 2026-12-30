# From Stardust to Life

Juego documental educativo de OsoStudio. Siete capítulos, documentales originales, preguntas y laboratorios. Aplicación offline, sin anuncios ni registro.

## Fuente completa

La revisión inicial (Godot 4.8 estable, preparada para Android 0.1.1/código 1) está respaldada íntegramente en el archivo privado [stardust-source-0.1.1.zip](https://github.com/pabloprietorecio-afk/From-Stardust-to-Life/releases/tag/source-bootstrap-0.1.1). GitHub verificó SHA-256 `09d65ddf11fde152f3f1d9daeb6c17d2374d92830f49beb98261707492715f1f`.

El archivo contiene todos los scripts y escenas, los siete documentales, los cuestionarios, las referencias científicas, las licencias y el icono. Al descomprimirlo, ejecutar `bash scripts/restore-media.sh` reconstruye el vídeo grande del sistema solar a partir de tres partes; el script verifica los bytes por SHA-256.

El proceso automatizado para importar íntegramente ese código en main y compilar el AAB está configurado en `.github/workflows/initial-android.yml`. La primera ejecución quedó bloqueada por el presupuesto de GitHub Actions antes de empezar; el archivo fuente privado sigue disponible para abrirlo directamente. No se ha modificado el presupuesto ni el acceso privado.

## Android

Paquete `com.pabloprieto.stardusttolife`, versión 0.1.1, código 1. Godot 4.8, API 36, JDK 21, NDK 29.0.14206865 y Build Tools 36.1.0; la futura subida a Google Play requiere firma con una clave de subida propia. No se comparte una clave entre juegos ni se almacena en Git.

Política de privacidad: https://osostudiogames.com/from-stardust-to-life/privacidad/

No hay despliegue automático a producción.
