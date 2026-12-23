from database.database import engine
from sqlalchemy import text

# all customer
"""
with engine.connect() as connection:
    connection.execute(text("DELETE FROM ledger_accounts"))
    connection.commit()
"""
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM ledger_accounts")
    )
    for row in result:
        print(row)

# all accounts
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM ledger_entries")
    )
    for row in result:
        print(row)
'''
# all transaction
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM transactions")
    )
    for row in result:
        print(row)

with engine.connect() as connection:
    result = connection.execute(
        text("PRAGMA index_list('customers')")
    )
    for row in result:
        print(row)

with engine.connect() as connection:
    result = connection.execute(
        text("PRAGMA index_info('ix_customers_email')")
    )
    for row in result:
        print(row)

from database import engine
from sqlalchemy import text

with engine.connect() as connection:

    result = connection.execute(
        text("""
            EXPLAIN QUERY PLAN
            SELECT * FROM customers
            WHERE email = 'ab@com'
        """)
    )

    for row in result:
        print(row)

with engine.connect() as connection:

    result = connection.execute(
        text("""
            EXPLAIN QUERY PLAN
            SELECT * FROM customers
            WHERE name = 'ab'
        """)
    )

    for row in result:
        print(row)

with engine.connect() as connection:
    result = connection.execute(
        text("PRAGMA table_info('customers')")
    )
    for row in result:
        print(row)
"""
with engine.connect() as connection:
    connection.execute(text("DELETE FROM alembic_version"))
    connection.commit()"""

with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM alembic_version")
    )
    for row in result:
        print(row)

'''