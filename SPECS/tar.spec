Name:           tar
Version:        1.35
Release:        1%{?dist}
Summary:        Create, modify, and extract archives in tar format
Summary(ru):    Создание, изменение и извлечение архивов в формате tar
License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/tar
Source0:        https://ftp.gnu.org/gnu/tar/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  libacl-devel
Requires:       libacl

Provides:       bundled(gnulib)

%description
GNU tar is a program for creating and managing file archives. It can create,
list and extract archives, and is widely used on Unix-like systems for backups
and software distribution.

%description -l ru
GNU tar — программа для создания и управления файловыми архивами. Позволяет
создавать, просматривать и извлекать архивы и широко используется в
Unix-подобных системах для резервного копирования и распространения ПО.

%prep
%autosetup -p1

%build
export FORCE_UNSAFE_CONFIGURE=1

%configure \
    --disable-silent-rules \
    --with-posix-acls

%make_build

%install
%make_install %{?_smp_mflags}

rm -rf %{buildroot}{%{_infodir},%{_mandir}}

%find_lang %{name}

%if 0%{?with_check}
%check
%make_build check
%endif

%files -f %{name}.lang
%defattr(-,root,root,-)
%{_bindir}/%{name}
%{_libexecdir}/rmt

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.35-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
