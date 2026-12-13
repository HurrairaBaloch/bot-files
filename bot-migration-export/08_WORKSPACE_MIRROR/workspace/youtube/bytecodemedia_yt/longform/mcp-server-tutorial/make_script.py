import json
S=[]
def add(narr, **v): S.append({"narration": narr, **v})
SRV=open("demo/server.py").read().splitlines()
CLI=open("demo/client.py").read().splitlines()
def code(f, a, b, hl=()): # 1-based inclusive
    src = SRV if f=="server.py" else CLI
    return {"file": f, "start": a, "lines": src[a-1:b], "hl": list(hl)}
P=lambda s:["p",s]; O=lambda s:["o",s]; G=lambda s:["g",s]; R=lambda s:["r",s]; D=lambda s:["d",s]
RUN=[P("$ python client.py"), O("tools: ['search_notes', 'add_note']")]
SEARCH=[O("search_notes -> {\"result\": ["), G("  {\"id\": 2, \"title\": \"Redis eviction\","), G("   \"body\": \"maxmemory-policy allkeys-lru ...\"},"),
        G("  {\"id\": 4, \"title\": \"Redis TTL\","), G("   \"body\": \"set EX on cache keys, 300s\"}]}")]
ERR=[P("$ python -c \"from mcp.server.fastmcp"), P("    import FastMCP\""), R("ModuleNotFoundError: No module named"), R("'mcp.server.fastmcp'. This is mcp 2.x,"), R("where FastMCP was renamed to MCPServer")]
# 0 HOOK
add("Your A I can't see your data. Forty lines of Python fix that. A real M C P server, on the new Python S D K, two point three.",
    kind="hook", big=["MCP SERVER", "IN PYTHON"], sub="your AI can't see your data. fix it.", badge="mcp 2.3.0  |  SDK 2.x")
# 1 real result by 15s
add("Here is the real run. The client asks the server what tools it has: search notes and add note. Then it searches for redis, and real rows come back from SQLite.",
    kind="ide", arch=2, code=code("server.py",14,22,[14,15]), term=[P("$ python seed.py"),O("seeded 3 notes")]+RUN+[O("add_note -> {\"id\": 4, \"title\": \"Redis TTL\"}")]+SEARCH,
    tag="REAL OUTPUT, mcp 2.3.0")
# 2 old tutorials break
add("And if you followed an older tutorial, this is what you get now. Module not found, M C P dot server dot fast M C P. In version two of the S D K, FastMCP was renamed to MCPServer. Every tutorial written before that change breaks on line one.",
    kind="ide", arch=-1, code=code("server.py",1,6,[3]), term=ERR+[D(""),G("fix: from mcp.server.mcpserver"),G("     import MCPServer")], tag="SDK 2.x RENAME")
# 3 what MCP is
add("So what is M C P? The Model Context Protocol is a standard way for an A I app to call your code. The app runs an M C P client. Your code runs as an M C P server. They talk J SON R P C. The server says: here are my tools, and here is how to call them.",
    kind="arch", title="WHAT MCP ACTUALLY IS", boxes=["AI APP\n(MCP client)","JSON-RPC","MCP SERVER\n(your code)","SQLite\nnotes.db"], cues=[0.15,0.45,0.6,0.85])
# 4 three primitives
add("A server can expose three kinds of things. Tools, which the model can call, like search notes. Resources, which are read only data the app can load, like a note count. And prompts, which are reusable templates. Today we build two tools and one resource.",
    kind="cards", title="3 THINGS A SERVER EXPOSES", items=[("TOOLS","model calls them","search_notes, add_note"),("RESOURCES","read-only data","notes://count"),("PROMPTS","reusable templates","not used today")])
# 5 install
add("Setup takes one command. Make a virtual environment, then pip install M C P. Check the version: two point three point zero. If you see a one point something version, you are on the old A P I, and the code in this video will not import.",
    kind="ide", arch=-1, code=code("server.py",1,3,[3]), term=[P("$ python -m venv .venv"),P("$ source .venv/bin/activate"),P("$ pip install mcp"),P("$ pip show mcp | grep Version"),G("Version: 2.3.0")], tag="pip install mcp")
# 6 server object
add("Now the server. Import MCPServer from M C P dot server dot M C P server. Create it with a name, notes. That name is what clients see as the server info. Then a small helper opens the SQLite file and makes sure the table exists.",
    kind="ide", arch=2, code=code("server.py",1,12,[3,6,8,9]), term=[D("# server.py, top of file"),D("# DEMO DB: local SQLite file notes.db")], tag="DEMO DB: local SQLite")
