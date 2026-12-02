# The Rust extension is built without DWARF, so the debugsource file list is empty.
%undefine _debugsource_packages

Name:		python-vcsgraph
Version:	0.3.3
Release:	1
Summary:	Graph algorithms for version control
License:	GPL-2.0-or-later
Group:		Development/Python
URL:		https://github.com/breezy-team/vcsgraph
Source0:	https://files.pythonhosted.org/packages/source/v/vcsgraph/vcsgraph-%{version}.tar.gz
Source1:	vcsgraph-%{version}-vendor.tar.xz
BuildSystem:	python
BuildRequires:	pkgconfig(python3)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(setuptools-rust)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	cargo
BuildRequires:	rust

%description
Graph algorithms for version control systems. Breezy uses the Rust
extension for ancestry and heads.

%prep
%autosetup -p1 -a1 -n vcsgraph-%{version}
mkdir -p .cargo
cat > .cargo/config.toml << 'EOF'
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%build
export CARGO_NET_OFFLINE=true
%py_build

%files
%{py_platsitedir}/vcsgraph
%{py_platsitedir}/vcsgraph-*.*-info
