Summary:	Sphinx extension to link to external Doxygen API documentation
Summary(pl.UTF-8):	Rozszerzenie Sphinksa do łączenia z zewnętrzną dokumentacją API z Doxygena
Name:		python3-sphinxcontrib-doxylink
Version:	1.13.0
Release:	1
License:	BSD
Group:		Development/Languages/Python
#Source0Download: https://pypi.org/simple/sphinxcontrib-doxylink/
Source0:	https://files.pythonhosted.org/packages/source/s/sphinxcontrib-doxylink/sphinxcontrib_doxylink-%{version}.tar.gz
# Source0-md5:	1d45bfbfba007b3af8361ef677996d02
URL:		https://pypi.org/project/sphinxcontrib-doxylink/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python3-Sphinx >= 0.6
Requires:	python3-modules
Requires:	python3-pyparsing
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Sphinx extension to link to external Doxygen API documentation.

%description -l pl.UTF-8
Rozszerzenie Sphinksa do łączenia z zewnętrzną dokumentacją API z
Doxygena.

%prep
%setup -q -n sphinxcontrib_doxylink-%{version}

%build
%py3_build_pyproject

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.rst
%dir %{py3_sitescriptdir}/sphinxcontrib
%{py3_sitescriptdir}/sphinxcontrib/doxylink
%{py3_sitescriptdir}/sphinxcontrib_doxylink-%{version}.dist-info
