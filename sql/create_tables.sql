CREATE TABLE IF NOT EXISTS crypto (
    id TEXT PRIMARY KEY,
    symbol TEXT,
    name TEXT,
    price FLOAT,
    market_cap FLOAT,
    volume FLOAT
);
