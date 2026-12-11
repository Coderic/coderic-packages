# coderic-packages

Fuente de los **paquetes individuales** de [CodericOS](https://github.com/Coderic/CodericOS) y canal DNF publicado en GitHub Pages.

Este repositorio no es la distribución ni la imagen ISO. Aquí viven los SPECS, SOURCES, scripts de construcción y la publicación del índice DNF. El metaproyecto de distro (kickstart, compose, verify, ediciones) vive en [Coderic/CodericOS](https://github.com/Coderic/CodericOS).

## Qué publica

| Paquete | Rol | Copr (previsto) |
| --- | --- | --- |
| `coderic-release` | Identidad del sistema | `coderic-release` |
| `coderic-repos` | Archivo `/etc/yum.repos.d/coderic.repo` | `coderic-repos` |
| `coderic-logos` | Wallpaper, GDM watermark, Plymouth spinner, login y GRUB; provee `system-logos` y desplaza el paquete de logos del SO base | `coderic-logos` |

Layout Copr-ready: un árbol por paquete bajo `rpm/SPECS/` y `rpm/SOURCES/<paquete>/`. El mapeo paquete → paquete Copr es 1:1 (mismo nombre). En este ciclo no se despliega el proyecto Copr; el árbol y este README quedan listos para publicarlo.

## URL del canal (GitHub Pages)

```
https://oss.coderic.org/coderic-packages/45/$basearch/
```

Índice: [https://oss.coderic.org/coderic-packages/](https://oss.coderic.org/coderic-packages/)

```ini
[coderic]
name=Coderic OS — paquetes propios
baseurl=https://oss.coderic.org/coderic-packages/45/$basearch/
enabled=1
gpgcheck=0
```

## Construir localmente

Requiere `rpm-build`, `createrepo_c` e `ImageMagick` (`magick`) para derivar los PNG de GDM/Plymouth en `coderic-logos`.

```bash
./scripts/build-rpms.sh
./scripts/build-repo.sh
```

La salida Pages queda en `$COMPOSE_DIR/pages` (por defecto `/var/tmp/coderic-packages-compose/pages`).

El workflow `Publish DNF repo` instala esos mismos paquetes dentro de `fedora:45`. Si CI falla por `magick: command not found`, el compose de ISO puede usar el árbol local (`CODERIC_LOCAL_REPO=…/pages/45/x86_64`) hasta republicar Pages.

## Relación con la distro

La ISO y el kickstart viven en el metaproyecto [Coderic/CodericOS](https://github.com/Coderic/CodericOS). Este canal alimenta `dnf` con los RPM de marca propios y será la fuente que se publique en Copr.
