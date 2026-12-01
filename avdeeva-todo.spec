Name: avdeeva-todo
Version: 1.1
Release: alt2
Summary: Task list for the terminal
License: MIT
Group: Office
BuildArch: noarch
Packager: Avdeeva <avdeeva@altlinux.org>
Source0: avdeeva-todo

%description
A simple task list with command-line operations and a dialog menu.

%install
install -D -m755 %SOURCE0 %buildroot%_bindir/%name

%files
%_bindir/%name

%changelog
* Tue Dec 01 2026 Avdeeva <avdeeva@altlinux.org> 1.1-alt2
- Add pending task count.

* Fri Nov 13 2026 Avdeeva <avdeeva@altlinux.org> 1.0-alt1
- Initial package.
