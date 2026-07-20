from backend.database.mongo import get_client
from pprint import pprint

client = get_client()
db = client['support_ai']
coll = db['messages']
for doc in coll.find({'session_id':'session-verify'}).sort('timestamp', 1):
    pprint(doc)
