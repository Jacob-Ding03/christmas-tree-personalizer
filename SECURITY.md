# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| 1.x | ✅ |

## Reporting a Vulnerability

Please **do not** open a public issue for security problems.

Report vulnerabilities privately through GitHub:

1. Open the **Security** tab of this repository.
2. Click **Report a vulnerability** (privately reported to the maintainer).
3. Include the affected file or option, reproduction steps, and the impact.

You can expect an initial response within a few days. Once the report is
confirmed, a fix will be prepared and a security advisory will be published
when appropriate.

## Scope and Design Notes

- The generator is a local, standard-library-only Python script. It has no
  server component, no account system, and does not collect or transmit data.
- The generated HTML page is a static file. By default it loads web fonts from
  Google Fonts; running the script with `--offline` embeds the Latin fonts
  into the file so the page needs no network access.
- The script validates that all four injection anchors appear exactly once
  before writing, escapes the name for JavaScript and HTML contexts, and
  sanitizes characters that are illegal in file names.
- Do not commit tokens, credentials, or personal information. GitHub Actions
  are limited to the permissions declared in `.github/workflows/ci.yml`.
