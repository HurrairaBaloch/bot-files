import json
S = []
def add(narr, wb, sfx=()):
    S.append({"type": "title", "narration": narr, "wb": wb, "sfx": [{"cue": c, "kind": k} for c, k in sfx]})
def J(active, ms, narr, sfx=(), **kw):
    w = {"kind": "journey", "robot": False, "active": active, "from": kw.pop("frm", max(0, active - 1)), "ms": ms}
    w.update(kw); add(narr, w, sfx)

# 0 HOOK
J(-1, [0, 600], "What happens when you type a URL and press enter? It's one of the most asked web interview questions, and most answers skip half the journey. Here's the full answer: nine stops, in order, in well under one second. By the end, you'll answer it like a senior engineer.",
  intro=True, all_done=True, ms_dur=3.6, ms_label="example: ~600 ms",
  notes=[{"text": "9 STOPS", "y": 400, "size": 150, "color": "blue", "t": 0.9, "circle": True},
         {"text": "in well under 1 second", "y": 640, "size": 70, "color": "ink", "t": 2.2},
         {"text": "the full interview answer", "y": 760, "size": 56, "color": "red", "t": 3.6}])
# 1
add("First, the answer that fails interviews. The browser sends a request to the server, and the server sends back the page. That's not wrong. It's just way too thin. Interviewers want the steps in between, and why each one exists.",
    {"kind": "bigtext", "kicker": "the answer that fails interviews", "big": "TOO THIN", "big_cue": "thin", "color": "red",
     "sub": "\"browser asks, server sends the page\"", "sub_cue": "browser", "mood": "sad"}, [("thin", "bad")])
# 2
add("Think of it like sending a letter to a friend whose address you don't know yet. First you look up the address. Then you call ahead to check they're home. Then you agree on a secret code, so nobody else can read it. Then you send the letter, they write back, and you open it. That's DNS, TCP, TLS, HTTP, and rendering.",
    {"kind": "list", "title": "THE WHOLE THING, AS A LETTER", "robot": [1730, 560, 0.9], "max_rows": 5, "rowh": 118, "size": 56, "y": 260, "items": [
        {"text": "look up the address  =  DNS", "cue": "look", "mark": "num"},
        {"text": "call ahead, are they home?  =  TCP", "cue": "call", "mark": "num"},
        {"text": "agree on a secret code  =  TLS", "cue": "agree", "mark": "num"},
        {"text": "send it, get a reply  =  HTTP", "cue": "send", "mark": "num"},
        {"text": "open the letter  =  render", "cue": "open", "mark": "num"}]})
# 3 stop 1
J(0, [0, 1], "Stop one. The browser reads what you typed. Is it a web address, or a search? If it's an address, the browser splits it into parts: the scheme, like https, the host name, like example dot com, and the path, like slash login. It also checks whether it already has a saved copy of this page that it's allowed to reuse. If it does, it can skip the network completely.",
  frm=0, head="1. THE BROWSER READS THE URL", head_cue="Stop",
  points=[{"text": "address or search?", "cue": "address"}, {"text": "split it: scheme, host, path", "cue": "splits"},
          {"text": "saved copy? skip the network", "cue": "saved", "mark": "check"}],
  panels=[{"type": "code", "cue": "scheme", "x": 1000, "y": 470, "w": 820,
           "lines": ["https://example.com/login", "# scheme  https", "# host    example.com", "# path    /login"]}])
# 4 stop 2
J(1, [1, 2], "Stop two. The browser needs an IP address, because computers find each other by numbers, not names. Names are for humans. So it checks its caches first: the browser's own DNS cache, then the operating system's cache, which also reads the hosts file. A cache hit takes almost no time. A miss means we have to go and ask.",
  head="2. CHECK THE DNS CACHE", head_cue="Stop",
  points=[{"text": "computers use IP numbers, not names", "cue": "numbers"},
          {"text": "like checking your contacts first", "cue": "caches", "col": "blue"},
          {"text": "hit = almost 0 ms", "cue": "hit", "mark": "check"}, {"text": "miss = go and ask", "cue": "miss", "mark": "cross"}],
  panels=[{"type": "chain", "x0": 1080, "x1": 1780, "y": 380, "items": [
      {"text": "browser DNS cache", "cue": "browser's"}, {"text": "OS cache + hosts file", "cue": "operating"},
      {"text": "miss: ask the resolver", "cue": "miss", "fill": "red", "col": "red"}]}], sfx=[("miss", "bad")])
