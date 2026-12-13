# Actividad 4 - Métodos de aprendizaje no supervisado

Ejecutar desde la carpeta actividad_4 con Python 3.12. Los dos CSV de entrada ya están incluidos.

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# En Linux o macOS usar en cambio source .venv/bin/activate
python -m pip install -r requirements.txt
python agrupar.py
python graficas.py
python -m unittest discover -s tests -v
```

Para reconstruir únicamente datos/escenarios_10.csv, ejecutar `python generar.py` antes de agrupar. El programa sobrescribe esa copia. datos/original_4.csv se conserva tal como llegó en componente_datos.rar. Las dos muestras son simuladas y no se concatenan.

## Lectura de resultados

En resultados/, los sufijos 10 y 4 indican cuántos tramos se promedian por escenario. comparacion muestra la silueta y la suma de cuadrados dentro de los grupos. asignaciones contiene una fila por escenario. perfiles resume las medias por grupo y la fracción en hora pico (0 a 1). estabilidad compara cinco semillas con la de referencia. pruebas.txt conserva la ejecución de referencia.

## Entrega en equipo

1. Desde el repositorio anterior, cada integrante crea su rama con `git switch -c nombre-de-rama`. Acuerden una base común. No añadan el ZIP ni .venv.
2. Una división posible es que Juan Pablo revise la red, reproduzca los datos y documente sus comprobaciones, y que Juan Sebastián ejecute el modelo, revise el caso E0535 y amplíe las pruebas. Cada uno debe registrar sus propias contribuciones verificadas con su cuenta. Usen `git add ruta-del-archivo`, `git commit -m "Descripción del cambio realizado"` y `git push -u origin HEAD`.
3. Integren los cambios mediante solicitudes de incorporación conservando los commits individuales. Revisen `git log --all --oneline --format="%h %an %s" -- actividad_4` desde la raíz. Inviten al tutor desde la configuración de colaboradores y comprueben que puede revisar el código.
4. Graben las dos intervenciones siguiendo docs/Guion.pdf. Pueden usar la pista visual como fondo. Sustituyan esa pista por su versión narrada al publicar. Verifiquen el acceso al video y que dure menos de cinco minutos.
5. Para preparar el PDF con enlaces, desde actividad_4 ejecuten `python -m pip install pymupdf` y luego `python enlazar.py "URL_DE_LA_CARPETA_ACTIVIDAD_4_EN_GITHUB" "URL_DEL_VIDEO"`. Copien la dirección de la carpeta ya publicada, con /tree/ y la rama. El programa genera Entrega_final.pdf. Verifiquen todos los enlaces antes de subirlo al aula.
