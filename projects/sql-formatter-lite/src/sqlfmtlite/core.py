"""Pure stdlib lightweight SQL formatter."""

from __future__ import annotations

import re

_MAJOR_CLAUSES = (
    "INNER JOIN",
    "LEFT JOIN",
    "RIGHT JOIN",
    "FULL JOIN",
    "GROUP BY",
    "ORDER BY",
    "SELECT",
    "FROM",
    "WHERE",
    "HAVING",
    "LIMIT",
    "OFFSET",
    "JOIN",
    "UNION",
    "VALUES",
    "SET",
)

_KEYWORDS = {
    "select",
    "from",
    "where",
    "group",
    "by",
    "having",
    "order",
    "limit",
    "offset",
    "inner",
    "left",
    "right",
    "full",
    "outer",
    "join",
    "on",
    "as",
    "and",
    "or",
    "not",
    "in",
    "is",
    "null",
    "union",
    "all",
    "distinct",
    "insert",
    "into",
    "values",
    "update",
    "set",
    "delete",
    "asc",
    "desc",
}

_SPLIT_LITERALS_RE = re.compile(r"('(?:''|[^'])*')")
_WORD_RE = re.compile(r"\b([A-Za-z_][A-Za-z0-9_]*)\b")
_CLAUSE_RE = re.compile(
    r"\s+\b(" + "|".join(re.escape(c) for c in _MAJOR_CLAUSES) + r")\b",
    re.IGNORECASE,
)


def _format_statement(stmt: str, uppercase_keywords: bool) -> str:
    parts = _SPLIT_LITERALS_RE.split(stmt.strip())
    processed: list[str] = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            processed.append(part)
            continue
        collapsed = re.sub(r"\s+", " ", part)
        if uppercase_keywords:
            collapsed = _WORD_RE.sub(
                lambda m: m.group(1).upper() if m.group(1).lower() in _KEYWORDS else m.group(1),
                collapsed,
            )
        collapsed = _CLAUSE_RE.sub(lambda m: "\n" + m.group(1).upper() if uppercase_keywords else "\n" + m.group(1), collapsed)
        processed.append(collapsed)
    return "".join(processed).strip()


def format_sql(sql: str, uppercase_keywords: bool = True) -> dict:
    """Format one or more SQL statements separated by semicolons."""
    if not sql.strip():
        raise ValueError("sql must not be empty")

    raw_statements = [s for s in sql.split(";") if s.strip()]
    formatted_stmts = [_format_statement(s, uppercase_keywords) for s in raw_statements]
    formatted = ";\n\n".join(formatted_stmts)
    if sql.rstrip().endswith(";"):
        formatted += ";"

    return {
        "formatted": formatted,
        "line_count": len(formatted.splitlines()),
        "statement_count": len(formatted_stmts),
    }
