"""Yerel proje kayıtları için sınırlı alan kontrolü."""
import argparse
import csv
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

SCHEMAS = Path(__file__).resolve().parents[1] / 'schemas'


def reject_constant(_):
    raise ValueError('Geçersiz JSON sayısı')


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('Tekrarlı JSON alanı')
    return result


def read_json(stream):
    return json.load(stream, parse_float=Decimal, parse_constant=reject_constant,
                     object_pairs_hook=unique_fields)


def check(row, schema, number):
    if not isinstance(row, dict):
        raise ValueError(f'{number}: nesne bekleniyor')
    for key in schema['required']:
        rule = schema['properties'][key]
        value = row.get(key)
        expected = {'string': str, 'integer': int, 'array': list}[rule['type']]
        valid = type(value) is expected
        # JSON Schema accepts integral decimal numbers such as 1.0.
        if expected is int and isinstance(value, Decimal):
            valid = value == value.to_integral_value()
        if not valid or ('enum' in rule and value not in rule['enum']):
            raise ValueError(f'{number}: eksik veya geçersiz alan: {key}')
        if expected is list and not all(isinstance(v, str) for v in value):
            raise ValueError(f'{number}: {key} metin dizisi olmalı')


def validate(kind, path):
    name = 'project_state' if kind == 'state' else 'translation_queue'
    schema = json.loads((SCHEMAS / f'{name}.schema.json').read_text(encoding='utf8'))
    with path.open(encoding='utf-8-sig', newline='') as stream:
        if kind == 'state':
            return check(read_json(stream), schema, 1)
        item = schema['items']
        if path.suffix.lower() == '.csv':
            rows = csv.DictReader(stream, strict=True)
            fields = rows.fieldnames or []
            if len(set(fields)) != len(fields) or set(item['required']) - set(fields):
                raise ValueError('Eksik veya tekrarlı CSV başlığı')
            for number, row in enumerate(rows, 2):
                if None in row or None in row.values():
                    raise ValueError(f'{number}: sütun sayısı hatalı')
                row['priority'] = int(row['priority'])
                row['dependencies'] = json.loads(row['dependencies'])
                check(row, item, number)
        else:
            rows = read_json(stream)
            if not isinstance(rows, list):
                raise ValueError('Kuyruk dizi olmalı')
            for number, row in enumerate(rows, 1):
                check(row, item, number)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind', choices=['state', 'queue'])
    parser.add_argument('path', type=Path)
    args = parser.parse_args()
    try:
        validate(args.kind, args.path)
    except InvalidOperation:
        parser.error('Geçersiz sayı')
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
