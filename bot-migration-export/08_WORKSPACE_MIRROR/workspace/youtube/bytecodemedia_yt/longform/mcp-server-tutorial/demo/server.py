# server.py - MCP server over a SQLite notes DB (mcp 2.3.0)
import sqlite3
from mcp.server.mcpserver import MCPServer

DB = "notes.db"  # DEMO DB: local SQLite file
mcp = MCPServer("notes")

def db():
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS notes"
                "(id INTEGER PRIMARY KEY, title TEXT, body TEXT)")
    return con

@mcp.tool()
def search_notes(query: str, limit: int = 5) -> list[dict]:
    """Search my notes by keyword in the title or body."""
    q = f"%{query}%"
    rows = db().execute(
        "SELECT id, title, body FROM notes"
        " WHERE title LIKE ? OR body LIKE ? LIMIT ?",
        (q, q, limit)).fetchall()
    return [{"id": i, "title": t, "body": b} for i, t, b in rows]

@mcp.tool()
def add_note(title: str, body: str) -> dict:
    """Save a new note and return its id."""
    con = db()
    cur = con.execute(
        "INSERT INTO notes(title, body) VALUES (?, ?)", (title, body))
    con.commit()
    return {"id": cur.lastrowid, "title": title}

@mcp.resource("notes://count")
def note_count() -> str:
    """How many notes are stored."""
    return str(db().execute("SELECT COUNT(*) FROM notes").fetchone()[0])

if __name__ == "__main__":
    mcp.run()  # stdio transport by default
