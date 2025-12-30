# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import os
import re

class DotenvScanner:
    SENSITIVE_KEYWORDS = [
        'API', 'KEY', 'SECRET', 'TOKEN', 'PASSWORD', 'PWD', 'AUTH', 'CREDENTIAL', 'PRIVATE'
    ]

    @staticmethod
    def is_sensitive_key(key):
        key = key.upper()
        return any(keyword in key for keyword in DotenvScanner.SENSITIVE_KEYWORDS)

    @staticmethod
    def is_potential_secret(value):
        value = value.strip()
        if not value:
            return False
        # Ignore obvious placeholders
        if re.search(r'example|placeholder|change_me|your_|xxx', value, re.IGNORECASE):
            return False
        # Ignore boolean/numbers often safe
        if value.lower() in ['true', 'false', '0', '1']:
            return False
        # Heuristic: verify length or complexity? 
        # For now, just assume any non-placeholder value for a sensitive key is a risk.
        return True

    @staticmethod
    def scan_file(filepath):
        issues = []
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line or line.startswith('#'):
                        continue
                    
                    if '=' in line:
                        key, val = line.split('=', 1)
                        key = key.strip()
                        val = val.strip()
                        
                        if DotenvScanner.is_sensitive_key(key):
                            if DotenvScanner.is_potential_secret(val):
                                issues.append({
                                    'line': line_num,
                                    'key': key,
                                    'reason': 'Sensitive key has a potentially real value.'
                                })
        except Exception as e:
            return None, str(e)
            
        return issues, None

    @staticmethod
    def scan_directory(directory):
        results = {}
        for root, dirs, files in os.walk(directory):
            # Skip node_modules and .git
            if 'node_modules' in dirs: dirs.remove('node_modules')
            if '.git' in dirs: dirs.remove('.git')
            
            for file in files:
                if file.startswith('.env'):
                    path = os.path.join(root, file)
                    issues, error = DotenvScanner.scan_file(path)
                    if error:
                        results[path] = [{'error': error}]
                    elif issues:
                        results[path] = issues
        return results

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
