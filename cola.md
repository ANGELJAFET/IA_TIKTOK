# Lista de dibujo de la laptop

Se hace en orden: 1, 1b, 2, 3, 4. Cada trabajo empieza cuando el anterior dice TERMINADO en su avance.txt. No se detiene lo que ya se está dibujando. Si una sección dice "pendiente", se salta y se vuelve a mirar al terminar el trabajo siguiente. Después de las 12:00 del mediodía del 26 de diciembre no se empieza ningún trabajo nuevo.

## 1. La hora que nos falta v4
- estado: lista
- zip: https://raw.githubusercontent.com/ANGELJAFET/IA_TIKTOK/269bb28245e3a6a3b6eced5d471f6dfaf864b4a5/hora-v4.zip
- sha256: 72a00c51efc6fa7f2b6f4863820f7385eccfd01c8c36019544d6eca751bdad02
- carpeta: hora (completa; reemplaza los archivos de videos-3d\hora, sin borrar clips)
- cuándo: al terminar la vuelta que está en marcha, EN LUGAR de la corrección v3. Si la v3 ya se aplicó, sirve igual, encima
- tomas a repetir: A01, A02, A03, A04, A05, A06, A07, A08, A09, A10, A11, A12, A13, A14, A15, A16, A19, A20, A21, A22, A23, A24, A25, A26, A27, A28, A29, A30, A31, A32, A33, A34, A35, A36, A37, A38, A39, A40, A41, A42, A43, A44, A45, A46, A47, A48, A49, A50. Son todas menos A17 y A18, que quedan como están. Antes de arrancar se borran solo los clips hora\clips\<toma>.mp4 y las carpetas %LOCALAPPDATA%\videos-3d-cuadros\hora\<toma> de esas 48
- arranque: Start-Process -FilePath "$b\blender-5.3.1-windows-x64\blender.exe" -ArgumentList '-b','--factory-startup','-P','dibujar.py' -WorkingDirectory "$b\hora" -WindowStyle Hidden   (con $b la carpeta videos-3d)
- cuadros: 2111 en 50 tomas, 1080x1920, 24 muestras
- rama de clips: hora-clips (subir los de la v4 en lugar de los A15 y A16 que ya están; conviene subirlos en grupos de unas 10 tomas, conforme salgan)
- clips esperados: 50

## 1b. La hora que nos falta: diez tomas (cerca de una hora)
- estado: lista
- cuándo: apenas termine el trabajo 1 (50 clips) y ANTES del trabajo 2
- zip: https://raw.githubusercontent.com/ANGELJAFET/IA_TIKTOK/c6276e0cd9fd4f45f1911b565cc6965bd3137638/hora-v6.zip
- sha256: 4f64111f2edfb90f59a10db6bc37a58c21acc2e5c11fc3a53c2b8ea895fa63be
- carpeta: hora (completa; contra la v4 solo cambian tomas_c.py y elenco3.py)
- tomas a repetir: A21, A30, A35, A38, A39, A40, A43, A45, A49, A50. Antes de arrancar se borran solo los clips hora\clips\<toma>.mp4 de esas diez y sus carpetas de cuadros si existen
- arranque: igual que el trabajo 1
- cuadros: 533 en 10 tomas
- rama de clips: hora-clips (reemplazar esas diez; sirve subirlas en dos grupos)
- clips esperados: 50

## 2. La sombra sin dueño
- estado: lista
- zip: https://raw.githubusercontent.com/ANGELJAFET/IA_TIKTOK/c8d7c3b57a10375aaa8688a64593a27341e7285b/sombra.zip
- sha256: 3311b5ddad21eeacb4056fb9ed4ab256d181c94c82c19fec6c904caf2e2294fd
- carpeta: sombra (queda en videos-3d\sombra al descomprimir; no toca hora)
- tomas a repetir: ninguna
- arranque: igual que el trabajo 1, con -WorkingDirectory "$b\sombra"
- cuadros: 1034 en 23 tomas (G1 a G9, H1 a H7, J1 a J7; el paquete ya trae solo esas), 1080x1920, 8 muestras. Las otras 52 (A a F, I) las dibuja GitHub con los mismos ajustes: no hacerlas aquí
- rama de clips: sombra-clips (rama nueva; subir el contenido de sombra\clips y avance.txt; conviene en grupos de unas 10 tomas, conforme salgan)
- clips esperados: 23
- al terminar: la sesión principal avisa al hilo de La sombra, que arma el video

## 3. El hermano del espejo
- estado: pendiente (todavía sin paquete)

## 4. Si mientes, flotas
- estado: lista
- zip: https://raw.githubusercontent.com/ANGELJAFET/IA_TIKTOK/a5a5689ecea6d3fa1ccfbd03a4943191ac1ad865/mientes-v3.zip
- sha256: 2c2b7d1a3bc49ca26b94a25143a39e6cfa01999c00448460c5d7f9a231d85870
- carpeta: mientes (queda en videos-3d\mientes al descomprimir; no toca hora ni sombra)
- tomas a repetir: ninguna
- arranque: igual que el trabajo 1, con -WorkingDirectory "$b\mientes"
- cuadros: 1639 en 41 tomas, 1080x1920, 24 muestras
- rama de clips: mientes-clips (rama nueva; subir el contenido de mientes\clips y avance.txt)
- clips esperados: 41