# 5 stop 3
J(2, [2, 80], "Stop three, the DNS resolver. It's usually run by your internet provider, or a public one, like Cloudflare's one dot one dot one dot one. If it doesn't have the answer cached, it walks the tree. It asks a root server, which says: ask the dot com servers. The dot com servers say: ask example dot com's own name servers. And those finally return the IP address.",
  head="3. THE DNS RESOLVER", head_cue="Stop", head_w=900, ms_cue="walks", ms_dur=12,
  points=[{"text": "run by your ISP or 1.1.1.1", "cue": "internet"}, {"text": "not cached? walk the tree", "cue": "walks"}],
  panels=[{"type": "seq", "x0": 1040, "x1": 1760, "y0": 330, "lanes": ["RESOLVER", "ROOT", ".COM", "NAME SRV"], "step": 70, "msg_size": 32,
           "msgs": [{"from": 0, "to": 1, "text": "example.com?", "cue": "asks"},
                    {"from": 1, "to": 0, "text": "ask .com", "cue": "says", "col": "ink"},
                    {"from": 0, "to": 2, "text": "example.com?", "cue": "dot com servers say"},
                    {"from": 2, "to": 0, "text": "ask its name server", "cue": "own", "col": "ink"},
                    {"from": 0, "to": 3, "text": "example.com?", "cue": "those"},
                    {"from": 3, "to": 0, "text": "IP = 203.0.113.10", "cue": "IP", "col": "green"}]}], sfx=[("IP", "good")])
# 6
J(2, [80, 80], "The answer comes with a TTL, a time to live, so the resolver and your device can cache it for a while. That's why your next visit skips all of this. Think of it like asking for directions: the root knows which country, dot com knows the city, and the name server knows the exact house.",
  frm=2, head="TTL = HOW LONG TO REMEMBER", head_cue="TTL",
  points=[{"text": "cached for the TTL", "cue": "cache", "mark": "check"}, {"text": "next visit: skip all of this", "cue": "next", "mark": "check"}],
  panels=[{"type": "sticky", "cue": "directions", "x": 1060, "y": 420, "w": 700, "h": 400, "col": "yellow",
           "lines": ["ASKING FOR DIRECTIONS", "root = the country", ".com = the city", "name server = the house"]}])
# 7 quiz interrupt
add("Quick check. Pause and answer this. Which comes first, the TCP handshake or the TLS handshake? ... It's TCP. You need a connection before you can secure it.",
    {"kind": "bigtext", "kicker": "quick check: pause and answer", "big": "TCP or TLS?", "big_cue": "Which", "color": "blue",
     "sub": "TCP first: connect, then secure", "sub_cue": "It's", "mood": "happy"}, [("It's", "good")])
# 8 stop 4
J(3, [80, 130], "Stop four, the TCP handshake. Now the browser knows the IP, so it opens a connection to the server, on port four four three for https. It takes three messages. SYN: hey, can we talk? SYN ACK: yes, I hear you. ACK: great, let's go. That costs one full round trip before any page data moves. If the server is fifty milliseconds away, that's fifty milliseconds gone.",
  head="4. TCP HANDSHAKE", head_cue="Stop", ms_cue="SYN", ms_dur=6,
  points=[{"text": "connect to the IP on port 443", "cue": "opens"}, {"text": "3 messages = 1 round trip", "cue": "round"},
          {"text": "~50 ms away = ~50 ms spent", "cue": "fifty", "col": "red"}],
  panels=[{"type": "seq", "x0": 1080, "x1": 1740, "y0": 420, "lanes": ["BROWSER", "SERVER"], "step": 120,
           "msgs": [{"from": 0, "to": 1, "text": "SYN: can we talk?", "cue": "SYN"},
                    {"from": 1, "to": 0, "text": "SYN-ACK: I hear you", "cue": "yes", "col": "ink"},
                    {"from": 0, "to": 1, "text": "ACK: let's go", "cue": "great", "col": "green"}]}])
