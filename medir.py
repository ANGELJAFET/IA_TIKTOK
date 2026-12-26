# Prueba de velocidad para la laptop.
# Uso (en la carpeta de este archivo):
#   blender.exe -b calle_prueba.blend -P medir.py
# Solo lee el .blend, dibuja 3 cuadros y escribe resultado.txt en esta misma carpeta.
import bpy, os, re, sys, time, subprocess, threading, platform
AQUI = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
S = bpy.context.scene; c = S.cycles; L = []
def di(x): print('PRUEBA', x, flush=True); L.append(str(x))
usado = 'CPU'
if 'cpu' not in args:
    p = bpy.context.preferences.addons['cycles'].preferences
    for tipo in ('OPTIX', 'CUDA'):
        try:
            p.compute_device_type = tipo
            try: p.refresh_devices()
            except AttributeError: p.get_devices()
            g = [d for d in p.devices if d.type == tipo]
            if g:
                for d in p.devices: d.use = d.type == tipo
                usado = tipo + ' ' + ', '.join(d.name for d in g); break
        except Exception as e: di(f'{tipo} no disponible: {e}')
c.device = 'CPU' if usado == 'CPU' else 'GPU'
if usado != 'CPU' and hasattr(c, 'denoising_use_gpu'): c.denoising_use_gpu = True
if 'rapido' in args: c.samples = 1; S.render.resolution_percentage = 15
S.render.use_persistent_data = True
di(f'Blender {bpy.app.version_string} en {platform.platform()}'); di(f'Dibuja con: {usado}')
di(f'{S.render.resolution_x}x{S.render.resolution_y} al {S.render.resolution_percentage}%, {c.samples} muestras')
pico = [0.0]; smi = [0]; base = [None]; fin = [False]
def stats(*a):
    for x in a:
        for q in re.findall(r'Peak[: ]+([\d.]+)\s*([MG])', str(x)): pico[0] = max(pico[0], float(q[0]) * (1024 if q[1] == 'G' else 1))
bpy.app.handlers.render_stats.append(stats)
def vigila():
    while not fin[0]:
        try:
            m = int(subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=5).stdout.split()[0])
            base[0] = m if base[0] is None else base[0]; smi[0] = max(smi[0], m)
        except Exception: return
        time.sleep(.4)
if usado != 'CPU': threading.Thread(target=vigila, daemon=True).start(); time.sleep(1)
T = []
for f in (1, 2, 3):
    S.frame_set(f); S.render.filepath = os.path.join(AQUI, f'cuadro_{f}.png'); t = time.time()
    try: bpy.ops.render.render(write_still=True)
    except Exception as e: di(f'ERROR en el cuadro {f}: {e}'); break
    T.append(time.time() - t); di(f'Cuadro {f}: {T[-1]:.1f} segundos')
fin[0] = True
if len(T) > 1: di(f'Promedio sin contar el primero: {sum(T[1:]) / len(T[1:]):.1f} segundos por cuadro')
if pico[0]: di(f'Memoria máxima según Blender: {pico[0]:.0f} MB')
if smi[0]: di(f'Memoria máxima de la tarjeta: {smi[0]} MB (antes de empezar: {base[0]} MB)')
with open(os.path.join(AQUI, 'resultado.txt'), 'w', encoding='utf-8') as a: a.write('\n'.join(L) + '\n')
print('PRUEBA listo: resultado.txt', flush=True)
