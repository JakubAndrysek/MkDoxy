# MkDoxy

**[MkDoxy](https://mkdoxy.kubaandrysek.cz/)** plugin for **[MkDocs](https://www.mkdocs.org/)** generates API documentation based on **[Doxygen](https://www.doxygen.nl)** comments and **[code snippets](/intro)** in your markdown files.

<p align="center">
<a href="https://hit.kubaandrysek.cz/?url=https%3A%2F%2Fgithub.com%2FJakubAndrysek%2FMkDoxy%3Fsource%3Dhome&chart=true"><img src="https://hit.kubaandrysek.cz/?url=https%3A%2F%2Fgithub.com%2FJakubAndrysek%2FMkDoxy%3Fsource%3Dhome"/></a>
<a href="https://github.com/JakubAndrysek/MkDoxy/blob/main/LICENSE" target="_blank"><img src="https://img.shields.io/github/license/JakubAndrysek/MkDoxy?style=flat-square"></a>
<a href="https://github.com/JakubAndrysek/MkDoxy/releases" target="_blank"><img src="https://img.shields.io/github/v/release/JakubAndrysek/MkDoxy?style=flat-square"></a>
<a href="https://github.com/JakubAndrysek/MkDoxy/stargazers" target="_blank"><img src="https://img.shields.io/github/stars/JakubAndrysek/MkDoxy?style=flat-square"></a>
<a href="https://github.com/JakubAndrysek/MkDoxy/forks" target="_blank"><img src="https://img.shields.io/github/forks/JakubAndrysek/MkDoxy?style=flat-square"></a>
<a href="https://github.com/JakubAndrysek/MkDoxy/issues" target="_blank"><img src="https://img.shields.io/github/issues/JakubAndrysek/MkDoxy?style=flat-square"></a>
<a href="https://github.com/JakubAndrysek/MkDoxy/discussions" target="_blank"><img src="https://img.shields.io/github/discussions/JakubAndrysek/MkDoxy?style=flat-square"></a>
<a href="https://www.pepy.tech/projects/mkdoxy" target="_blank"><img src="https://static.pepy.tech/badge/mkdoxy"></a>
</p>

> **🤝 Looking for a maintainer**
>
> MkDoxy has been quiet lately — I no longer have the time to give it the care it deserves, and I'd love for it to stay alive and keep helping people.
> If you use MkDoxy and would like to take part in its day-to-day maintenance (triaging issues, reviewing PRs, shipping releases), I'd be happy to hear from you.
> Improving the automated test suite would be a great way to start.
>
> The MkDocs ecosystem is also in flux (see [MkDocs 2.0, ProperDocs, Zensical](https://fpgmaas.com/blog/collapse-of-mkdocs/)), so the project's future direction is open for discussion.
>
> Interested? Open a [discussion](https://github.com/JakubAndrysek/MkDoxy/discussions/160) or email **email@kubaandrysek.cz**
> and tell me a bit about yourself and your experience with open source.
>
> Some features may not work properly. More information in [Discussions](https://github.com/JakubAndrysek/MkDoxy/discussions) and [Issues](https://github.com/JakubAndrysek/MkDoxy/issues).
---

## [Online Demo](https://jakubandrysek.github.io/MkDoxy-demo/) and [Demo source-code ](https://github.com/JakubAndrysek/MkDoxy-demo)

---

**[Feature List](#feature-list)** - **[Installation](#installation)** - **[Quick start](#quick-start)**

## Feature List
- **[Easy to use](#quick-start):**: Just add `mkdoxy` to your `mkdocs.yml` and configure the path to your source code.
- **[Code snippets](https://mkdoxy.kubaandrysek.cz/snippets/)**: Generate code snippets in place of your standard Markdown documentation.
- **[Multiple projects](https://mkdoxy.kubaandrysek.cz/usage/#multiple-projects)**: Support for multiple projects in one documentation (e.g. C++ and Python).
- **[Multiple source directories](https://mkdoxy.kubaandrysek.cz/usage/)**: Configure multiple source directories in one project.
- **[Images and diagrams](https://mkdoxy.kubaandrysek.cz/usage/images-and-diagrams/)**: Include image assets in generated API pages; explore native Doxygen diagram examples and their tool requirements.
- **[Custom Jinja templates](https://mkdoxy.kubaandrysek.cz/usage/#custom-jinja-templates)**: Define custom Jinja templates for rendering Doxygen documentation.
- **[Custom Doxygen configuration](https://mkdoxy.kubaandrysek.cz/usage/#custom-doxygen-configuration)**: Specify custom Doxygen configuration for each project.

## Installation
Starting with the next release, MkDoxy requires Python 3.10 or newer and a
separate Doxygen installation. Python 3.10 and 3.11 remain compatible; use an
upstream-maintained interpreter where possible. Python 3.9 users must stay on a
compatible published release.

Install the plugin using pip from [PyPI](https://pypi.org/project/mkdoxy/):

```bash
pip install mkdoxy
```
Development version with all dependencies:
```bash
python -m pip install "mkdoxy[dev]"
```

Install from source:
```bash
pip install git+https://github.com/JakubAndrysek/MkDoxy.git
```

## Quick start

`mkdocs.yml`:
```yaml
site_name: "My MkDoxy documentation"

theme:
  name: material

plugins:
  - search
  - mkdoxy:
      projects:
        myProjectCpp: # name of project must be alphanumeric + numbers (without spaces)
          src-dirs: path/to/src/project1 # path to source code (support multiple paths separated by space) => INPUT
          full-doc: True # if you want to generate full documentation
          doxy-cfg: # standard doxygen configuration (key: value)
            FILE_PATTERNS: "*.cpp *.h*" # specify file patterns to filter out
            RECURSIVE: True # recursive search in source directories
```

## Contributing
Pull requests are welcome. See the [contributing guide](https://github.com/JakubAndrysek/MkDoxy/blob/main/CONTRIBUTING.md)
for setup, testing and the review process, and follow the
[Code of Conduct](https://github.com/JakubAndrysek/MkDoxy/blob/main/CODE_OF_CONDUCT.md).
For major changes, please open an issue first to discuss what you want to change.
Report security vulnerabilities privately using the
[security policy](https://github.com/JakubAndrysek/MkDoxy/blob/main/SECURITY.md).

## Do You Enjoy MkDoxy or Does It Save You Time?
Then definitely consider:

- supporting me on GitHub Sponsors: [![](https://img.shields.io/static/v1?label=Sponsor&message=%E2%9D%A4&logo=GitHub&color=%23fe8e86)](https://github.com/sponsors/jakubandrysek)

## License

This project is licensed under the terms of the [MIT license](https://github.com/JakubAndrysek/MkDoxy/blob/main/LICENSE)
