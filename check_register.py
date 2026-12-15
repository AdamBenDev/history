#!/usr/bin/env python3
"""Check a historical source register offline. Python 3.9+, standard library.

Usage: python3 check_register.py sources.csv
Use --template to allow a file containing just the required header.
The checker reads one UTF-8 CSV. It never opens links or writes to the input.
"""
import argparse
import csv
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

FIELDS = 'source_id reference locator access evidence unit uncertainty rights stable_url'.split()
ACCESS = {'original','facsimile','edition','catalogue','secondary','unseen'}
EVIDENCE = {'attested','editorial','inferred','unknown'}
RIGHTS = {'unknown','restricted','permission','open','public-domain'}


def validate(path, template=False):
    errors, seen, count = [], set(), 0
    with Path(path).open('r',encoding='utf-8-sig',newline='') as f:
        rows=csv.DictReader(f,strict=True)
        if rows.fieldnames!=FIELDS:
            return 0, ['expected header '+','.join(FIELDS)]
        for row in rows:
            count+=1
            def issue(message):
                errors.append(f'line {rows.line_num} — {message}')
            if None in row or any(v is None for v in row.values()):
                issue('wrong number of fields')
                continue
            values={k:v.strip() for k,v in row.items()}
            for field in FIELDS[:-1]:
                if not values[field]: issue(f'{field} is required')
            key=values['source_id']
            if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_.-]*',key):issue('invalid source_id')
            if key in seen:issue('duplicate source_id')
            seen.add(key)
            for field,allowed in (('access',ACCESS),('evidence',EVIDENCE),('rights',RIGHTS)):
                if values[field] not in allowed:issue(f'invalid {field}')
            if values['access']=='unseen' and values['evidence']!='unknown':
                issue('unseen sources require evidence=unknown')
            link=values['stable_url']
            if link:
                try:
                    url=urlsplit(link)
                    if (url.scheme not in ('https','http') or not url.hostname or url.username is not None
                            or url.password is not None or re.search(r'\s',link)):
                        issue('use a persistent public HTTP(S) URL or leave stable_url blank')
                    _=url.port
                except ValueError:issue('invalid stable_url')
    if not count and not template:errors.append('no source entries')
    return count,errors


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('register',type=Path)
    p.add_argument('--template',action='store_true',help='allow the empty form')
    a=p.parse_args()
    try:count,errors=validate(a.register,a.template)
    except (OSError,csv.Error,UnicodeError) as exc:
        print(f'Unable to read a UTF-8 CSV ({type(exc).__name__}).',file=sys.stderr)
        return 2
    for error in errors:print(error,file=sys.stderr)
    print(f'Entries checked: {count}. Structural errors: {len(errors)}.')
    return int(bool(errors))

if __name__=='__main__':raise SystemExit(main())
