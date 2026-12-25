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
