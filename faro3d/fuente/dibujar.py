"""dibujar.py: dibuja las tomas de un video en la tarjeta NVIDIA, una por una, y deja un clip por toma.
Uso, en la carpeta de este archivo:   blender.exe -b --factory-startup -P dibujar.py
Se puede cortar y volver a correr: no repite clips ni cuadros que ya existan. Lee trabajo.json. Todo queda anotado en avance.txt."""
import bpy, os, sys, json, time, glob, shutil, subprocess, threading, builtins, zipfile
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI); sys.path.insert(0, AQUI); sys.dont_write_bytecode = True
_ab = builtins.open
def _abre(f, mode='r', *a, **k):
    if 'b' not in mode and len(a) < 2: k.setdefault('encoding', 'utf-8')
    return _ab(f, mode, *a, **k)
builtins.open = _abre
for q in (sys.stdout, sys.stderr):
    try: q.reconfigure(errors='replace')
    except Exception: pass
J = json.load(open('trabajo.json')); ARG = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
BASE = os.environ.get('LOCALAPPDATA') or os.path.expanduser('~')          # los cuadros sueltos van fuera de OneDrive
CUA = os.path.join(BASE, 'videos-3d-cuadros', J['nombre']); CLI = os.path.join(AQUI, 'clips'); ZIP = os.path.join(AQUI, 'para-enviar')
def nota(x):
    x = time.strftime('%H:%M:%S ') + str(x); print('AVANCE', x, flush=True)
    with open(os.path.join(AQUI, 'avance.txt'), 'a') as a: a.write(x + '\n')
