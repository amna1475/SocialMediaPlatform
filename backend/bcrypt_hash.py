from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

users = [
    "alice", "bob", "charlie", "david", "emma", "fiona", "george", "hannah",
    "ian", "jane", "kevin", "laura", "mike", "nina", "oscar", "paula",
    "quentin", "rachel", "steve", "tina", "uma", "victor", "wendy",
    "xander", "yara", "zane", "liam", "mia"
]

print("\n--- USERS ---\n")
for u in users:
    password = f"{u}@123"
    hashed = pwd_context.hash(password)
    print(f"{u} | password: {password}")
    print(f"hash: {hashed}\n")

