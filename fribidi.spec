# fribidi is used by pango, pango is used by gst-plugins-base,
# gst-plugins-base is used by wine
%ifarch %{x86_64}
%bcond_without compat32
%endif

%define major 0
%define libname %mklibname %{name} %{major}
%define devname %mklibname %{name} -d
%define lib32name %mklib32name %{name} %{major}
%define dev32name %mklib32name %{name} -d

Summary:	Library to support Bi-directional scripts
Name:		fribidi
Version:	1.0.18
Release:	1
License:	LGPLv2+
Group:		System/Internationalization
Url:		https://github.com/fribidi/fribidi
Source0:	https://github.com/fribidi/fribidi/releases/download/v%{version}/%{name}-%{version}.tar.xz
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	meson
%if %{with compat32}
# clang 23 -m32 links compiler-rt from the i686 cross toolchain.
BuildRequires:	cross-i686-openmandriva-linux-gnu-clang
BuildRequires:	cross-i686-openmandriva-linux-gnu-libc
BuildRequires:	cross-i686-openmandriva-linux-gnu-binutils
BuildRequires:	cross-i686-openmandriva-linux-gnu-gcc
BuildRequires:	devel(libglib-2.0)
%endif

%description
A library to handle bidirectional scripts (eg hebrew, arabic), so that
the display is done in the proper way; while the text data itself is
always written in logical order.
The library uses unicode internally.

%package -n %{libname}
Summary:	Library to support Bi-directional scripts
Group:		System/Internationalization

%description -n %{libname}
A library to handle bidirectional scripts (eg hebrew, arabic), so that
the display is done in the proper way; while the text data itself is
always written in logical order.
The library uses unicode internally.

%package -n %{devname}
Summary:	Libraries and headers for development with %{name}
Group:		Development/C
Provides:	%{name}-devel = %{version}-%{release}
Requires:	%{libname} = %{version}-%{release}
Obsoletes:	%{_lib}fribidi-static-devel < 0.19.2-6

%description -n %{devname}
This package includes the libraries and header files for the %{name}
package.

%if %{with compat32}
%package -n %{lib32name}
Summary:	Library to support Bi-directional scripts (32-bit)
Group:		System/Internationalization

%description -n %{lib32name}
A library to handle bidirectional scripts (eg hebrew, arabic), so that
the display is done in the proper way; while the text data itself is
always written in logical order.
The library uses unicode internally.

%package -n %{dev32name}
Summary:	Libraries and headers for development with %{name} (32-bit)
Group:		Development/C
Requires:	%{devname} = %{version}-%{release}
Requires:	%{lib32name} = %{version}-%{release}

%description -n %{dev32name}
This package includes the libraries and header files for the %{name}
package.
%endif

# %%meson32 looks for the literal string "-flto(=thin)?" and leaves -flto
# in the 32-bit flags. clang then refuses to compile.
%define meson32 \
	%set_build_flags \
	export LANG="en_US.UTF-8" \
	export LC_ALL="en_US.UTF-8" \
	PKG_CONFIG_LIBDIR="%{_prefix}/lib/pkgconfig:%{_datadir}/pkgconfig:$PKG_CONFIG32_LIBDIR" PKG_CONFIG_PATH="%{_prefix}/lib/pkgconfig:%{_datadir}/pkgconfig:$PKG_CONFIG32_PATH" CC=${CC:-%{__cc}} CXX=${CXX:-%{__cxx}} CFLAGS="`echo $CFLAGS |sed -e 's, -m64,,g;s, -mx32,,g;s, -flto,,g'` -m32" CXXFLAGS="`echo $CXXFLAGS |sed -e 's, -m64,,g;s, -mx32,,g;s, -flto,,g'` -m32" LDFLAGS="`echo $LDFLAGS |sed -e 's, -m64,,g;s, -mx32,,g;s, -flto,,g'` -m32" %{shrink:%{__meson} setup \
		--buildtype=plain \
		--prefix=%{_prefix} \
		--libdir=%{_prefix}/lib \
		--libexecdir=%{_libexecdir} \
		--bindir=%{_bindir} \
		--sbindir=%{_sbindir} \
		--includedir=%{_includedir} \
		--datadir=%{_datadir} \
		--mandir=%{_mandir} \
		--infodir=%{_infodir} \
		--localedir=%{_datadir}/locale \
		--sysconfdir=%{_sysconfdir} \
		--localstatedir=%{_localstatedir} \
		--sharedstatedir=%{_sharedstatedir} \
		--wrap-mode=%{__meson_wrap_mode} \
		--auto-features=%{__meson_auto_features} \
		%{_vpath_srcdir} %{_vpath_builddir}32 \
		%{nil}}

%prep
%autosetup -p1
%if %{with compat32}
%meson32
%endif
%meson

%build
%if %{with compat32}
%ninja_build -C build32
%endif
%meson_build

%install
%if %{with compat32}
%ninja_install -C build32
%endif
%meson_install

%files
%doc README AUTHORS ChangeLog TODO THANKS NEWS
%{_bindir}/fribidi
%{_mandir}/man1/*

%files -n %{libname}
%{_libdir}/libfribidi.so.%{major}*

%files -n %{devname}
%{_libdir}/*.so
%{_includedir}/*
%{_libdir}/pkgconfig/*
%doc %{_mandir}/man3/*

%if %{with compat32}
%files -n %{lib32name}
%{_prefix}/lib/libfribidi.so.%{major}*

%files -n %{dev32name}
%{_prefix}/lib/*.so
%{_prefix}/lib/pkgconfig/*
%endif
