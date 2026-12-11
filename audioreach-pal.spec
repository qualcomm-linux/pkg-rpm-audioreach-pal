%global debug_package %{nil}
%global _lto_cflags %{nil}

Name:           audioreach-pal
Version:        2.2.1
Release:        1%{?dist}
Summary:        AudioReach Platform Adaptation Layer library
License:        BSD-3-Clause-Clear
URL:            https://github.com/AudioReach/audioreach-pal
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

ExclusiveArch:  aarch64

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
BuildRequires:  expat-devel
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(agm)
BuildRequires:  pkgconfig(spf)
BuildRequires:  pkgconfig(kvh2xml)
BuildRequires:  pkgconfig(audioroute)
BuildRequires:  pkgconfig(tinyalsa)
BuildRequires:  tinycompress-devel

%description
AudioReach Platform Adaptation Layer (PAL) for Qualcomm platforms.
PAL provides a unified audio API for use cases including playback,
capture, compressed offload, and voice. It sits above the AudioReach
Graph Manager (AGM) and provides configuration for QCS6490, QCS9075,
QCS8300, and other supported Qualcomm IoT platforms.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config files for building applications that use
the AudioReach Platform Adaptation Layer.

%prep
%autosetup -n %{name}-%{version} -p1

%build
autoreconf -fi
%configure \
    --with-glib \
    --with-syslog

%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete

%files
%license LICENSE
%{_libdir}/libpal.so.*
# stream/session/device/bt plugins are dlopen'd by unversioned name via
# plugin_manager.xml; their unversioned .so must remain in the main package
%{_libdir}/libstream_*.so
%{_libdir}/libsession_*.so
%{_libdir}/libdev_*.so
%{_libdir}/libbt_*.so
%{_libdir}/libplugin_manager.so
%config(noreplace) %{_sysconfdir}/usecaseKvManager.xml
%config(noreplace) %{_sysconfdir}/plugin_manager.xml
%config(noreplace) %{_sysconfdir}/mixer_paths_*.xml
%config(noreplace) %{_sysconfdir}/resourcemanager_*.xml

%files devel
%{_includedir}/pal/
%{_includedir}/vuiInterfaceHeader/
%{_libdir}/libpal.so
%{_libdir}/pkgconfig/*.pc
# static archives built with --disable-shared, linked into libpal at build time
%{_libdir}/libplugin_manager.a
%{_libdir}/libsession_utils_config.a

%changelog
* Fri Dec 11 2026 Febin Francis <ffrancis@qti.qualcomm.com> - 2.2.1-1
- Update to 2.2.1
- Add Maili, Talos Lyra and Nord RRD audio configs
- Update Glymur SVA use cases and add the DP audio config
- Add the FNN+ DOA estimate monitor param and PAL_STREAM_RAW usecase
- Drop the FNN+ DOA patch, it is part of 2.2.1

* Fri Oct 30 2026 Karthik S <karthik.s@oss.qualcomm.com> - 1.0.3-2
- Adds PAL_PARAM_ID_FNN_PLUS_DOA_ESTIMATE_MONITOR_WITH_TIMESTAMP
  support so clients can query active-talker DOA, polar activity,
  and angle-mapping data (with session timestamp) from the
  Fluence device.

* Tue Oct 27 2026 Febin Francis <ffrancis@qti.qualcomm.com> - 1.0.3-1
- Update to 1.0.3
- Link against gsl and ar_osal via pkg-config
- Fix playback blocked during concurrent capture and playback

* Fri Sep 25 2026 Chiluka Rohith <rchiluka@qti.qualcomm.com> - 1.0.0-2
- Move libpal.so unversioned symlink to -devel; keep plugin .so files in
  main as PluginManager dlopen's them by unversioned name at runtime

* Fri Aug 14 2026 Qualcomm Linux <quic_linux@quicinc.com> - 1.0.0-1
- Initial RPM packaging of audioreach-pal version 1.0.0
