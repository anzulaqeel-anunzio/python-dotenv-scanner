# Dotenv Secret Scanner

A security compliance linter that scans `.env` files for potentially exposed secrets. It checks if keys like `PASSWORD`, `SECRET`, or `TOKEN` contain values that appear to be real secrets rather than placeholders.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Recursive Scanning**: Scans a directory for all `.env*` files.
*   **Heuristic Detection**: Detects potentially unsafe values while ignoring common placeholders like `example` or `changeme`.
*   **CI/CD Ready**: Exits with a non-zero status code if secrets are found.

## Usage

```bash
python run_scanner.py [path]
```

### Examples

**1. Scan Current Directory**
```bash
python run_scanner.py
```

**2. Scan Specific File**
```bash
python run_scanner.py .env.production
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
