import json
S = []
def add(narr, wb, sfx=()):
    S.append({"type": "title", "narration": narr, "wb": wb, "sfx": [{"cue": c, "kind": k} for c, k in sfx]})
H = "localhost:3000"
# 0 HOOK: frame 0 = topic + problem, fully drawn
add("You clicked logout, but your J W T still works. Watch the server answer two hundred, OK, and find out why logout can't revoke it.",
    {"kind": "hook", "robot": False, "lines": ["JWT: LOGGED OUT", "= STILL 200 OK"], "sub": "real Node + Express demo, real curl output"},
    [("OK", "bad")])
# 1 JWT replay (real run)
JL = [["$ TOKEN=$(curl -s -X POST " + H + "/jwt/login ...)", "b", True],
      ["$ curl -X POST " + H + "/jwt/logout", "b", True], ['{"ok":true}   HTTP 200', "d"]]
JR = [[a, b] for a, b, *_ in JL] + [["", "d"], ['$ curl ' + H + '/jwt/me -H "Authorization: Bearer $TOKEN"', "y", True],
           ['{"user":"alice"}', "w"], ["HTTP 200 OK   <- after logout!", "r", False, True]]
add("Real Express app. Log in, log out, it says ok. Now I replay the same token. Two hundred, OK. I am still alice, even though I logged out.",
    {"kind": "term", "robot": False, "head": "JWT route: logout, then replay the old token", "head_size": 60, "tab": "bash  -  node server.js", "size": 44,
     "blocks": [{"t": 0.0, "lines": JL}, {"cue": "says", "lines": JR}],
     "notes": [{"text": "STILL LOGGED IN", "cue": "still", "x": 1100, "y": 700, "color": "red", "size": 84}]},
    [("Two hundred", "bad")])
# 2 session 401 (real run)
SL = [["$ curl -c jar -X POST " + H + "/session/login", "b", True], ['{"ok":true}   HTTP 200', "d"],
      ["$ curl -b jar -X POST " + H + "/session/logout", "b", True], ['{"ok":true}   HTTP 200', "d"]]
SR = [[a, b] for a, b, *_ in SL] + [["", "d"], ["$ curl -b old_jar " + H + "/session/me", "y", True], ['{"error":"unauthorized"}', "w"], ["HTTP 401   <- logged out for real", "g", False, True]]
add("Same app, but with express session. Log in, log out, then replay the old session cookie. Four oh one. Unauthorized. So why does the session really log you out, and the J W T doesn't?",
    {"kind": "term", "robot": False, "head": "Session route: same test", "head_size": 60, "tab": "bash  -  node server.js", "size": 44,
     "blocks": [{"t": 0.0, "lines": SL}, {"cue": "replay", "lines": SR}],
     "notes": [{"text": "401 = REALLY OUT", "cue": "Unauthorized", "x": 1080, "y": 720, "color": "green", "size": 72}]},
    [("Four", "good")])
# 3 precise scope
add("To be precise, this is about stateless J W Ts. The server checks only two things: the signature, and the expiry time. Nothing about the token is stored on the server. So when you log out, there is nothing on the server to delete.",
    {"kind": "bigtext", "kicker": "stateless JWT = checked by signature + exp only", "big": "NOTHING STORED", "big_cue": "Nothing", "color": "red",
     "sub": "logout has nothing to delete", "sub_cue": "delete", "mood": "sad"}, [("delete", "bad")])
# 4 jwt verify flow
add("Here is every request with a J W T. The token arrives in the authorization header. The server recomputes the signature with its secret. Then it checks that the expiry is still in the future. If both pass, you get two hundred. No database. No lookup. That is why it scales so well.",
    {"kind": "flow", "title": "HOW A STATELESS JWT IS CHECKED", "robot": False, "nodes": [
        {"label": "Bearer token", "cue": "arrives", "glyph": "1"}, {"label": "signature OK?", "cue": "recomputes", "glyph": "2"},
        {"label": "exp in future?", "cue": "expiry", "glyph": "3"}, {"label": "200 OK", "cue": "both", "glyph": "4"}],
     "circle_last": True, "circle_cue": "No database"})
