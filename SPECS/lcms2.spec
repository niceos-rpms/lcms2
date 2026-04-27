Name:           lcms2
Version:        2.16
Release:        1%{?dist}
Summary:        Color management engine
Summary(ru):    Движок управления цветом
License:        MIT AND GPL-3.0-or-later
URL:            http://www.littlecms.com/
Source0:        http://www.littlecms.com/lcms2-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  meson

BuildRequires:  libjpeg-devel
BuildRequires:  libtiff-devel
BuildRequires:  zlib-devel

%description
LittleCMS is a small-footprint, speed optimized open source color management
engine. LCMS2 is the current major version and can be installed in parallel
with the original (deprecated) lcms.

%description -l ru
LittleCMS — компактный и быстрый движок управления цветом с открытым исходным
кодом. LCMS2 — актуальная основная версия, которая может устанавливаться параллельно
с оригинальным (устаревшим) lcms.

%package        utils
Summary:        Utilities for lcms2
Summary(ru):    Утилиты для lcms2
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-utils
Utility applications shipped with lcms2.

%description -l ru -n %{name}-utils
Набор утилит, поставляемых вместе с lcms2.

%package        devel
Summary:        Development files for lcms2
Summary(ru):    Файлы для разработки lcms2
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       littlecms-devel = %{version}-%{release}

%description -n %{name}-devel
Header files and pkg-config metadata for developing against lcms2.

%description -l ru -n %{name}-devel
Заголовочные файлы и метаданные pkg-config для разработки приложений с lcms2.

%prep
%autosetup -p1

%build
%meson -Dutils=true
%meson_build

%install
%meson_install

%check
%meson_test

%ldconfig_scriptlets

%files
%doc AUTHORS ChangeLog README*
%license LICENSE
%{_libdir}/liblcms2.so.2*

%files utils
%{_bindir}/*
%{_mandir}/man1/*

%files devel
%{_includedir}/lcms2*.h
%{_libdir}/liblcms2.so
%{_libdir}/pkgconfig/lcms2.pc

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 2.16-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
