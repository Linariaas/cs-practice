import json
import re

_INT_RE = re.compile(r"^[+-]?\d+$")
_FLOAT_RE = re.compile(r"^[+-]?\d+\.\d+$")


def csv_to_records(text: str) -> list[dict]:
    """CSV с заголовком -> список словарей. Значения остаются строками."""
    lines = [ln.strip() for ln in text.splitlines()]
    lines = [ln for ln in lines if ln]  # пустые строки пропускаем
    if not lines:
        return []
    header = [h.strip() for h in lines[0].split(",")]
    records = []
    for ln in lines[1:]:
        values = [v.strip() for v in ln.split(",")]
        records.append(dict(zip(header, values)))
    return records


def _convert(value: str):
    """Приводит строку к int / float / bool или оставляет строкой."""
    low = value.lower()
    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
        return False
    if _INT_RE.match(value):
        return int(value)
    if _FLOAT_RE.match(value):
        return float(value)
    return value

def parse_settings(lines: list[str]) -> dict:
    """Простой YAML: «ключ: значение», списки через «- », комментарии после #."""
    result = {}
    current_list = None  # список, в который сейчас добавляем элементы
    for raw in lines:
        line = raw.split("#", 1)[0].strip()  # убираем комментарий
        if not line:
            continue
        if line == "-" or line.startswith("- "):
            if current_list is not None:
                current_list.append(_convert(line[1:].strip()))
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value == "":
            current_list = []
            result[key] = current_list
        else:
            current_list = None
            result[key] = _convert(value)
    return result


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    """Дополняет записи данными из словаря extra по значению поля key.
    Поля самой записи важнее полей из справочника."""
    merged = []
    for row in rows:
        value = row.get(key)
        info = extra.get(value)
        if info is None and value is not None:
            info = extra.get(str(value))
        if info:
            merged.append({**info, **row})
        else:
            merged.append(dict(row))
    return merged


def records_to_json(records: list[dict]) -> str:
    """Список словарей -> JSON: отступ 2, ключи по алфавиту, кириллица как есть."""
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)

