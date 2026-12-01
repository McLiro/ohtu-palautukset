import unittest

from player import Player
from query_parser import parse_query
from statistics import Statistics


class _InMemoryPlayerReader:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


class QueryParserAtomicTests(unittest.TestCase):
    def setUp(self):
        self.player = Player("Test Player", "NYR", 12, 4)

    def test_team_equality(self):
        self.assertTrue(parse_query("team = NYR").test(self.player))
        self.assertFalse(parse_query("team = BOS").test(self.player))

    def test_at_least_predicate(self):
        self.assertTrue(parse_query("goals >= 12").test(self.player))
        self.assertFalse(parse_query("goals >= 13").test(self.player))

    def test_fewer_than_predicate(self):
        self.assertTrue(parse_query("goals < 13").test(self.player))
        self.assertFalse(parse_query("goals < 12").test(self.player))

    def test_supported_numeric_attributes(self):
        self.assertTrue(parse_query("assists >= 4").test(self.player))
        self.assertTrue(parse_query("points >= 16").test(self.player))

    def test_and_combines_predicates(self):
        query = parse_query(" team = NYR   AND goals >= 10 and goals < 20 ")

        self.assertTrue(query.test(self.player))
        self.assertFalse(query.test(Player("Test Player", "NYR", 20, 4)))
        self.assertFalse(query.test(Player("Test Player", "BOS", 12, 4)))

    def test_and_has_precedence_over_or(self):
        query = parse_query("team = NYR OR team = BOS and goals >= 10")

        self.assertTrue(query.test(Player("Test Player", "NYR", 0, 0)))
        self.assertTrue(query.test(Player("Test Player", "BOS", 10, 0)))
        self.assertFalse(query.test(Player("Test Player", "BOS", 9, 0)))

    def test_invalid_queries_raise_value_error(self):
        invalid_queries = (
            "",
            "unknown >= 3",
            "goals = 3",
            "goals > 3",
            "team = NYR and",
            "goals >= 2.5",
        )

        for query in invalid_queries:
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse_query(query)

    def test_query_matches_statistics_players(self):
        players = [
            Player("First", "NYR", 15, 2),
            Player("Second", "NYR", 20, 1),
            Player("Third", "BOS", 15, 3),
        ]
        statistics = Statistics(_InMemoryPlayerReader(players))

        matching_players = statistics.matches(
            parse_query("team = NYR and goals >= 10 and goals < 20")
        )

        self.assertEqual(["First"], [player.name for player in matching_players])


if __name__ == "__main__":
    unittest.main()