# 9
J(3, [130, 130], "Why bother? TCP promises that your data arrives complete and in order, and anything lost gets sent again. It's like a phone call where you both say hello before talking, instead of shouting a message and hoping someone heard.",
  frm=3, head="WHY TCP?", head_cue="Why",
  points=[{"text": "everything arrives", "cue": "complete", "mark": "check"}, {"text": "in the right order", "cue": "order", "mark": "check"},
          {"text": "lost pieces are resent", "cue": "lost", "mark": "check"}],
  panels=[{"type": "sticky", "cue": "phone", "x": 1060, "y": 430, "w": 680, "h": 360, "col": "green",
           "lines": ["LIKE A PHONE CALL", "\"hello?\" ... \"hello!\"", "then you talk"]}])
# 10 stop 5
J(4, [130, 180], "Stop five, the TLS handshake. This is the S in https. The browser says hello and lists the encryption it supports. The server replies with its choice and its certificate. That certificate proves the site really is example dot com, because it's signed by a certificate authority your device already trusts. Then both sides create the same secret keys, without ever sending those keys over the network.",
  head="5. TLS HANDSHAKE", head_cue="Stop", ms_cue="browser says", ms_dur=8,
  points=[{"text": "certificate = proof of identity", "cue": "proves"}, {"text": "signed by a trusted authority", "cue": "signed"},
          {"text": "keys are never sent", "cue": "without", "mark": "check"}],
  panels=[{"type": "seq", "x0": 1080, "x1": 1740, "y0": 420, "lanes": ["BROWSER", "SERVER"], "step": 120,
           "msgs": [{"from": 0, "to": 1, "text": "hello + ciphers I support", "cue": "hello"},
                    {"from": 1, "to": 0, "text": "my choice + certificate", "cue": "replies", "col": "ink"},
                    {"from": 0, "to": 1, "text": "same secret keys, locked", "cue": "both", "col": "green"}]}], sfx=[("trusts", "good")])
# 11
J(4, [180, 180], "With TLS one point three, the modern version, this takes just one round trip. The older TLS one point two needed two. Think of it as checking someone's ID, then agreeing on a secret language only you two speak. Anyone listening on the coffee shop wifi just hears noise.",
  frm=4, head="TLS 1.3 = 1 ROUND TRIP", head_cue="With",
  points=[{"text": "TLS 1.3: 1 round trip", "cue": "modern", "mark": "check"}, {"text": "TLS 1.2: 2 round trips", "cue": "older", "mark": "cross"},
          {"text": "eavesdroppers see noise", "cue": "noise", "mark": "check"}],
  panels=[{"type": "sticky", "cue": "checking", "x": 1060, "y": 430, "w": 700, "h": 360, "col": "blue",
           "lines": ["CHECK THE ID", "then speak a secret", "language"]}])
# 12 interrupt
add("Look at the timer. About a hundred and eighty milliseconds, and we still haven't asked for the page. That's why fast websites fight over every single round trip.",
    {"kind": "bigtext", "kicker": "look at the timer", "big": "180 ms", "big_cue": "hundred", "color": "red",
     "sub": "...and we haven't asked for the page yet", "sub_cue": "still", "mood": "surprised", "ms": [180, 180]})
# 13 stop 6
J(5, [180, 205], "Stop six, the HTTP request. Finally, the browser asks for the page. It sends a method, like GET, the path, slash login, and headers: the host name, the formats it accepts, and any cookies it has for this site. Cookies are how the server knows you're already logged in.",
  head="6. THE HTTP REQUEST", head_cue="Stop", ms_cue="Finally", ms_dur=3,
  points=[{"text": "method + path", "cue": "method"}, {"text": "headers: host, accept, cookies", "cue": "headers"},
          {"text": "cookie = \"I'm already logged in\"", "cue": "Cookies", "col": "blue"}],
  panels=[{"type": "code", "cue": "sends", "x": 1000, "y": 430, "w": 820,
           "lines": ["GET /login HTTP/2", "Host: example.com", "Accept: text/html", "Cookie: session=abc123"]}])
# 14 stop 7
J(6, [205, 285], "Stop seven, the server side. Big sites don't run on one server. Your request often hits a CDN first: a server near you that might answer straight from its cache. If not, it reaches a load balancer, which picks one healthy server out of many. That app server runs the code, maybe reads a cache or a database, and builds the response.",
  head="7. CDN, LOAD BALANCER, SERVER", head_cue="Stop", head_w=900, ms_cue="app server", ms_dur=5,
  points=[{"text": "CDN: a copy near you", "cue": "CDN"}, {"text": "load balancer: picks a healthy server", "cue": "load"},
          {"text": "app runs your code", "cue": "runs"}],
  panels=[{"type": "chain", "x0": 1080, "x1": 1780, "y": 340, "h": 90, "gap": 38, "items": [
      {"text": "CDN edge (cached copy?)", "cue": "CDN"}, {"text": "load balancer", "cue": "load", "fill": "yellow"},
      {"text": "app server", "cue": "app", "fill": "green"}, {"text": "cache / database", "cue": "database", "fill": "yellow"}]}])