# 5 session store
add("A session works the other way around. The cookie only holds a random session I D. The real data lives in a store on the server, in memory, Redis, or a database. Every request looks that I D up. Logout calls destroy, the row is gone, and the next lookup finds nothing. Four oh one.",
    {"kind": "flow", "title": "HOW A SESSION IS CHECKED", "robot": False, "nodes": [
        {"label": "cookie: sid=a91f", "cue": "cookie", "glyph": "1"}, {"label": "server store lookup", "cue": "looks", "glyph": "2"},
        {"label": "destroy() deletes row", "cue": "destroy", "glyph": "3"}, {"label": "401", "cue": "Four", "glyph": "4"}],
     "circle_last": True, "circle_cue": "Four"}, [("Four", "good")])
# 6 why logout can't revoke
add("So what does JWT logout actually do? Usually the client deletes its copy of the token. But that only cleans your browser. If an attacker already copied the token, from a log, an X S S bug, or a stolen laptop, their copy is still valid. It works until it expires. A one hour token means one hour of access.",
    {"kind": "list", "title": "WHY LOGOUT CAN'T REVOKE A JWT", "robot": [1730, 560, 0.9], "items": [
        {"text": "logout = client deletes ITS copy", "cue": "client", "mark": "cross"},
        {"text": "attacker's copy is untouched", "cue": "attacker", "mark": "cross"},
        {"text": "valid until exp", "cue": "expires", "mark": "cross"},
        {"text": "1 h token = 1 h of access", "cue": "one hour", "mark": "cross", "hi": True}]},
    [("still valid", "bad")])
# 7 not insecure
add("This is not a J W T flaw. The token is doing exactly what it was designed to do: prove itself without a lookup. The bug is expecting a stateless token to support instant logout. If you need revocation, you have to add some state back. Here are three real ways, with their trade offs.",
    {"kind": "bigtext", "kicker": "not a flaw: it's the design", "big": "ADD STATE BACK", "big_cue": "add some", "color": "green",
     "sub": "3 real fixes, each with a trade-off", "sub_cue": "three", "mood": "happy"}, [("three", "good")])
# 8 fix 1 short + refresh rotation
add("Fix one. Short lived access tokens, five to fifteen minutes, plus a refresh token. The refresh token is stored on the server. Each time it is used, you issue a new one and kill the old one. That is rotation. On logout, you revoke the refresh token on the server, so no new access tokens can be minted.",
    {"kind": "flow", "title": "FIX 1: SHORT EXPIRY + REFRESH ROTATION", "robot": False, "nodes": [
        {"label": "access token 15 min", "cue": "Short", "glyph": "1"}, {"label": "refresh stored on server", "cue": "stored", "glyph": "2"},
        {"label": "rotate on every use", "cue": "rotation", "glyph": "3"}, {"label": "logout revokes refresh", "cue": "revoke", "glyph": "4"}],
     "circle_last": True, "circle_cue": "revoke"}, [("revoke", "good")])
# 9 fix1 tradeoff
add("The trade off: the current access token still works until it expires. With fifteen minutes, that is at most fifteen minutes of exposure, not hours. And you need a refresh endpoint and a refresh store. For most apps, this is the default you want.",
    {"kind": "list", "title": "FIX 1 TRADE-OFFS", "robot": [1730, 560, 0.9], "items": [
        {"text": "no lookup on normal requests", "cue": "trade", "mark": "check"},
        {"text": "access token lives until exp", "cue": "still works", "mark": "cross"},
        {"text": "window: max 15 min, not hours", "cue": "fifteen minutes of", "mark": "check"},
        {"text": "needs refresh endpoint + store", "cue": "refresh endpoint", "mark": "cross"}]})
# 10 fix 2 denylist snippet (from demo/server.js)
add("Fix two. A deny list. Give every token a unique I D, the J T I claim. On logout, add that J T I to a deny list, in Redis, with a time to live equal to the token's expiry. On every request, check the list after verifying the signature.",
    {"kind": "snippet", "title": "FIX 2: jti DENYLIST", "robot": False, "size": 48, "code": [
        "jwt.sign({ sub, jti: randomUUID() }, SECRET,", "         { expiresIn: '15m' })", "",
        "// logout", "denylist.add(p.jti)  // Redis SET + TTL", "", "// every request", "if (denylist.has(p.jti)) return 401"],
     "marks": [{"line": 4, "sub": "denylist.add(p.jti)", "cue": "add that", "color": "green", "label": "revoke THIS token", "label_x": 1150, "label_y": 640}]},
    [("deny", "good")])
