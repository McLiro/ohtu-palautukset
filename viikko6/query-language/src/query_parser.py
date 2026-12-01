import re

from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(r">=|=|<|[A-Za-z_][A-Za-z0-9_]*|\d+")
_NUMERIC_ATTRIBUTES = {"goals", "assists", "points"}


def parse(text):
    tokens = _tokenize(text)
    parser = _QueryParser(tokens)
    query = parser.parse_or()

    if parser.has_more_tokens():
        raise ValueError("Unexpected token in query")

    return query.build()


def _tokenize(text):
    if not isinstance(text, str):
        raise ValueError("Query must be a string")

    tokens = []
    position = 0
    while position < len(text):
        if text[position].isspace():
            position += 1
            continue

        match = _TOKEN_PATTERN.match(text, position)
        if match is None:
            raise ValueError(f"Invalid character at position {position}")

        tokens.append(match.group())
        position = match.end()

    if not tokens:
        raise ValueError("Query cannot be empty")

    return tokens


class _QueryParser:
    def __init__(self, tokens):
        self._tokens = tokens
        self._position = 0

    def has_more_tokens(self):
        return self._position < len(self._tokens)

    def _consume(self):
        if not self.has_more_tokens():
            raise ValueError("Unexpected end of query")

        token = self._tokens[self._position]
        self._position += 1
        return token

    def _is_next_keyword(self, keyword):
        return (
            self.has_more_tokens()
            and self._tokens[self._position].lower() == keyword
        )

    def parse_and(self):
        builder = QueryBuilder()
        builder = self._append_predicate(builder)

        while self._is_next_keyword("and"):
            self._consume()
            builder = self._append_predicate(builder)

        return builder

    def parse_or(self):
        query = self.parse_and()
        groups = [query.build()]

        while self._is_next_keyword("or"):
            self._consume()
            groups.append(self.parse_and().build())

        if len(groups) > 1:
            return QueryBuilder().one_of(*groups)

        return query

    def _append_predicate(self, builder):
        attribute = self._consume()
        operator = self._consume()
        value = self._consume()

        if attribute == "team":
            if operator != "=" or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", value):
                raise ValueError("Team queries must use 'team = TEAM'")

            builder = builder.plays_in(value)
            return builder

        if attribute not in _NUMERIC_ATTRIBUTES:
            raise ValueError(f"Unknown numeric attribute: {attribute}")
        if not value.isdigit():
            raise ValueError("Numeric query values must be non-negative integers")

        number = int(value)
        if operator == ">=":
            builder = builder.has_at_least(number, attribute)
            return builder
        if operator == "<":
            builder = builder.has_fewer_than(number, attribute)
            return builder

        raise ValueError(f"Unsupported operator for {attribute}: {operator}")