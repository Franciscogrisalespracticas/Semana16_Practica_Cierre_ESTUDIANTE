from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
reporte = BASE_DIR / 'reportes' / 'reporte_final.txt'
bitacora = BASE_DIR / 'evidencias' / 'bitacora_mejora.md'
reflexion = BASE_DIR / 'entrega_final' / 'reflexion_transferencia.md'
readme = BASE_DIR / 'README.md'

print('Validador de entrega final - Semana 16')
pendientes = []

for ruta, nombre in [
    (reporte, 'reporte_final.txt'),
    (bitacora, 'bitacora_mejora.md'),
    (reflexion, 'reflexion_transferencia.md'),
    (readme, 'README.md'),
]:
    if not ruta.exists():
        pendientes.append(f'No existe: {nombre}')
    elif ruta.stat().st_size < 80:
        pendientes.append(f'El archivo parece incompleto: {nombre}')

if reporte.exists():
    contenido = reporte.read_text(encoding='utf-8', errors='ignore').lower()
    for palabra in ['total general', 'finca destacada', 'mejoras aplicadas', 'transferencia']:
        if palabra not in contenido:
            pendientes.append(f'El reporte no incluye la seccion o palabra clave: {palabra}')

if pendientes:
    print('\nPendientes encontrados:')
    for item in pendientes:
        print('-', item)
    print('\nAjusta el proyecto antes de entregar en Moodle.')
else:
    print('Validacion completada. La entrega contiene los elementos minimos esperados.')