# 11 fixed demo real run
FL = [["$ curl " + H + '/fixed/me -H "Authorization: Bearer $T2"', "b", True], ['{"user":"alice"}   HTTP 200', "d"],
      ["$ curl -X POST " + H + '/fixed/logout -H "... $T2"', "b", True], ['{"ok":true}   HTTP 200', "d"]]
FR = [[a, b] for a, b, *_ in FL] + [["", "d"], ["$ curl " + H + '/fixed/me -H "Authorization: Bearer $T2"', "y", True], ['{"error":"unauthorized"}', "w"], ["HTTP 401   <- same token, now revoked", "g", False, True]]
add("Here is the fixed route, real run. The token works. I log out, which adds its J T I to the deny list. Now I replay the same token. Four oh one. Logout finally means logout.",
    {"kind": "term", "robot": False, "head": "Fixed JWT route: same replay test", "head_size": 60, "tab": "bash  -  node server.js", "size": 44,
     "blocks": [{"t": 0.0, "lines": FL}, {"cue": "Now I replay", "lines": FR}],
     "notes": [{"text": "FIXED: 401", "cue": "Four", "x": 1200, "y": 720, "color": "green", "size": 90}]},
    [("Four", "good")])
# 12 fix 3 tokenVersion
add("Fix three. A token version on the user record. Put the user's current version inside the token. On every request, compare it with the database. To log out everywhere, after a password change or a stolen phone, just bump the version. Every old token fails at once. In my demo, that also returned four oh one.",
    {"kind": "snippet", "title": "FIX 3: tokenVersion PER USER", "robot": False, "size": 48, "code": [
        "jwt.sign({ sub, ver: user.tokenVersion }, ...)", "", "// every request", "if (p.ver !== user.tokenVersion) return 401",
        "", "// log out everywhere", "user.tokenVersion++"],
     "marks": [{"line": 6, "sub": "user.tokenVersion++", "cue": "bump", "color": "green", "label": "kills ALL old tokens", "label_x": 1150, "label_y": 640}]},
    [("fails", "good")])
# 13 trade-offs
add("Now the honest trade offs. The deny list adds one fast lookup per request, but it stays small, because entries expire with the tokens. Token version also needs a user read per request, and it logs out every device, not just one. And both of them bring back state, which is the thing J W T was avoiding.",
    {"kind": "list", "title": "DENYLIST vs tokenVersion", "robot": [1730, 560, 0.9], "items": [
        {"text": "denylist: 1 lookup per request", "cue": "deny", "mark": "num"},
        {"text": "small: entries expire with tokens", "cue": "small", "mark": "check"},
        {"text": "tokenVersion: logs out ALL devices", "cue": "every device", "mark": "num"},
        {"text": "both = state is back", "cue": "both", "mark": "cross", "hi": True}]})
# 14 when to pick
add("So which one should you pick? A normal web app on one domain? Use sessions. Instant logout is built in. Mobile apps, or many services verifying tokens? Short lived J W Ts with refresh rotation. Need to kill one token right now? Add a J T I deny list. Password changed, or log out everywhere? Bump the token version.",
    {"kind": "list", "title": "WHEN TO PICK EACH", "robot": False, "size": 54, "items": [
        {"text": "web app, one domain: sessions", "cue": "normal", "mark": "check"},
        {"text": "mobile / many services: short JWT + refresh", "cue": "Mobile", "mark": "check"},
        {"text": "kill one token now: jti denylist", "cue": "kill", "mark": "check"},
        {"text": "log out everywhere: tokenVersion++", "cue": "Password", "mark": "check", "hi": True}]})
# 15 interview
add("In an interview, say this. A stateless J W T is verified by signature and expiry, so the server can't revoke it on its own. Logout only deletes the client copy. To revoke, use short expiry with refresh rotation, a J T I deny list, or a per user token version, and accept that each adds some state.",
    {"kind": "list", "title": "THE INTERVIEW ANSWER", "robot": [1730, 560, 0.9], "items": [
        {"text": "verified by signature + exp only", "cue": "verified", "mark": "num"},
        {"text": "logout deletes the client copy", "cue": "Logout", "mark": "num"},
        {"text": "revoke: refresh / jti / version", "cue": "revoke", "mark": "num"},
        {"text": "each fix adds some state", "cue": "accept", "mark": "num", "hi": True}]})