# 15
J(6, [285, 285], "A load balancer is like the host at a busy restaurant. You don't pick your waiter. The host sends you to whoever's free, so no single waiter gets crushed. I go deeper on this in my system design video, linked at the end.",
  frm=6, head="LOAD BALANCER = RESTAURANT HOST", head_cue="load", head_w=1000,
  points=[{"text": "you don't pick the server", "cue": "pick"}, {"text": "it sends you to a free one", "cue": "free", "mark": "check"},
          {"text": "no single server gets crushed", "cue": "crushed", "mark": "check"}],
  panels=[{"type": "sticky", "cue": "host", "x": 1080, "y": 440, "w": 660, "h": 330, "col": "yellow",
           "lines": ["\"Table for one?", "Right this way.\""]}])
# 16 stop 8
J(7, [285, 330], "Stop eight, the response. The server sends back a status code, headers, and the body. Two hundred means OK. Three oh one means the page moved, so the browser follows the new address. Four oh four means not found, and five hundred means the server broke. Headers like cache control tell the browser how long it can keep a copy.",
  head="8. THE RESPONSE", head_cue="Stop", ms_cue="sends", ms_dur=3,
  points=[{"text": "200 = OK", "cue": "hundred", "mark": "check"}, {"text": "301 = moved, follow it", "cue": "Three"},
          {"text": "404 = not found", "cue": "Four", "mark": "cross"}, {"text": "500 = server broke", "cue": "five", "mark": "cross"}],
  panels=[{"type": "code", "cue": "status", "x": 1000, "y": 430, "w": 820,
           "lines": ["HTTP/2 200 OK", "Content-Type: text/html", "Cache-Control: max-age=600", "<!doctype html> ..."]}])
# 17 stop 9
J(8, [330, 600], "Stop nine, rendering. The browser reads the HTML and builds the DOM, a tree of every element on the page. It reads the CSS and builds the CSSOM, the styles. It combines them, works out where everything goes, which is called layout, and then paints the pixels on your screen.",
  head="9. RENDER THE PAGE", head_cue="Stop", ms_cue="reads", ms_dur=14, ms_label="example: first paint ~600 ms",
  points=[{"text": "HTML becomes the DOM tree", "cue": "HTML"}, {"text": "CSS becomes the CSSOM", "cue": "CSS"},
          {"text": "layout, then paint", "cue": "layout", "mark": "check"}],
  panels=[{"type": "chain", "x0": 1080, "x1": 1780, "y": 340, "h": 84, "gap": 30, "items": [
      {"text": "HTML  ->  DOM", "cue": "HTML"}, {"text": "CSS  ->  CSSOM", "cue": "CSS", "fill": "yellow"},
      {"text": "render tree", "cue": "combines", "fill": "green"}, {"text": "layout", "cue": "layout"},
      {"text": "paint", "cue": "paints", "fill": "red"}]}], sfx=[("paints", "good")])
# 18
J(8, [600, 600], "While it parses, the browser finds more things to fetch: CSS files, scripts, and images. It reuses the open connection for those, so it skips the handshakes. And a normal script tag, without async or defer, pauses parsing until it downloads and runs. That's a classic reason pages feel slow.",
  frm=8, head="MORE FILES, SAME CONNECTION", head_cue="While", head_w=1000, ms_label="example: first paint ~600 ms",
  points=[{"text": "finds CSS, JS, images to fetch", "cue": "finds"}, {"text": "reuses the connection", "cue": "reuses", "mark": "check"},
          {"text": "plain <script> blocks parsing", "cue": "pauses", "mark": "cross", "col": "red"}],
  panels=[{"type": "code", "cue": "async", "x": 1000, "y": 470, "w": 820,
           "lines": ["<script src=app.js>", "# blocks parsing", "<script src=app.js defer>", "# runs after parsing"]}], sfx=[("slow", "bad")])