# 7 tool decorator
add("Here is the first tool. One decorator, at M C P dot tool. The function name becomes the tool name. The type hints become the input schema. And the doc string becomes the description the model reads to decide when to call it. So write it like an instruction, not a comment.",
    kind="ide", arch=3, code=code("server.py",14,22,[14,15,16]), term=[D("decorator  -> registers the tool"),D("name       -> search_notes"),D("type hints -> input schema"),D("docstring  -> description")], tag="@mcp.tool()")
# 8 schema real
add("You can see that schema in the real output. Query is a required string. Limit is an integer with a default of five. I never wrote any J SON schema. The S D K generated it from the type hints.",
    kind="ide", arch=1, code=code("server.py",15,15,[15]), term=[P("$ python client.py"),O("schema: {\"query\": {\"title\": \"Query\","),G("  \"type\": \"string\"}, \"limit\": {\"default\": 5,"),G("  \"title\": \"Limit\", \"type\": \"integer\"}}")], tag="SCHEMA FROM TYPE HINTS")
# 9 SQL safety
add("Inside the tool, notice the question marks. The query goes in as a parameter, never pasted into the S Q L string. The model writes the arguments, so treat them like user input. Parameters keep it from turning into an S Q L injection.",
    kind="ide", arch=3, code=code("server.py",17,22,[19,20,21]), term=[R("NEVER: f\"... LIKE '%{query}%'\""),G("DO:    \" LIKE ?\", (q, q, limit)"),D(""),D("model-written args = user input")], tag="PARAMETERS, NOT f-strings")
# 10 add_note
add("The second tool writes. Add note takes a title and a body, inserts the row, commits, and returns the new I D. A tool that changes data deserves a careful description, because the model will call it whenever it thinks it should.",
    kind="ide", arch=3, code=code("server.py",24,31,[24,25,30,31]), term=[O("add_note -> {"),G("  \"id\": 4,"),G("  \"title\": \"Redis TTL\""),O("}")], tag="TOOL THAT WRITES")
# 11 resource
add("Then a resource. At M C P dot resource, with a U R I, notes colon slash slash count. It returns how many notes are stored. Resources are for data the app reads, not actions. One honest note: not every client supports resources yet, so check yours before you rely on them.",
    kind="ide", arch=2, code=code("server.py",33,36,[33]), term=[O("notes://count -> 4")], tag="RESOURCE: notes://count")
# 12 run stdio
add("Last line: M C P dot run. With no arguments it uses the standard input and output transport. The client starts the server as a child process and they swap J SON messages over the pipes. No port, no web server. For remote servers you would use streamable H T T P instead.",
    kind="ide", arch=1, code=code("server.py",38,39,[39]), term=[D("transport: stdio (default)"),D("client spawns: python server.py"),D("messages: JSON-RPC over stdin/stdout"),D(""),D("remote? transport=\"streamable-http\"")], tag="stdio TRANSPORT")
# 13 client connect
add("Now the client side. Stdio server parameters says how to start the server: python server dot py. Stdio client spawns it and gives us two streams. Client session wraps them, and initialize does the handshake.",
    kind="ide", arch=0, code=code("client.py",1,13,[6,9,10,11]), term=[D("1. spawn server process"),D("2. open read/write streams"),D("3. initialize handshake")], tag="CLIENT: stdio_client")
# 14 wire
add("That handshake is plain J SON R P C. I piped raw messages into the server myself. It answers with its capabilities, tools and resources and prompts, the protocol version it agreed on, and its name, notes.",
    kind="wire", title="REAL JSON-RPC FROM server.py", req='{"method":"initialize", "params":{"protocolVersion":"2025-11-25", ...}}',
    resp=['"capabilities": {"prompts", "resources", "tools"}', '"protocolVersion": "2025-11-25"', '"serverInfo": {"name": "notes"}'])
# 15 tools/call wire
add("And a tool call is just one more message. Method tools slash call, the tool name, and the arguments. The result carries the rows twice: as text content for the model, and as structured content your code can parse.",
    kind="wire", title="tools/call ON THE WIRE", req='{"method":"tools/call", "params":{"name":"search_notes", "arguments":{"query":"deploy"}}}',
    resp=['"content": [{"type": "text", "text": "{ id 1, Deploy checklist ... }"}]', '"isError": false', '"structuredContent": {"result": [{"id": 1, ...}]}'])
