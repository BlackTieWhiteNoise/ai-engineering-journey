
import tiktoken

encoding = tiktoken.get_encoding("o200k_base")


def count_tokens(text: str) -> int:
    return len(encoding.encode_ordinary(text))


samples = [
    "Hello world",
    "The database connection has failed.",
    "java.lang.OutOfMemoryError: Java heap space",
    "Ошибка подключения к базе данных",
    "SELECT * FROM inventory WHERE sku = '12345';",
    "2026-12-03T08:00:00Z ERROR inventory-service"
]

for text in samples:
    tokens = encoding.encode_ordinary(text)

    print(f"\nText: {text}")
    print(f"Characters: {len(text)}")
    print(f"Words: {len(text.split())}")
    print(f"Tokens: {len(tokens)}")
    print(f"Token IDs: {tokens}")

    print("Token bytes:", [
        encoding.decode_single_token_bytes(t)
        for t in tokens
    ])

    assert encoding.decode(tokens) == text

