# FutbolSim 2 · v2.0
Juego independiente basado en FutbolSim (origen 191c907d1894b55514b988d07b114ae85e8605ce). La partida, IndexedDB y caché se aíslan; para transferir progreso exporta tu JSON desde el original e impórtalo deliberadamente aquí. Nunca se carga la partida del original de forma automática. No hay nuevas imágenes. El archivo principal es index.html, con el motor y la interfaz integrados. 

## 1.0 — navegación y trayectoria
- Desliza una pantalla hacia izquierda/derecha (evita controles, bordes y gráficos); botones anteriores/siguientes de respaldo.
- Barra inferior corregida y pestaña activa sincronizada con los demás accesos.
- Liga y Copa tienen mitades contiguas independientes con colores y leyenda coherentes.
- 142/142 pruebas integradas de motor y trayectoria; navegación táctil, gráficos y aislamiento comprobados en Chromium móvil emulado. No es una prueba en iPhone físico.
- El original posee una caché antigua que puede borrar otras cachés cuando su service worker se activa. El nuevo worker no las borra; activa/recupera su propia caché. Los guardados están aislados.

## Hoja de ruta (10 iteraciones)
1. Navegación móvil y gráficos; 2. Dirección visual y accesibilidad; 3. Panel de inicio y continuidad; 4. Fichas y filtros; 5. Estadísticas e históricos; 6. Jornada y competición; 7. Mercado; 8. Carreras y rivalidades; 9. Partidas y rendimiento; 10. Auditoría integral.
Cada edición debe superar hitos reproducibles y desplegarse antes de contarla.
