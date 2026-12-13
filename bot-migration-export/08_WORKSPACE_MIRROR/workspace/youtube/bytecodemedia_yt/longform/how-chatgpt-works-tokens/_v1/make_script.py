import json
S=[]
def add(narr, **v): S.append({"narration": narr, **v})
TOY=open("demo/toy_next_word.py").read().splitlines()
TOK=open("demo/tokens.py").read().splitlines()
assert len(TOY)==32 and len(TOK)==17
def code(f,a,b,hl=()):
    src=TOY if f=="toy_next_word.py" else TOK
    return {"file":f,"start":a,"lines":src[a-1:b],"hl":list(hl)}
P=lambda s:["p",s];O=lambda s:["o",s];G=lambda s:["g",s];R=lambda s:["r",s];D=lambda s:["d",s];Y=lambda s:["y",s]
EN=[["How",5299],[" are",553],[" you",481],["?",30]]
UR4=[["آپ",195767],[" کیسے",179928],[" ہیں",12406],["؟",11388]]
UR16=[[f"b{i+1}",x] for i,x in enumerate([148,95,68483,46693,14728,20665,151,240,220,151,223,14728,150,118,148,253])]
# 0 HOOK: tiles every ~1s
add("ChatGPT never reads your words. It reads tokens. Here is the real count. How are you, in English: four tokens. The same question in Urdu: sixteen tokens with the GPT four tokenizer, and four with the newer GPT four o one. By the end, you will see every step from your text to its answer.",
    kind="hook", big=["HOW CHATGPT", "WORKS"], problem="IT NEVER READS YOUR WORDS",
    tiles=[{"t":2.2,"label":"English","chips":EN,"count":"4 tokens"},{"t":6.0,"label":"Urdu, GPT-4 tokenizer","chips":UR16,"count":"16 tokens","urdu":False},{"t":10.5,"label":"Urdu, GPT-4o tokenizer","chips":UR4,"count":"4 tokens","urdu":True}])
# 1 the map preview
add("This is the whole map we will build, one box at a time. Text, tokenizer, token I Ds, the model, probabilities, temperature, and the next token, which loops back in. Everything you see is a real run on my machine. No live A I is called anywhere in this video.",
    kind="map", sec="00", title=["The whole ", "map"], nodes=7, active=-1, reveal=True)
# 01
add("Step one. Your message is plain text. Before any model sees it, a tokenizer chops it into pieces called tokens. A token can be a whole word, part of a word, a space plus a word, or even a single byte.",
    kind="sec", sec="01", title=["Text becomes ", "tokens"], nodes=2, active=1,
    detail={"type":"chips","rows":[{"label":"How are you?","chips":EN}]})
add("Common words get one token. How, are, you, and the question mark: four tokens. Notice the space is glued to the front of the word. Space are, space you. That is normal for this kind of tokenizer.",
    kind="sec", sec="01", title=["Text becomes ", "tokens"], nodes=2, active=1,
    detail={"type":"chips","rows":[{"label":"English: 4 tokens","chips":EN}],"note":"the space is part of the token: ' are', ' you'"})
add("Rarer words get split. Unbelievable becomes three pieces: u n, b e l, and i e v a b l e. The tokenizer learned these pieces from huge amounts of text, using a method called byte pair encoding. Frequent chunks become single tokens. Rare ones stay split.",
    kind="sec", sec="01", title=["Rare words get ", "split"], nodes=2, active=1,
    detail={"type":"chips","rows":[{"label":"unbelievable: 3 tokens","chips":[["un",373],["bel",9880],["ievable",45794]]}],"note":"byte pair encoding (BPE): frequent chunks merge"})
add("Emoji are stranger. I love pizza, plus the pizza emoji, is five tokens. The emoji itself is four bytes, and it gets cut into two tokens: three bytes, then one byte. Neither half is a picture on its own.",
    kind="sec", sec="01", title=["Emoji split into ", "bytes"], nodes=2, active=1,
    detail={"type":"chips","rows":[{"label":"I love pizza + emoji: 5 tokens","chips":[["I",40],[" love",3047],[" pizza",27941],[" 🍕 bytes 1-3",197348],["byte 4",243]]}],"note":"one emoji = 4 bytes = 2 tokens here"})
