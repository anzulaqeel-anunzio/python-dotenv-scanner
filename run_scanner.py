# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from scanner.core import DotenvScanner

def main():
    parser = argparse.ArgumentParser(description="Dotenv Secret Scanner")
    parser.add_argument("path", help="Directory or file to scan (defaults to current dir)", nargs='?', default=".")
    parser.add_argument("--ignore-errors", action="store_true", help="Don't exit with error code if secrets found")

    args = parser.parse_args()
    
    path = os.path.abspath(args.path)
    
    if os.path.isfile(path):
        results = {}
        issues, error = DotenvScanner.scan_file(path)
        if error:
            results[path] = [{'error': error}]
        elif issues:
            results[path] = issues
    elif os.path.isdir(path):
        results = DotenvScanner.scan_directory(path)
    else:
        print(f"Error: Path '{path}' not found.")
        sys.exit(1)

    if not results:
        print("No issues found. Safe!")
        sys.exit(0)

    found_secrets = False
    print("Potential secrets found:\n")
    for file_path, issues in results.items():
        print(f"File: {file_path}")
        for issue in issues:
            if 'error' in issue:
                print(f"  Error: {issue['error']}")
            else:
                found_secrets = True
                print(f"  [Line {issue['line']}] {issue['key']} = *** (Reason: {issue['reason']})")
        print("")

    if found_secrets and not args.ignore_errors:
        sys.exit(1)

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
