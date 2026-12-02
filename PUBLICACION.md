# Publicación en GitHub (macOS)

1. Descomprime el ZIP en Descargas y entra en la carpeta `axiom-data-systems`.
2. Ejecuta `bash publish.sh --public` (o `--private` si prefieres esperar a entregar).
3. Si GitHub CLI no existe, el script usa Homebrew si está instalado. Si no tienes Homebrew, instala GitHub CLI desde https://cli.github.com/ antes de repetirlo. Si Git no está instalado, macOS puede solicitar las Command Line Tools (`xcode-select --install`).
4. Si es necesario se abrirá la autenticación oficial de GitHub. Revisa la cuenta mostrada y autoriza el permiso `workflow` para subir el archivo de Actions. No pegues tokens ni contraseñas en Terminal.
5. El script crea `axiom-data-systems` en la cuenta activa y muestra su URL. No publica en LinkedIn ni habilita GitHub Pages. La publicación es del repositorio de investigación, no del informe académico privado.

El manifiesto valida la edición entregada antes del primer commit. Si modificas los archivos antes de publicar, debes revisar los cambios y regenerar deliberadamente el manifiesto (`python3 scripts/manifest.py --write`). El script nunca usa `--force` ni reemplaza un remoto existente.

Si la creación remota se completa pero falla el push, comprueba `git remote -v`; si apunta al repositorio correcto recién creado, ejecuta `git push -u origin main`. No borres ni sobrescribas otro repositorio.

Después de la publicación puedes usar GitHub Desktop o Git normalmente para cambios posteriores. Para reproducir el análisis, consulta README.md. Los archivos docentes completos y el Word no deben incorporarse a una edición pública sin autorización y revisión.