# 02 ids
add("Step two. The model never sees the letters either. Each token is swapped for a number, its I D in a fixed vocabulary. How is fifty two ninety nine. Question mark is thirty. These numbers are all the model actually gets.",
    kind="sec", sec="02", title=["Tokens become ", "numbers"], nodes=3, active=2,
    detail={"type":"chips","rows":[{"label":"How are you?  ->  token IDs","chips":EN,"ids":True}],"note":"IDs from the GPT-4o tokenizer (o200k_base)"})
add("Here is the real script. Seventeen lines of Python, using tiktoken, the open source tokenizer library. It loads two encodings, one that tiktoken maps to GPT four, and one it maps to GPT four o, and prints the token I Ds and pieces.",
    kind="sec", sec="02", title=["The real ", "script"], nodes=3, active=2,
    detail={"type":"code","code":code("tokens.py",1,17,[2,10,12,13])})
# 03 languages
add("And this is the result that surprised me. English, How are you: four tokens in both. The same question in Urdu: sixteen tokens with the GPT four encoding. Many Urdu letters got split into raw bytes. With the newer encoding: four tokens.",
    kind="sec", sec="03", title=["Languages don't cost the ", "same"], nodes=3, active=2,
    detail={"type":"term","lines":[P("$ python tokens.py"),Y("== cl100k_base   (tiktoken: GPT-4)"),O("English    4 tokens  [4438, 527, 499, 30]"),R("Urdu      16 tokens  [148, 95, 68483, 46693, ...]"),D(""),Y("== o200k_base    (tiktoken: GPT-4o)"),O("English    4 tokens  [5299, 553, 481, 30]"),G("Urdu       4 tokens  [195767, 179928, 12406, 11388]")]})
add("Why does that matter? Limits and prices are counted in tokens. A context window is a token budget. A P I pricing is per token. So the same message can cost four times as much, and fill the window four times faster, just because of the language and the tokenizer.",
    kind="sec", sec="03", title=["Tokens are the ", "budget"], nodes=3, active=2,
    detail={"type":"compare","a":["English","4 tokens"],"b":["Urdu (GPT-4 enc.)","16 tokens"],"c":["Urdu (GPT-4o enc.)","4 tokens"],"note":"context limits and API prices are counted in tokens"})
# 04 model
add("Step three, the model. ChatGPT runs on large language models built on the transformer architecture. Its job sounds almost too simple. Given all the tokens so far, give a probability for every possible next token in the vocabulary.",
    kind="sec", sec="04", title=["The model predicts the ", "next token"], nodes=5, active=3,
    detail={"type":"big","text":"It doesn't look up answers.","sub":"It scores every possible next token."})
add("That is all one step does: a list of probabilities. Not a sentence. Not a fact from a database. Just a score for each candidate token. To show how that works without faking anything, I built a tiny model on my machine.",
    kind="sec", sec="04", title=["One step = ", "probabilities"], nodes=5, active=4,
    detail={"type":"bars","label":"after 'the'  (toy model, T = 1.0)","bars":[["cat",0.33],["dog",0.25],["rug",0.17],["mat",0.08],["fish",0.08],["bone",0.08]]})
# 05 toy
add("Big warning first. This is a toy. It is not a transformer, and it is nothing like ChatGPT's scale. It is a word bigram model: it counts which word follows which, in three lines of training text. But the predict, then sample loop is the same idea.",
    kind="sec", sec="05", title=["A toy model, ", "NOT a transformer"], nodes=5, active=3,
    detail={"type":"code","code":code("toy_next_word.py",1,11,[1,9,10,11]),"warn":"TOY MODEL: word bigram counts, NOT a transformer"})
add("The whole thing is thirty two lines of Python, comments and blank lines included. Probs turns counts into scores, divides them by the temperature, and normalizes them so they add up to one. Generate picks the next word at random, weighted by those probabilities, then repeats.",
    kind="sec", sec="05", title=["32 lines, ", "start to end"], nodes=5, active=4,
    detail={"type":"code","code":code("toy_next_word.py",13,26,[15,16,18,25]),"warn":"TOY MODEL: NOT a transformer"})
# 06 temperature
add("Now temperature, the real run. At zero point two, the model is confident: cat gets seventy nine percent, dog nineteen. The output is the safe, repetitive choice. Low temperature means the top token wins almost every time.",
    kind="sec", sec="06", title=["Temperature: ", "low"], nodes=6, active=5,
    detail={"type":"bars","label":"after 'the'  T = 0.2   (real run)","bars":[["cat",0.79],["dog",0.19],["rug",0.02],["mat",0.0],["fish",0.0],["bone",0.0]],"gen":"the dog . the cat sat on the cat"})