# 16 recap
add("Quick recap. Sessions log out for real, because the server deletes them. Stateless J W Ts stay valid until they expire. Keep access tokens short, rotate refresh tokens, and add a deny list or token version when you need instant logout.",
    {"kind": "list", "title": "RECAP", "robot": [1730, 560, 0.9], "items": [
        {"text": "session: server deletes it = 401", "cue": "Sessions", "mark": "check"},
        {"text": "JWT: valid until exp", "cue": "valid", "mark": "cross"},
        {"text": "short access + refresh rotation", "cue": "short", "mark": "check"},
        {"text": "denylist / tokenVersion = instant", "cue": "deny", "mark": "check"}]})
# 17 end CTA
add("Go test your own logout right now. Replay an old token, and tell me in the comments what you got. Then watch how one database index made a query three thousand times faster, and subscribe for more real bugs.",
    {"kind": "end", "lines": ["REPLAY YOUR", "OLD TOKEN"], "sub": "200 or 401? comment below", "dots": 4, "dot_gap": 110, "robot": False})

def mk(narr, wb, sfx=()):
    return {"type": "title", "narration": narr, "wb": wb, "sfx": [{"cue": c, "kind": k} for c, k in sfx]}
LEAK = mk("And tokens do get copied. A request logger that prints the authorization header. A cross site scripting bug that reads local storage. A shared computer where someone never closed the tab. A token pasted into a bug report. In every one of these cases, pressing logout in your app does nothing to the copy that already left.",
    {"kind": "list", "title": "HOW A TOKEN GETS COPIED", "robot": [1730, 560, 0.9], "items": [
        {"text": "logs that print the auth header", "cue": "logger", "mark": "cross"},
        {"text": "XSS reading localStorage", "cue": "scripting", "mark": "cross"},
        {"text": "shared computer, tab left open", "cue": "shared", "mark": "cross"},
        {"text": "token pasted in a bug report", "cue": "pasted", "mark": "cross", "hi": True}]}, [("nothing", "bad")])
REUSE = mk("One more detail makes rotation powerful: reuse detection. Each refresh token can be used exactly once. If an old refresh token ever shows up again, someone copied it. So the server revokes that whole token family, and both the attacker and the real user must log in again. That turns a silent theft into a loud one.",
    {"kind": "flow", "title": "REFRESH REUSE DETECTION", "robot": False, "nodes": [
        {"label": "refresh used once", "cue": "exactly once", "glyph": "1"}, {"label": "old refresh seen again", "cue": "shows up", "glyph": "2"},
        {"label": "revoke whole family", "cue": "family", "glyph": "3"}, {"label": "everyone logs in again", "cue": "both", "glyph": "4"}],
     "circle_last": True, "circle_cue": "loud"}, [("revokes", "good")])
MIST = mk("Before you pick, check for these mistakes. A logout endpoint that returns ok but changes nothing on the server, like my first route. Access tokens that live for a day or a week. Refresh tokens that are never stored, so they can't be revoked. And forgetting that a password change should kill old tokens too.",
    {"kind": "list", "title": "LOGOUT MISTAKES TO CHECK", "robot": [1730, 560, 0.9], "items": [
        {"text": "logout returns ok, changes nothing", "cue": "endpoint", "mark": "cross"},
        {"text": "access tokens that live for days", "cue": "day", "mark": "cross"},
        {"text": "refresh tokens never stored", "cue": "never stored", "mark": "cross"},
        {"text": "password change keeps old tokens", "cue": "password", "mark": "cross", "hi": True}]}, [("mistakes", "bad")])
S.insert(7, LEAK); S.insert(11, REUSE); S.insert(16, MIST)
d = {"title": "JWT vs Session: Why Logout Doesn't Log You Out", "topic": "JWT vs session logout", "category": "system", "scenes": S}
open("script_scenes.json", "w").write(json.dumps(d, indent=1, ensure_ascii=False))
print(len(S), "scenes", sum(len(s["narration"].split()) for s in S), "words")