# 16 client calls
add("Back in Python, that is three lines. List tools. Call tool with a name and a dictionary of arguments. Read the structured content. Notice the snake case: structured content and input schema. In version one those were camel case, so old code fails here too.",
    kind="ide", arch=0, code=code("client.py",14,22,[14,19,20]), term=SEARCH, tag="v2: snake_case fields")
# 17 migration table
add("Here are the version two changes that will bite you first. FastMCP is now MCPServer. Fields are snake case. M C P error is now spelled with capital M C P. And transport settings like host and port moved off the constructor and onto run.",
    kind="table", title="SDK 1.x  vs  2.x (what breaks first)", rows=[("from mcp.server.fastmcp import FastMCP","from mcp.server.mcpserver import MCPServer"),("result.isError / inputSchema","result.is_error / input_schema"),("McpError","MCPError"),("FastMCP(\"x\", port=9000)","mcp.run(transport=..., port=9000)")])
# 18 connect to an AI app
add("To plug this into a real A I app, you give the app the same thing our client used: a command and arguments, python and the path to server dot py. The exact config file is different for every app, so follow its M C P docs. The server code does not change.",
    kind="arch", title="SAME SERVER, ANY MCP CLIENT", boxes=["AI APP\n(its MCP config)","command:\npython server.py","MCP SERVER\nnotes","SQLite\nnotes.db"], cues=[0.15,0.4,0.6,0.8])
# 19 safety
add("Before you ship it, three rules. Give tools the smallest power they need. A read only search is safer than a raw S Q L tool. Validate arguments, because the model writes them. And never return secrets, since whatever a tool returns goes straight into the model's context.",
    kind="cards", title="3 RULES BEFORE YOU SHIP", items=[("SMALL POWER","search, not raw SQL","least privilege"),("VALIDATE","model writes the args","treat as user input"),("NO SECRETS","output goes to the model","keys stay out")])
# 20 recap
add("Recap. pip install M C P, version two point three. Create an MCPServer. Decorate functions with tool and resource. Run it over standard I O. Connect with a client session, list tools, and call them. That is a working M C P server.",
    kind="cards", title="RECAP", items=[("1. INSTALL","pip install mcp","2.3.0"),("2. DECORATE","@mcp.tool / @mcp.resource","hints = schema"),("3. CONNECT","stdio_client + session","list + call")])
# 21 end
add("Grab the code, swap SQLite for your own data, and tell me in the comments what your first tool does. Next, watch why A I coding agents ship bugs to production, and subscribe for more real builds.",
    kind="end", big=["BUILD YOUR", "FIRST TOOL"], sub="what will your server expose? comment below")

THREAD=dict(narration="One more version two detail. Plain def tools now run on a worker thread, so a slow tool no longer freezes the whole server. That is also why db opens a fresh SQLite connection on every call. A SQLite connection created on one thread can't be used from another by default.",
    kind="ide", arch=3, code=code("server.py",8,12,[8,9]), term=[D("v2: sync def handlers -> worker thread"),D("async def handlers -> event loop"),D(""),G("db() = new connection per call"),R("shared conn across threads -> error")], tag="v2: SYNC TOOLS ON A THREAD")
STDOUT=dict(narration="And here is the stdio trap that breaks most first servers. Standard output is the protocol channel. If your tool calls print, that text lands in the middle of the J SON messages and the client can fail to parse them. Send logs to standard error, or use the logging module, never plain print.",
    kind="cards", title="THE stdio TRAP", items=[("stdout","= protocol channel","JSON-RPC only"),("print()","corrupts messages","client can't parse"),("stderr","logs go here","logging module")])
ERRS=dict(narration="What happens when the model calls a tool wrong? Here I left out the query. Real output: is error, true, with the validation message. The model reads that text and can retry with fixed arguments. And a search with no match just returns an empty list, not a crash.",
    kind="ide", arch=0, code=code("client.py",14,22,[]), term=[P("$ python client_errors.py"),O("call_tool(\"search_notes\", {\"limit\": 2})"),R("is_error: True"),R("Error executing tool search_notes:"),R("1 validation error ... query"),R("  Field required"),D(""),O("call_tool(... {\"query\": \"kafka\"})"),G("no match -> {'result': []}")], tag="REAL ERROR RESULT")
S.insert(17, ERRS); S.insert(13, STDOUT); S.insert(11, THREAD)
json.dump({"title":"MCP Server Tutorial 2026","scenes":S},open("script.json","w"),indent=1)
print(len(S),"scenes",sum(len(s["narration"].split()) for s in S),"words")