# 19 bonus
add("Here's a bonus that impresses interviewers. With HTTP three, the browser uses QUIC, which runs over UDP, and does the connection and the encryption handshake together. One round trip instead of two. On a repeat visit, it can even send data right away.",
    {"kind": "bigtext", "kicker": "bonus point for interviews", "big": "HTTP/3 + QUIC", "big_cue": "HTTP", "color": "green",
     "sub": "connect + encrypt together: 1 round trip", "sub_cue": "together", "mood": "happy"}, [("together", "good")])
# 20 wrong vs right
add("So, the interview moment. The wrong answer: the browser sends a request, and gets the page back. The right answer names every stop: URL and cache, DNS, TCP, TLS, the HTTP request, the server, the response, and rendering. Same question, completely different impression.",
    {"kind": "versus", "title": "THE INTERVIEW MOMENT", "robot": False,
     "left": {"head": "WRONG ANSWER", "cue": "wrong", "quote": "browser sends a request, gets the page back", "quote_cue": "browser",
              "result": "too thin", "result_cue": "right", "result_y": 700},
     "right": {"head": "RIGHT ANSWER", "cue": "right", "size": 46, "rowh": 76, "items": [
         {"text": "URL + cache", "cue": "URL"}, {"text": "DNS -> IP address", "cue": "DNS"}, {"text": "TCP connection", "cue": "TCP"},
         {"text": "TLS: identity + encryption", "cue": "TLS"}, {"text": "HTTP request", "cue": "HTTP"},
         {"text": "server -> response", "cue": "server"}, {"text": "render: DOM, layout, paint", "cue": "rendering"}]}},
    [("wrong", "bad"), ("rendering", "good")])
# 21 recap on journey
J(9, [0, 600], "Here it is in one breath. The browser parses the URL and checks its cache. DNS turns the name into an IP address. TCP opens a connection. TLS proves who the server is, and encrypts everything. The browser sends an HTTP request. A CDN or load balancer routes it to a server, which sends back a response. And the browser builds the DOM and paints the page.",
  frm=0, travel_t=0.2, ms_cue="parses", ms_dur=20, head="THE ANSWER IN ONE BREATH", head_cue="Here",
  points=[{"text": "parse the URL, check the cache", "cue": "parses", "mark": "num", "n": 1, "size": 40, "gap": 16},
          {"text": "DNS: name to IP", "cue": "DNS", "mark": "num", "n": 2, "size": 40, "gap": 16},
          {"text": "TCP: connect", "cue": "TCP", "mark": "num", "n": 3, "size": 40, "gap": 16},
          {"text": "TLS: prove + encrypt", "cue": "TLS", "mark": "num", "n": 4, "size": 40, "gap": 16}],
  panels=[{"type": "chain", "x0": 1000, "x1": 1780, "y": 440, "h": 80, "gap": 30, "items": [
      {"text": "5. HTTP request", "cue": "sends"}, {"text": "6. CDN / load balancer / server", "cue": "routes", "fill": "yellow"},
      {"text": "7. response", "cue": "response", "fill": "green"}, {"text": "8. DOM, layout, paint", "cue": "paints", "fill": "red"}]}])
# 22 tips
add("Three tips to nail it. One, say the steps in order. Two, give one reason for each step, like TCP for reliability, and TLS for trust. Three, finish with a bonus, like caching, CDNs, or HTTP three. That's what makes an answer sound senior.",
    {"kind": "list", "title": "3 TIPS TO NAIL IT", "robot": [1730, 560, 0.9], "items": [
        {"text": "say the steps in order", "cue": "order", "mark": "num"},
        {"text": "one reason per step (TCP = reliable, TLS = trust)", "cue": "reason", "mark": "num"},
        {"text": "end with a bonus: caching, CDN, HTTP/3", "cue": "bonus", "mark": "num", "hi": True}]})
# 23 end
add("Now you know what really happens in that split second. Comment one word: which stop surprised you most? DNS, TLS, or render? Want the next level? Watch my system design video next, and subscribe for more interview answers like this.",
    {"kind": "end", "lines": ["WHICH STOP", "SURPRISED YOU?"], "sub": "comment one word: DNS, TLS or render", "dots": 9, "dot_gap": 92, "robot": False})
d = {"title": "What Happens When You Type a URL? (Interview Answer)", "topic": "What happens when you type a URL", "category": "system", "scenes": S}
open("script_scenes.json", "w").write(json.dumps(d, indent=1, ensure_ascii=False))
print(len(S), "scenes", sum(len(s["narration"].split()) for s in S), "words")
