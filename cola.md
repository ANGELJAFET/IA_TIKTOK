# Lista de dibujo de la laptop

Se hace en orden: 1, 2, 3, 4. Cada trabajo empieza cuando el anterior dice TERMINADO en su avance.txt. No se detiene lo que ya se está dibujando. Si una sección dice "pendiente", se salta y se vuelve a mirar al terminar el trabajo siguiente. Después de las 12:00 del mediodía del 26 de diciembre no se empieza ningún trabajo nuevo.

## 1. La hora que nos falta v4
- estado: lista
- zip: https://raw.githubusercontent.com/ANGELJAFET/IA_TIKTOK/72db64d9e1efe74402831a1691a949a9b9b5f3fc/hora-v4.zip
- sha256: 909c310da168c171c46774ef45bd491a3f9f58137f69456cb02ae1c21e7430e5
- carpeta: hora (completa; reemplaza los archivos de videos-3d\hora, sin borrar clips)
- cuándo: al terminar la vuelta que está en marcha, EN LUGAR de la corrección v3. Si la v3 ya se aplicó, sirve igual, encima
- tomas a repetir: A01, A02, A03, A04, A05, A06, A07, A08, A09, A10, A11, A12, A13, A14, A15, A16, A19, A20, A21, A22, A23, A24, A25, A26, A27, A28, A29, A30, A31, A32, A33, A34, A35, A36, A37, A38, A39, A40, A41, A42, A43, A44, A45, A46, A47, A48, A49, A50. Son todas menos A17 y A18, que quedan como están. Antes de arrancar se borran solo los clips hora\clips\<toma>.mp4 y las carpetas %LOCALAPPDATA%\videos-3d-cuadros\hora\<toma> de esas 48
- arranque: Start-Process -FilePath "$b\blender-5.3.1-windows-x64\blender.exe" -ArgumentList '-b','--factory-startup','-P','dibujar.py' -WorkingDirectory "$b\hora" -WindowStyle Hidden   (con $b la carpeta videos-3d)
- cuadros: 2077 en 50 tomas, 1080x1920, 24 muestras
- rama de clips: hora-clips (subir los de la v4 en lugar de los A15 y A16 que ya están; conviene subirlos en grupos de unas 10 tomas, conforme salgan)
- clips esperados: 50

## 2. La sombra sin dueño
- estado: lista
- zip: https://raw.githubusercontent.com/ANGELJAFET/IA_TIKTOK/2a8ae93b4351782d459b054c025a92d7a6a11dd6/sombra.zip
- sha256: 2884ff0cd668e0b76ffe9bb41cbe2849e8a565873a5b37390062a514e5b87211
- carpeta: sombra (queda en videos-3d\sombra al descomprimir; no toca hora)
- tomas a repetir: ninguna
- arranque: blender.exe -b --factory-startup -P dibujar.py, con carpeta de trabajo videos-3d\sombra, en proceso aparte y sin ventana
- cuadros: 2929 en 75 tomas, 1080x1920, 12 muestras
- rama de clips: sombra-clips (rama nueva; subir el contenido de sombra\clips y avance.txt)
- clips esperados: 75

## 3. El hermano del espejo
- estado: pendiente (todavía sin paquete)

## 4. Si mientes, flotas
- estado: lista
- zip: https://raw.githubusercontent.com/ANGELJAFET/IA_TIKTOK/037a0bf764ba3f3ed4b8b2ab5620109212e17982/mientes-v2.zip
- sha256: 11708ec9b06cdd2c43c30042031b11c0eb34c7414791727d749c18d7b91f241a
- carpeta: mientes (queda en videos-3d\mientes al descomprimir; no toca hora ni sombra)
- tomas a repetir: ninguna
- arranque: igual que el trabajo 1, con -WorkingDirectory "$b\mientes"
- cuadros: 1639 en 41 tomas, 1080x1920, 24 muestras
- rama de clips: mientes-clips (rama nueva; subir el contenido de mientes\clips y avance.txt)
- clips esperados: 41
