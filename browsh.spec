Summary:	browsh browser
Summary(pl.UTF-8):	Przeglądarka www browsh
Name:		browsh
Version:	1.8.3
Release:	1
License:	LGPL-2.1
Group:		X11/Applications
Source0:	https://github.com/browsh-org/browsh/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	5921ec2d76dd75057ba3677800bf9128
Source1:	https://github.com/browsh-org/browsh/releases/download/v%{version}/%{name}-%{version}.xpi
# Source1-md5:	1bea350af4ee7df1a1bc870cb51badb3
URL:		https://www.brow.sh/
BuildRequires:	golang >= 1.3.1
BuildRequires:	npm
Requires:	firefox
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		_enable_debug_packages 0
%define		gobuild(o:) go build -asmflags "all=-trimpath=${GOPATH}" -gcflags "all=-trimpath=${GOPATH}" -ldflags "${LDFLAGS:-}  -B 0x$(head -c20 /dev/urandom|od -An -tx1|tr -d ' \\n')" -a -v -x %{?**}
%define		gopath		%{_libdir}/golang
%define		import_path	github.com/browsh-org/%{name}

%description
Browsh is a purely text-based browser that can run in most TTY
terminal environments and in any browser. The terminal client is
currently more advanced than the browser client.

%description -l pl.UTF-8
Browsh jest tekstową przeglądarką www, która może być uruchomiona w
większości terminali i w dowolnej przeglądarce desktopowej. Klient
terminalowy jest obecnie bardziej zaawansowany niż klient
przeglądarkowy.

%prep
%setup -q
cw=$(pwd)
export GOPATH=$cw/go
mkdir -p $GOPATH
interfacer="${GOPATH}/src/github.com/browsh-org/%{name}/interfacer"
mkdir -p "${GOPATH}/src/github.com/browsh-org/%{name}"
rm -rf ${interfacer}
ln -sf  "../../../../../interfacer" "${interfacer}"
cp %SOURCE1 "${interfacer}/src/%{name}/%{name}.xpi"

%build
cw=$(pwd)
export GOPATH=$cw/go
interfacer="${GOPATH}/src/github.com/browsh-org/%{name}/interfacer"
cd "$interfacer"
local webextension="src/browsh/browsh.xpi"
%gobuild -o %{name} ./cmd/browsh

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_bindir}
cp -p interfacer/%{name} $RPM_BUILD_ROOT%{_bindir}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md SETUP_DEV_LINUX.md SETUP_DEV_OSX.md SETUP_DEV_WIN.md
%attr(755,root,root) %{_bindir}/browsh
