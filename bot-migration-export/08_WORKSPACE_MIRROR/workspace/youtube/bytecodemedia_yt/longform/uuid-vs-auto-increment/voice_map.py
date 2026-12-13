import re
WORD={"UUID":"U U I D","UUIDs":"U U I Ds","GUID":"goo id","GUIDs":"goo ids","ULID":"you lid","CUID2":"cue id two","RFC":"R F C","9562":"ninety five sixty two","9562,":"ninety five sixty two,",
"1040":"ten forty","1041":"ten forty one","1042":"ten forty two","1040.":"ten forty.","1040,":"ten forty,","1041,":"ten forty one,","1900.":"nineteen hundred.","860":"eight hundred sixty",
"500.":"five hundred.","128-bit":"one twenty eight bit","128":"one hundred twenty eight","36":"thirty six","122":"one hundred twenty two","48":"forty eight","80":"eighty","26":"twenty six","32,":"thirty two,",
"18":"eighteen","8":"eight","16":"sixteen","16.":"sixteen.","B-tree":"B tree","B-trees":"B trees","uuidv7":"U U I D v seven","UUID_TO_BIN.":"U U I D to bin.","MySQL,":"my sequel,","Postgres,":"post gres,","Postgres":"post gres","bigint":"big int","uuid":"U U I D","ids":"I Ds","id":"I D","id.":"I D.","id?":"I D?","ids.":"I Ds.","ids,":"I Ds,","Auto-increment?":"Auto increment?","Auto-increment":"Auto increment","auto-increment":"auto increment","ShopLane,":"Shop Lane,","ShopLane":"Shop Lane","ShopLane's":"Shop Lane's","trade-off.":"trade off.","time-ordered":"time ordered","built-in":"built in"}
def spk(tok):
    m=re.match(r"^(.*?)([,.?!:]*)$",tok); core,post=m.groups()
    if tok in WORD: return WORD[tok]
    if core in WORD: return WORD[core]+post
    return tok
