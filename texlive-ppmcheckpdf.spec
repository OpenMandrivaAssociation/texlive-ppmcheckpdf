%global tl_name ppmcheckpdf
%global tl_revision 74165
%global tl_bin_links ppmcheckpdf:%{_texmfdistdir}/scripts/ppmcheckpdf/ppmcheckpdf.lua

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2025A
Release:	%{tl_revision}.1
Summary:	Convert PDF to PNG and compare PNG files after l3build
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/support/ppmcheckpdf
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/ppmcheckpdf.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/ppmcheckpdf.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(ppmcheckpdf.bin)
Provides:	texlive(%{tl_name}) = %{tl_revision}
Provides:	texlive(%{tl_name}.bin) = %{tl_revision}
Provides:	texlive-%{tl_name}.bin = %{EVRD}

%description
The build system l3build normally writes the contents of some boxes from
.lvt files into corresponding .tlg files. Sometimes a dependent package
adds e.g. the command \kern0pt, so that test files fail, even if the PDF
files look the same as before and are still correct. The ppmcheckpdf
tool offers an alternative option for regression testing: instead of
printing the contents of boxes in .lvt files, PDF files are converted to
PNG files and you can compare the PNG files after l3build has finished
its work.