def tarjeta():
    try: return [int(v) for v in subprocess.run(['nvidia-smi', '--query-gpu=memory.used,memory.total', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=8).stdout.split('\n')[0].split(',')]
    except Exception: return None
def pon_gpu(S):
    p = bpy.context.preferences.addons['cycles'].preferences
    for tipo in ('OPTIX', 'CUDA'):
        try:
            p.compute_device_type = tipo
            try: p.refresh_devices()
            except AttributeError: p.get_devices()
            g = [d for d in p.devices if d.type == tipo]
            if g:
                for d in p.devices: d.use = d.type == tipo
                S.cycles.device = 'GPU'
                if hasattr(S.cycles, 'denoising_use_gpu'): S.cycles.denoising_use_gpu = True
                return tipo + ' ' + g[0].name
        except Exception as e: print('AVANCE', tipo, e)
    S.cycles.device = 'CPU'; return 'CPU'
def ajustes(S, ex):
    c = S.cycles; r = S.render; r.engine = 'CYCLES'; c.samples = J['muestras']; c.use_adaptive_sampling = True; c.adaptive_threshold = J['umbral']
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'HIGH'; c.denoising_prefilter = 'ACCURATE'
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces = J['rebotes']; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
    r.resolution_x, r.resolution_y = J['ancho'], J['alto']; r.resolution_percentage = 100; r.use_persistent_data = True
    S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - High Contrast'; S.view_settings.exposure = ex; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 20
def toma(n):
    """dibuja los cuadros de una toma (proceso aparte, para soltar la memoria al terminar)"""
    sys.argv = ['x']; import tomas_f as m; out = os.path.join(CUA, n); os.makedirs(out, exist_ok=True); NF = round(m.DU[n] * 24)
    for f in glob.glob(os.path.join(out, 'tmp*.png')): os.remove(f)
    fr = [f for f in range(NF) if not os.path.exists(os.path.join(out, f'{f:04d}.png'))]
    if not fr: return
    m.limpiar(); m.random.seed(1); an = m.REG[n](m.DU[n]); S = m.lib.S; ex = getattr(an, 'ex', 0); tr = S.cycles.transparent_max_bounces; ajustes(S, ex); S.view_settings.look = 'AgX - Medium High Contrast'; S.cycles.transparent_max_bounces = max(8, tr); S.cycles.seed = 7
    if S.world: S.world.cycles.sampling_method = 'MANUAL'; S.world.cycles.sample_map_resolution = 256
    d = pon_gpu(S) if 'cpu' not in ARG else 'CPU'; t0 = time.time(); pico = 0; hecho = 0; g = None
    for f in fr:
        for intento in (0, 1, 2):
            an(f / 24); bpy.context.view_layer.update(); tmp = os.path.join(out, f'tmp{f:04d}.png'); S.render.filepath = tmp
            try:
                bpy.ops.render.render(write_still=True)
                if os.path.exists(tmp): break
            except Exception as e: nota(f'{n} cuadro {f}: {e}')
            S.render.use_persistent_data = False; S.cycles.tile_size = 1024 if intento == 0 else 512   # más pesada: menos memoria a la vez
        else: nota(f'{n}: NO se pudo el cuadro {f}'); sys.stdout.flush(); os._exit(3)
        os.replace(tmp, os.path.join(out, f'{f:04d}.png')); hecho += 1
        if hecho % 10 == 1: g = tarjeta(); pico = max(pico, g[0] if g else 0)
        if g and g[0] > .95 * g[1] and S.render.use_persistent_data: S.render.use_persistent_data = False; nota(f'{n}: memoria casi llena ({g[0]} de {g[1]} MB), sigo más despacio')
    nota(f'{n}: {hecho} cuadros, {(time.time() - t0) / hecho:.1f} s cada uno, memoria {pico} MB, {d}')
def clip(n, NF):
    """junta los cuadros en un mp4 de alta calidad con el propio Blender"""
    out = os.path.join(CUA, n); F = [f'{f:04d}.png' for f in range(NF)]; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.fps = 24; S.render.fps_base = 1; S.frame_start, S.frame_end = 1, NF
    S.render.resolution_x, S.render.resolution_y = J['ancho'], J['alto']; S.render.resolution_percentage = 100; S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'; S.sequencer_colorspace_settings.name = 'sRGB'
    q = S.sequence_editor_create(); s = q.strips if hasattr(q, 'strips') else q.sequences; st = s.new_image('c', os.path.join(out, F[0]), 1, 1); [st.elements.append(x) for x in F[1:]]; st.frame_final_duration = NF; st.colorspace_settings.name = 'sRGB'
    i = S.render.image_settings
    if hasattr(i, 'media_type'): i.media_type = 'VIDEO'
    i.file_format = 'FFMPEG'; i.color_mode = 'RGB'; g = S.render.ffmpeg; g.format = 'MPEG4'; g.codec = 'H264'; g.constant_rate_factor = 'PERC_LOSSLESS'; g.ffmpeg_preset = 'GOOD'; g.gopsize = 12; g.audio_codec = 'NONE'
    tmp = os.path.join(CUA, n + '_t.mp4'); S.render.filepath = tmp; S.render.use_file_extension = False; S.render.use_sequencer = True; S.render.use_compositing = False; bpy.ops.render.render(animation=True)
    c = bpy.data.movieclips.load(tmp); d = c.frame_duration; bpy.data.movieclips.remove(c)
    if d != NF: raise RuntimeError(f'el clip quedó de {d} cuadros y debía tener {NF}')
    os.makedirs(CLI, exist_ok=True); shutil.move(tmp, os.path.join(CLI, n + '.mp4'))
def empaca():
    """zips de menos de 28 MB, por si hay que mandarlos por el chat"""
    os.makedirs(ZIP, exist_ok=True); [os.remove(z) for z in glob.glob(os.path.join(ZIP, 'parte-*.zip'))]; k = 1; tam = 0; z = None
    for f in sorted(glob.glob(os.path.join(CLI, '*.mp4'))) + [os.path.join(AQUI, 'avance.txt')]:
        b = os.path.getsize(f)
        if z is None or tam + b > 27e6:
            if z: z.close(); k += 1
            z = zipfile.ZipFile(os.path.join(ZIP, f'parte-{k:02d}.zip'), 'w', zipfile.ZIP_STORED); tam = 0
        z.write(f, os.path.basename(f)); tam += b
    z.close(); return k
def hijo(n):
    b = bpy.app.binary_path; yo = os.path.abspath(__file__); extra = [x for x in ARG if x == 'cpu']
    return subprocess.run([b, '-b', '--factory-startup', '-P', yo, '--', 'toma', n] + extra if b else [sys.executable, yo, '--', 'toma', n] + extra, stdout=open(os.path.join(CUA, n + '.log'), 'w'), stderr=subprocess.STDOUT).returncode
def todo():
    os.makedirs(CUA, exist_ok=True); L = J['tomas']; T = {i: b - a for i, a, b in json.load(open('tiempos.json'))['tomas']}; t0 = time.time(); mal = []
    if shutil.disk_usage(CUA).free < 4e9: nota('PARADO: hay menos de 4 GB libres en el disco'); return
    nota(f"Empieza: {J['titulo']}, {len(L)} tomas, {sum(T[n] for n in L)} cuadros, {J['ancho']}x{J['alto']}, {J['muestras']} muestras. Tarjeta (MB usados, total): {tarjeta()}")
    for k, n in enumerate(L):
        if os.path.exists(os.path.join(CLI, n + '.mp4')): continue
        for v in (1, 2):
            r = hijo(n); falta = [f for f in range(T[n]) if not os.path.exists(os.path.join(CUA, n, f'{f:04d}.png'))]
            if not falta: break
            nota(f'{n}: faltan {len(falta)} cuadros (salida {r}), intento {v}')
        if falta: mal.append(n); continue
        try: clip(n, T[n]); shutil.rmtree(os.path.join(CUA, n))          # solo los cuadros de esta toma, ya guardados en el clip
        except Exception as e: nota(f'{n}: el clip falló: {e}'); mal.append(n); continue
        nota(f'Van {k + 1} de {len(L)} tomas, {(time.time() - t0) / 60:.0f} minutos')
    p = empaca(); nota(('TERMINADO' if not mal else 'TERMINADO CON FALTAS: ' + ' '.join(mal)) + f', {p} zip en para-enviar')
if ARG[:1] == ['toma']: toma(ARG[1])
else: todo()