add("At one point zero, you get the real counts from the training text. Cat thirty three percent, dog twenty five, rug seventeen. More variety. The generated line goes somewhere else: the rug, the cat ate the rug.",
    kind="sec", sec="06", title=["Temperature: ", "1.0"], nodes=6, active=5,
    detail={"type":"bars","label":"after 'the'  T = 1.0   (real run)","bars":[["cat",0.33],["dog",0.25],["rug",0.17],["mat",0.08],["fish",0.08],["bone",0.08]],"gen":"the rug . the cat ate the rug ."})
add("At two point zero, the bars flatten. Rare words like mat and fish get real chances. That is why high temperature feels creative, and also why it drifts into nonsense faster. Same model, same counts. Only the sampling changed.",
    kind="sec", sec="06", title=["Temperature: ", "high"], nodes=6, active=5,
    detail={"type":"bars","label":"after 'the'  T = 2.0   (real run)","bars":[["cat",0.25],["dog",0.21],["rug",0.17],["mat",0.12],["fish",0.12],["bone",0.12]],"gen":"the rug . the mat . the rug ."})
# 07 loop
add("The last step closes the loop. The chosen token is added to the end of the text, and the whole thing runs again for the next token. And again. A long answer is hundreds of these steps, one token at a time. That is why you see the reply stream in.",
    kind="sec", sec="07", title=["One token at a ", "time"], nodes=7, active=6, loop=True,
    detail={"type":"stream","tokens":["The"," cat"," sat"," on"," the"," mat","."]})
add("Here is the big difference from my toy. My model only looks at the last word. A transformer uses attention to weigh every token in its context window at once. That is how it keeps track of a long conversation, until the window runs out of tokens.",
    kind="sec", sec="07", title=["Toy vs ", "transformer"], nodes=7, active=3, loop=True,
    detail={"type":"vs","a":["TOY (bigram)","looks at the last word only","counts from 3 lines"],"b":["TRANSFORMER","attention over the context window","trained on huge text"]})
# 08 why
add("So what does this change for you? Three things. One: prompts and replies cost tokens, so short and clear is cheaper. Two: long chats eventually fall out of the context window. Three: the model sees tokens, not letters, which is one reason it can stumble on spelling and letter counting.",
    kind="sec", sec="08", title=["What this means for ", "you"], nodes=7, active=-1, loop=True,
    detail={"type":"cards","items":[["COST","you pay per token"],["MEMORY","window = token budget"],["SPELLING","sees tokens, not letters"]]})
# recap
add("Let's connect the dots. Text goes into the tokenizer. Tokens become I Ds. The model scores every next token. Temperature shapes the choice. One token comes out and loops back in. That is the core of how ChatGPT writes, one token at a time.",
    kind="recap", sec="09", title=["Connect the ", "dots"])
add("Try it yourself: count the tokens in your own language, and tell me in the comments what you got. Then watch how to build your own M C P server in Python, and subscribe for more.",
    kind="end", big=["COUNT YOUR", "TOKENS"], sub="which language costs the most? comment below")
TRAIN=dict(narration="Where do those probabilities come from? Training. The model reads enormous amounts of text and, again and again, tries to predict the next token, adjusting itself every time it is wrong. ChatGPT was then fine tuned with human feedback, so its answers follow instructions and sound like an assistant.",
    kind="sec", sec="04", title=["Where scores come ", "from"], nodes=5, active=3,
    detail={"type":"cards","items":[["PRETRAIN","predict the next token on huge text"],["FINE-TUNE","human feedback shapes answers"],["RESULT","good guesses, not lookups"]]})
WRONG=dict(narration="This also explains confident mistakes. The model always produces a likely next token, whether or not a true answer exists in what it learned. A fluent sentence is not proof of a fact. That is why you still check code, numbers, and sources it gives you.",
    kind="sec", sec="07", title=["Fluent is not ", "true"], nodes=7, active=4, loop=True,
    detail={"type":"big","text":"Likely is not the same as true.","sub":"always verify code, numbers and sources"})
S.insert(19, WRONG); S.insert(11, TRAIN)
json.dump({"title":"How ChatGPT Works","scenes":S},open("script.json","w"),indent=1,ensure_ascii=False)
print(len(S),"scenes",sum(len(s["narration"].split()) for s in S),"words")
