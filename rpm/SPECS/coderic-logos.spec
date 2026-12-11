Name:           coderic-logos
Version:        45
Release:        5
Summary:        Marca visual de Coderic OS (fondos, GDM, login, Plymouth, GRUB)
License:        MIT
URL:            https://github.com/Coderic/CodericOS
Vendor:         Coderic Corporation
BuildArch:      noarch
Source0:        wallpaper.svg
Source1:        wallpaper.png
Source2:        logo-gdm.svg
Source3:        logo-gdm.png
Source4:        logo-login.svg
Source5:        logo-login.png
Source6:        logo-grub.png
Source7:        coderic.xml
Source8:        theme.txt
Source9:        zz60-coderic-background.gschema.override
Source10:       plymouth-watermark.png
Source11:       system-gdm-logo.png
Source12:       system-logo-white.png
Source13:       charge-throbber.png
Source14:       charge-progress.png

# Sustituye el paquete de logos del SO base (GDM watermark, Plymouth, pixmaps).
Provides:       system-logos = %{version}-%{release}
Provides:       gnome-logos = %{version}-%{release}
Provides:       redhat-logos = %{version}-%{release}
Provides:       fedora-logos = %{version}-%{release}
Obsoletes:      fedora-logos < 43
Conflicts:      fedora-logos
Conflicts:      generic-logos

%description
Assets de marca de Coderic OS: wallpaper Workstation canónico
(pilares hexagonales ámbar), isotipo oficial en GDM/login/Plymouth/GRUB.
Provee system-logos y desplaza el paquete de logos del SO base.
Rutas estables bajo /usr/share/coderic/.

%prep
cp -a %{SOURCE0} %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} .
cp -a %{SOURCE5} %{SOURCE6} %{SOURCE7} %{SOURCE8} %{SOURCE9} .
cp -a %{SOURCE10} %{SOURCE11} %{SOURCE12} %{SOURCE13} %{SOURCE14} .

%install
install -D -m 0644 wallpaper.svg %{buildroot}/usr/share/backgrounds/coderic/wallpaper.svg
install -D -m 0644 wallpaper.png %{buildroot}/usr/share/backgrounds/coderic/wallpaper.png
install -D -m 0644 coderic.xml %{buildroot}/usr/share/gnome-background-properties/coderic.xml
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/coderic/pixmaps/logo-gdm.svg
install -D -m 0644 logo-gdm.png %{buildroot}/usr/share/coderic/pixmaps/logo-gdm.png
install -D -m 0644 logo-login.svg %{buildroot}/usr/share/coderic/pixmaps/logo-login.svg
install -D -m 0644 logo-login.png %{buildroot}/usr/share/coderic/pixmaps/logo-login.png
install -D -m 0644 logo-grub.png %{buildroot}/usr/share/coderic/pixmaps/logo-grub.png
install -D -m 0644 theme.txt %{buildroot}/usr/share/grub/themes/coderic/theme.txt
install -D -m 0644 logo-grub.png %{buildroot}/usr/share/grub/themes/coderic/logo-grub.png
install -D -m 0644 zz60-coderic-background.gschema.override \
  %{buildroot}/usr/share/glib-2.0/schemas/zz60-coderic-background.gschema.override

# Rutas que consumen GDM / background-logo / pixmaps del escritorio.
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/fedora-logos/fedora_lightbackground.svg
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/fedora-logos/fedora_darkbackground.svg
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/fedora-logos/fedora_logo.svg
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/fedora-logos/fedora_logo_darkbackground.svg
install -D -m 0644 system-gdm-logo.png %{buildroot}/usr/share/pixmaps/fedora-gdm-logo.png
install -D -m 0644 system-logo-white.png %{buildroot}/usr/share/pixmaps/system-logo-white.png
install -D -m 0644 logo-gdm.png %{buildroot}/usr/share/pixmaps/fedora-logo.png
install -D -m 0644 logo-login.png %{buildroot}/usr/share/pixmaps/fedora-logo-small.png
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/pixmaps/fedora-logo-sprite.svg
install -D -m 0644 logo-gdm.png %{buildroot}/usr/share/pixmaps/fedora-logo-sprite.png
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/icons/hicolor/scalable/places/start-here.svg
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/icons/hicolor/scalable/apps/start-here.svg
install -D -m 0644 logo-login.png %{buildroot}/etc/favicon.png

# Plymouth: tema por defecto bgrt usa spinner/watermark.png
install -D -m 0644 plymouth-watermark.png \
  %{buildroot}/usr/share/plymouth/themes/spinner/watermark.png
mkdir -p %{buildroot}/usr/share/plymouth/themes/charge
for n in 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15; do
  install -m 0644 charge-throbber.png \
    %{buildroot}/usr/share/plymouth/themes/charge/throbber-${n}.png
done
for n in 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18; do
  install -m 0644 charge-progress.png \
    %{buildroot}/usr/share/plymouth/themes/charge/progress-${n}.png
done

%files
/etc/favicon.png
/usr/share/backgrounds/coderic/
/usr/share/gnome-background-properties/coderic.xml
/usr/share/coderic/pixmaps/
/usr/share/grub/themes/coderic/
/usr/share/glib-2.0/schemas/zz60-coderic-background.gschema.override
/usr/share/fedora-logos/
/usr/share/pixmaps/fedora-gdm-logo.png
/usr/share/pixmaps/system-logo-white.png
/usr/share/pixmaps/fedora-logo.png
/usr/share/pixmaps/fedora-logo-small.png
/usr/share/pixmaps/fedora-logo-sprite.svg
/usr/share/pixmaps/fedora-logo-sprite.png
/usr/share/icons/hicolor/scalable/places/start-here.svg
/usr/share/icons/hicolor/scalable/apps/start-here.svg
/usr/share/plymouth/themes/spinner/watermark.png
/usr/share/plymouth/themes/charge/

%changelog
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-5
- Wallpaper Workstation canónico (Coderic OS / The Development Workstation)
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-4
- Wallpaper hexágonos 4K e isotipo oficial Coderic en GDM, Plymouth y GRUB
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-3
- Namespace coderic (paths, XML, gschema); display Coderic OS; Vendor Coderic Corporation
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-2
- Sustituye system-logos: GDM watermark, Plymouth spinner y pixmaps Coderic
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-1
- Paquete mock inicial: wallpaper, GDM, login, GRUB y override gsettings
