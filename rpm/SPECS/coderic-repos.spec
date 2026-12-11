Name:           coderic-repos
Version:        45
Release:        17
Summary:        Repositorios de Coderic OS
License:        MIT
URL:            https://github.com/Coderic/CodericOS
Vendor:         Coderic Corporation
BuildArch:      noarch
Source0:        coderic.repo
Requires:       coderic-release = %{version}-%{release}

%description
Definición de repositorios de paquetes propios de Coderic OS.

%prep
cp -a %{SOURCE0} .

%install
install -D -m 0644 coderic.repo %{buildroot}/etc/yum.repos.d/coderic.repo

%files
/etc/yum.repos.d/coderic.repo

%changelog
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-17
- Alineado con coderic-release 45-17; name DNF Coderic OS; Vendor
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-16
- Alineado con coderic-release 45-16 (ID=coderic)
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-15
- Alineado con coderic-release 45-15
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-14
- Hello World Workstation
