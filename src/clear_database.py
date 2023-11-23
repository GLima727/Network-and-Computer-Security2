from sqlalchemy import create_engine, MetaData

# Create a SQLite database file or connect to an existing one
engine = create_engine('sqlite:///databases/chef_lock.db', echo=True)  # Replace with your database file name

metadata = MetaData()
metadata.reflect(bind=engine)

metadata.drop_all(engine)
metadata.create_all(engine)