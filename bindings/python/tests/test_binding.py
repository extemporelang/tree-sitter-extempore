from unittest import TestCase

from tree_sitter import Language, Parser, Query, QueryCursor

import tree_sitter_extempore


class TestLanguage(TestCase):
    def test_can_load_grammar(self):
        Parser(Language(tree_sitter_extempore.language()))

    def test_the_highlights_query_captures_a_form(self):
        language = Language(tree_sitter_extempore.language())
        tree = Parser(language).parse(b'(define x:i64 "one") ; two')
        query = Query(language, tree_sitter_extempore.HIGHLIGHTS_QUERY)
        captured = {
            (name, node.text.decode())
            for _, captures in QueryCursor(query).matches(tree.root_node)
            for name, nodes in captures.items()
            for node in nodes
        }
        self.assertLessEqual(
            {
                ("keyword", "define"),
                ("type", ":i64"),
                ("string", '"one"'),
                ("comment.line", "; two"),
            },
            captured,
        )
