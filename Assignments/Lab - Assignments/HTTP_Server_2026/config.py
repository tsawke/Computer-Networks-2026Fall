"""Framework defaults; command-line arguments take precedence."""
LISTEN_HOST = "0.0.0.0"
LISTEN_PORT = 8080
SERVER_ROOT = "./data"
HEADER_LIMIT = 8 * 1024
BODY_LIMIT = 64 * 1024
# Development protection against idle clients, not a formal OJ time limit.
CLIENT_TIMEOUT = 10.0
