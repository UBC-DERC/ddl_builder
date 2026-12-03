from ddl_builder import Index
import pytest

@pytest.fixture
def btree_index():
    return Index(name="idx_name",
                 type="btree",
                 comment="",
                 columns=["name"],
                 ddl="CREATE INDEX idx_name ON users (name);")

@pytest.fixture
def btree_index_with_comment():
    return Index(name="idx_name",
                 type="btree",
                 comment="This is an index.",
                 columns=["name"],
                 ddl="CREATE INDEX idx_name ON users (name);")


def test_index_clause(btree_index):
    expected_clause = 'CREATE INDEX "idx_name" ON "schema"."users" USING btree ("name")'
    assert btree_index.index_clause(schema="schema", table="users").as_string() == expected_clause

def test_index_with_comment(btree_index_with_comment):
    expected_index = 'CREATE INDEX "idx_name" ON "schema"."users" USING btree ("name")'
    expected_comment = 'COMMENT ON INDEX "farm"."idx_name" IS \'This is an index.\''
    assert btree_index_with_comment.index_clause(schema="schema", table="users").as_string() == expected_index
    assert btree_index_with_comment.index_comments(schema="farm").as_string() == expected_comment
