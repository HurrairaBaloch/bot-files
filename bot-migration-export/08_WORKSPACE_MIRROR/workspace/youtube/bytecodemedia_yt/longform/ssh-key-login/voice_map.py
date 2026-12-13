import re
E="E D two five five one nine"
WORD={"SSH":"S S H","ssh":"S S H","ssh-keygen":"S S H keygen","-t":"dash T","ed25519":E,"Ed25519":E,"id_ed25519":"I D underscore "+E,
"id_ed25519.pub":"I D underscore "+E+" dot pub","ssh-ed25519":"S S H dash "+E,"ssh-copy-id":"S S H copy I D","authorized_keys":"authorized keys",
".ssh":"dot S S H","sshd":"S S H D","700":"seven hundred","600":"six hundred","IV":"I V","Diffie-Hellman":"Diffie Hellman","IP":"I P",
"22":"twenty two","SSH-2.0-OpenSSH":"S S H two point oh, Open S S H","OpenSSH":"Open S S H","known_hosts":"known hosts",
"ssh-agent":"S S H agent","ssh-add":"S S H add","1h":"one H","-A":"dash A","ShopLane":"Shop Lane","Wi-Fi":"wifi","okay":"okay"}
def spk(tok):
    m=re.match(r"^(.*?)([,.?!:]*)$",tok); core,post=m.groups()
    if tok in WORD: return WORD[tok]
    if core in WORD: return WORD[core]+post
    return tok
