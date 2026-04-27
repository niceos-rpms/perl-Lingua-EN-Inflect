Name:           perl-Lingua-EN-Inflect
Version:        1.905
Release:        1%{?dist}
Summary:        Convert singular to plural, select "a" or "an"
Summary(ru):    Английские инфлекции: plural и a/an

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Lingua-EN-Inflect
Source0:        https://cpan.metacpan.org/authors/id/D/DC/DCONWAY/Lingua-EN-Inflect-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Carp)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(Test::More)
BuildRequires:  perl(strict)
BuildRequires:  perl(vars)
BuildRequires:  perl(warnings)

Requires:       perl(Carp)

%description
Lingua::EN::Inflect provides routines for inflecting English words and short
phrases, including singular/plural transformations and selecting "a" or "an".

%description -l ru
Lingua::EN::Inflect — модуль для преобразований английских слов и коротких
фраз: формирование множественного числа, выбор правильного артикля «a» или «an»
и другие полезные инфлекции.

%prep
%setup -q -n Lingua-EN-Inflect-%{version}

# RU: В апстриме иногда встречаются лишние exec-биты на документации/модуле — снимаем,
# RU: чтобы не раздувать автозависимости по «исполняемым» файлам.
# EN: Upstream sometimes ships extra executable bits on docs/module files — drop them
# EN: to avoid pulling unintended dependencies for "executable" files.
chmod -c -x Changes lib/Lingua/EN/Inflect.pm 2>/dev/null || :

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%{__rm} -rf %{buildroot}

%{__make} pure_install DESTDIR=%{buildroot}

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test

%files -f %{name}.files
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.905-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
