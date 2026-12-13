import re
WORD={"npm":"N P M","3000.":"three thousand.","3000":"three thousand","3000,":"three thousand,","3001":"thirty oh one","IP":"I P","EADDRINUSE,":"E-ADDR-IN-USE,",
"lsof":"L S of","-i":"dash i",":3000.":"colon three thousand.",":3000,":"colon three thousand,","PID,":"P I D,","PID":"P I D","PID.":"P I D.","-sTCP:LISTEN":"dash s TCP colon listen",
"ss":"S S","-ltnp.":"dash L T N P.","TCP,":"T C P,","TCP":"T C P","sudo,":"sue doo,","netstat":"net stat","-ano,":"dash A N O,","findstr":"find S T R","-a":"dash A","LISTENING.":"listening.",
"tasklist":"task list","node.exe.":"node dot exe.","SIGTERM,":"sig term,","-9.":"dash nine.","-9":"dash nine","SIGKILL,":"sig kill,","taskkill":"task kill","/PID":"slash P I D","/F":"slash F",
"TIME_WAIT.":"time wait.","TIME_WAIT":"time wait","TIME_WAIT,":"time wait,","SO_REUSEADDR,":"S O reuse adder,","SO_REUSEADDR":"S O reuse adder","libuv.":"lib U V.",
"PORT":"PORT","PORT=3001":"port equals thirty oh one","$env:PORT":"dollar env colon port","process.env.PORT,":"process dot env dot port,","Next.js":"Next J S","--port":"dash dash port",
"-p":"dash P","-l":"dash L","-t":"dash T","-n":"dash N","-o":"dash O","3000:3000,":"three thousand colon three thousand,","3001:3000.":"thirty oh one colon three thousand.","ps,":"P S,","ps":"P S","PORTS":"ports","Mac,":"Mac,"}
def spk(tok):
    m=re.match(r"^(.*?)([,.?!:]*)$",tok); core,post=m.groups()
    if tok in WORD: return WORD[tok]
    if core in WORD: return WORD[core]+post
    return tok
