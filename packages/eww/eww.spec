Name:           eww
Version:        0.6.0
Release:        16%{?dist}
Summary:        ElKowars wacky widgets

License:        MIT
URL:            https://github.com/elkowar/eww
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Source1:        vendor.tar.zst

BuildRequires:  atk-devel
BuildRequires:  cairo-devel
BuildRequires:  cargo
BuildRequires:  dbus-devel
BuildRequires:  gdk-pixbuf2-devel
BuildRequires:  glib2-devel
BuildRequires:  gtk-layer-shell-devel
BuildRequires:  gtk3-devel
BuildRequires:  libdbusmenu-gtk3-devel
BuildRequires:  pango-devel
BuildRequires:  rustc

BuildRequires:  cargo-rpm-macros

# Bin-only crate: do not install sources into the cargo registry
%global cargo_install_lib false
# debugsource trips brp-mangle-shebangs on vendored crate inner attrs (xh, atac)
%global debug_package %{nil}

# Uncomment if the dependency tree pulls aws-lc-sys (rustls/reqwest): its
# bundled jitterentropy errors on RPM's -O2 (see AGENTS.md)
#%global build_cflags %(echo "%{build_cflags}" | sed 's/ *-O2//g')

%description
ElKowars wacky widgets

%prep
%autosetup -n %{name}-%{version} -p1 -a 1
%cargo_prep -v vendor-deps
cat vendor-deps/git-sources.conf >> .cargo/config.toml

%build
%cargo_build

%install
%cargo_install

%files
%license LICENSE
%{_bindir}/eww

%changelog
* Wed Dec 02 2026 Robert Pannick <rwpannick@gmail.com> - 0.6.0-16
- Initial package
