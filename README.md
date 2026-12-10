# codericos-packages

Canal DNF de **paquetes propios** de [CodericOS](https://github.com/Coderic/CodericOS).

Este repositorio no es la distribución ni la imagen ISO. Aquí viven los SPECS, SOURCES, scripts de construcción del repositorio y la publicación en GitHub Pages del índice DNF.

## Qué publica

- `coderic-release` — identidad del sistema
- `coderic-repos` — archivo `/etc/yum.repos.d/coderic.repo`
- `coderic-logos` — wallpaper, logos de GDM/login y tema GRUB (assets mock hasta el diseño final)

## URL del canal

```
https://oss.coderic.org/codericos-packages/45/$basearch/
```

Índice: [https://oss.coderic.org/codericos-packages/](https://oss.coderic.org/codericos-packages/)

```ini
[coderic]
name=CodericOS — paquetes propios
baseurl=https://oss.coderic.org/codericos-packages/45/$basearch/
enabled=1
gpgcheck=0
```

## Construir localmente

```bash
./scripts/build-rpms.sh
./scripts/build-repo.sh
```

La salida Pages queda en `$COMPOSE_DIR/pages` (por defecto `/var/tmp/codericos-packages-compose/pages`).

## Relación con la distro

La ISO y el kickstart viven en [Coderic/CodericOS](https://github.com/Coderic/CodericOS). Este canal alimenta `dnf` con los RPM de marca propios.
