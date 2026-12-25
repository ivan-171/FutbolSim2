# Versiones verificadas

## 1.0
Navegación táctil y barra inferior, trayectoria Liga/Copa en dos mitades, almacenamiento separado. 142 pruebas de motor y cuatro tamaños de móvil (320×568, 393×852, 430×932, 844×390). QA reproducible en qa-v10.py, resultados en qa-results.json.

## 1.1
Identidad visual de grada: campo verde, marcador marfil, paneles más rectos, botones de Copa diferenciados, contraste y navegación clara. Resumen en cuadrícula compacta; temporada visible en cabecera, reduce el desplazamiento y respeta movimiento reducido.
QA: 142/142 motor, cuatro tamaños de móvil, partida real completa desde crear mundo hasta T2 pasando ambas divisiones, Copa, mercado, ficha histórica y recarga conservando la temporada. Sin errores JS.

## 1.2
Inicio con contexto y próximo objetivo, al regresar se muestra el universo y temporada actuales, último campeón de Liga y de Copa. Quitado botón de reinicio de la portada durante una partida; reinicio deliberado en Configuración con confirmación y aviso de copia de seguridad. Se bloquea creación hasta terminar recuperación de la partida. Se elimina el panel de acción duplicado solo en Inicio.
QA: 142/142 motor, 4 tamaños, temporada completa y recarga, cancelación de reinicio conserva T2. Prueba en qa-flow-v12.py.

## 1.3
Explorar clubes por nombre/división, acceso directo a su plantilla, tarjetas de jugador legibles sin inputs por defecto, edición deliberada y limpiar filtros. Etiquetas accesibles, estadísticas con contexto, sin cambiar el motor.
QA: 142/142 motor, cuatro tamaños; flujo de filtros, club → plantilla, edición y cambio real de valoración probado (qa-scout-v13.py).

## 1.4
Gráfico de trayectoria con escalas separadas de Liga y Copa, últimas diez temporadas o historial completo y recuento de títulos/Primera en el periodo. Rediseño orientado a videojuego de gestión deportiva: superficies planas, jerarquía tipográfica y datos con líneas de marcador, barra con iconos vectoriales propios, eliminados emojis ornamentales y tarjetas redondeadas. Sin imágenes nuevas.
QA: 142/142 motor, cuatro tamaños; temporada completa, guardado/recarga, clubes y jugadores, doce temporadas reales (ganador de Copa incluido) y selección de intervalos.

## 1.5
Jornadas y eliminatorias rediseñadas con franja de progreso de las tres competiciones, acceso inmediato a Primera/Segunda/Copa, marcador de resultado y lista compacta al estilo retransmisión, botones de simulación de 44px. Quitado un separador decorativo que interceptaba pulsaciones en algunos partidos; ahora no puede bloquear el botón. Sin cambios de reglas.
QA: motor 142/142, cuatro tamaños; en dos móviles emulados se jugó un partido de Liga y otro de Copa desde la lista, se verificó el resultado y la navegación entre divisiones, y se completó el ciclo a T2 con recarga.

## 1.6
Rediseño de composición real: portada editorial de temporada, número grande, marcador de Primera/Segunda/Copa, último campeón, un único objetivo siguiente. Fuentes Barlow Condensed e IBM Plex Sans incluidas localmente con licencia OFL; jerarquía tipográfica deportiva y tablas con separadores, sin imágenes nuevas ni dependencias de red. Conserva navegación y lógica.
QA: 142/142 motor, cuatro tamaños, fuentes locales cargadas y disponibles offline, temporada completa y restauración en navegador, partido de Liga/Copa y navegación entre divisiones.

## 1.7
Mesa de fichajes: Ofertas, Negociar y Movimientos separados; filtros por jugador/club y capacidad de aceptar, selección de vendedor/comprador/jugador conservada al actualizar, estado cerrado claro y draft/reglas plegables. Diseño tipográfico y cifras con jerarquía, sin duplicar formularios a la vista. No cambia la lógica económica.
QA: 142/142 motor, cuatro tamaños; mercado cerrado, apertura, búsqueda, persistencia de selección, mercado automático y retorno a T2.

## 1.8
Expediente individual de jugador, visible desde la plantilla: valoración, edad, posición, potencial, disponibilidad y valor; partidos, goles y asistencias de temporada y carrera; historial de clubes y movimientos realmente registrados. Diseño editorial, lectura independiente del modo de edición y controles accesibles. Sin inventar historial faltante.
QA: 142/142 motor, cuatro tamaños; apertura/cierre de expediente, datos históricos, filtros y modo edición en dos móviles emulados.

## 1.9 — cierre de diez iteraciones
Auditoría integral. Importación de JSON estructuralmente validada antes de sustituir la partida, confirmación y copia previa en almacenamiento propio, restauración de la copia previa. Migración explícita de una partida sintética generada desde el código original, nunca datos reales del usuario.
QA: 142/142 motor; 60 pantallas (12 secciones × 5 tamaños), 30 temporadas sintéticas, 14 campeones distintos y cero infracciones de tamaño de plantilla/posiciones; archivo de 30 temporadas ~1.44 MB sin comprimir. Verificados rechazo de archivo dañado, importar, deshacer y recargar. Migración del original VM1.5.2 a T2 con historial conservado, usando el HTML del commit 191c907d1894b55514b988d07b114ae85e8605ce en original-fixture/index.html. No probado en dispositivo iPhone físico.

## 2.0 — Marcador de competición
Revisión visual completa tras la prueba real de Iván. Se sustituye la estética verde/dorada y la tipografía condensada por una interfaz deportiva clara, con fondo blanco, cabecera azul marino, acento rojo, tipografía nativa, tablas limpias y acciones sin bordes repetidos. El resumen real de temporada tiene jerarquía de marcador, no una portada decorativa. Liga, fichas, mercado, palmarés y pantalla de resultados mantienen todos sus controles. Guardados, reglas, simulación y migración no cambian; el FutbolSim original permanece intacto.
QA: 60 pantallas (12 × 5 tamaños), partida hasta mercado, importación reversible y recarga; 30 temporadas simuladas sin violaciones. Navegador emulado.
