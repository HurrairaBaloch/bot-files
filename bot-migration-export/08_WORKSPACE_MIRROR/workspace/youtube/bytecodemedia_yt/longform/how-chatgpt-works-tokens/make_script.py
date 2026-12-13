import json
P = [["Write",10930],[" a",261],[" birthday",17715],[" message",3176],[" for",395],[" my",922],[" mom",3317]]
S = []
def add(narr, kind, **kw): S.append(dict(narration=" ".join(narr.split()), kind=kind, **kw))

add("You type, write a birthday message for my mom, and press Enter. ChatGPT never reads those words. It reads seven numbered pieces. Then it plays one guessing game, over and over.",
    "hook", big=["HOW CHATGPT","WORKS"], sub="WHAT HAPPENS AFTER YOU PRESS ENTER", chips=P,
    cues=["Write","a","birthday","message","for","my","mom,"], count_at="seven")
add("Here is the whole machine, in one picture. Your prompt becomes tokens, tokens become numbers, attention mixes in meaning, and the model guesses the next word, again and again. By the end of this video, every box will make sense. No live AI is called here. Every number is a real run on my machine, or clearly marked as a toy.",
    "map", sec="00", title=["The whole ","machine"], grow=7, sats=5, teaser=True)
add("So let's follow one prompt all the way through. Write a birthday message for my mom. The moment you press Enter, your text is sent to the model, along with the rest of the chat. There is no database of answers waiting somewhere. The reply does not exist yet. It will be built one piece at a time.",
    "prompt", sec="01", title=["You press ","Enter"], grow=1, sats=0, reply=False)
add("Here is the kind of reply you might get. This is an illustration, not real ChatGPT output. Notice how it arrives: a few letters at a time, never all at once. That streaming is a clue to how the whole thing works, and we will come back to it.",
    "prompt", sec="01", title=["The reply ","streams in"], grow=1, sats=0, reply=True)
add("Chapter two. Before the model sees anything, a tokenizer chops your text into pieces called tokens. Here is the real output from tiktoken, the open source tokenizer library. Our prompt is seven tokens. Write, space a, space birthday, space message, space for, space my, space mom.",
    "chips", sec="02", title=["Your words become ","tokens"], grow=2, sats=0, tag="REAL OUTPUT  |  tiktoken 0.14.0  |  o200k_base",
    rows=[dict(label="Write a birthday message for my mom", chips=P, count="7 tokens", at="seven")])
add("Notice the spaces. They are glued to the front of the word. And tiny changes matter. Birthday with a space in front is one token. Birthday with no space is a different token, with a different number. Birthday with a capital B is a third one. To the model, these are three separate pieces.",
    "chips", sec="02", title=["Spaces and capitals ","matter"], grow=2, sats=0, tag="REAL OUTPUT  |  o200k_base",
    rows=[dict(label="with a space", chips=[[" birthday",17715]], count="1 token", at="front"),
          dict(label="no space", chips=[["birthday",117646]], count="1 token", at="no"),
          dict(label="capital B", chips=[[" Birthday",41769]], count="1 token", at="capital")])
add("Common words get one token. Rare words get split. Unbelievable is three pieces. Strawberry is three too: s t, r a w, and berry. The model never sees the letters inside a token. That is one reason it can stumble when you ask it to count the r's in strawberry.",
    "chips", sec="02", title=["Rare words get ","split"], grow=2, sats=0, tag="REAL OUTPUT  |  o200k_base",
    rows=[dict(label="unbelievable", chips=[["un",373],["bel",9880],["ievable",45794]], count="3 tokens", at="Unbelievable"),
          dict(label="strawberry", chips=[["st",302],["raw",1618],["berry",19772]], count="3 tokens", at="Strawberry")],
    note="How many r's? The model sees 3 pieces, not 10 letters", note_at="count")
add("Languages are not equal either. How are you, in English, is four tokens. The same question in Urdu was sixteen tokens on the older G P T four tokenizer, because many letters fell apart into raw bytes. The newer G P T four oh tokenizer has about two hundred thousand pieces in its vocabulary, twice as many, and gets it down to four.",
    "chips", sec="02", title=["Languages don't cost the ","same"], grow=2, sats=0, tag="REAL OUTPUT  |  tiktoken 0.14.0",
    rows=[dict(label="English: How are you?   (GPT-4o tokenizer)", chips=[["How",5299],[" are",553],[" you",481],["?",30]], count="4 tokens", at="English,"),
          dict(label="Urdu, GPT-4 tokenizer (cl100k_base, 100,277 pieces)", chips=[["b",x] for x in [148,95,68483,46693,14728,20665,151,240,220,151,223,14728,150,118,148,253]], count="16 tokens", at="sixteen", small=True),
          dict(label="Urdu, GPT-4o tokenizer (o200k_base, 200,019 pieces)", chips=[["آپ",195767],[" کیسے",179928],[" ہیں",12406],["؟",11388]], count="4 tokens", at="newer", urdu=True)])
add("This is the whole script. Eighteen lines of Python. No A P I key, no model, just the tokenizer. And this matters for you, because limits and prices are counted in tokens, not words. The same message can cost four times more on the older tokenizer, just because of the language it is written in.",
    "code", sec="02", title=["The real ","script"], grow=2, sats=0, file="tokens.py", code="demo/tokens.py",
    term=["$ python tokens.py","== o200k_base  (vocab size 200019)","English     4 tokens  [5299, 553, 481, 30]","Long word   3 tokens  [373, 9880, 45794]","Strawberry  3 tokens  [302, 1618, 19772]","Urdu        4 tokens  [195767, 179928, ...]","== cl100k_base  (vocab size 100277)","Urdu       16 tokens  [148, 95, 68483, ...]"])
add("Chapter three. The model cannot read text at all, so every token is swapped for its I D, a fixed number in the vocabulary. Space birthday is token seventeen thousand, seven hundred and fifteen. Space mom is three thousand, three hundred and seventeen. But an I D is only a label, like a locker number. Locker thirty is not more similar to locker thirty one.",
    "ids", sec="03", title=["Tokens become ","numbers"], grow=3, sats=0, chips=P)
add("So each I D is looked up in a big table and turned into an embedding: a long list of numbers that the model learned in training. Words that are used in similar ways end up with similar lists. Here is a toy with just three made up numbers per word. Mom and mother score zero point nine nine. Mom and cake, only zero point one six.",
    "emb", sec="03", title=["Numbers become ","meaning"], grow=4, sats=0)
add("Real models use far more numbers. In the G P T three paper from twenty twenty, every token became a list of twelve thousand, two hundred and eighty eight numbers, inside a model with a hundred and seventy five billion parameters. Parameters are the knobs that training tunes. OpenAI has not published these numbers for the models behind ChatGPT today.",
    "bignum", sec="03", title=["Real models are ","huge"], grow=4, sats=0,
    nums=[["12,288","numbers per token","twelve"],["175 billion","parameters","hundred"],["96","layers","knobs"]],
    src="Source: Brown et al. 2020, Language Models are Few-Shot Learners (GPT-3), Table 2.1")
add("Chapter four, the clever part. Words change meaning based on their neighbours. Mom next to birthday message means you want something warm, short, and personal. The model needs a way for every token to look at the others. That way is called attention.",
    "attn", sec="04", title=["Every word looks at the ","others"], grow=5, sats=0, weights=False)
add("With attention, each position scores every earlier token: how much does this one matter to me right now? Those scores become weights that add up to one. In this toy, with made up scores, the next word leans most on birthday and mom, and barely on a and for. A real model learns these weights by itself.",
    "attn", sec="04", title=["Attention ","weights"], grow=5, sats=0, weights=True, w=[0.14,0.05,0.30,0.11,0.05,0.08,0.28])
add("This idea is the heart of the transformer, the design from a twenty seventeen paper called Attention Is All You Need. A transformer stacks the same block many times: attention, then a small neural network. G P T three had ninety six of these layers. Each layer refines every token's numbers a little more.",
    "layers", sec="04", title=["The ","transformer"], grow=5, sats=0)
add("And attention does not run just once per layer. It runs many attention heads side by side. Different heads can end up tracking different patterns, like grammar, or which word a pronoun points to. Nobody programs those roles. They emerge in training. By the last layer, the numbers at the end of your prompt hold a rich idea of what should come next.",
    "heads", sec="04", title=["Many heads at ","once"], grow=5, sats=0)
add("Chapter five. Here is the surprise. After all that work, the model does not output a sentence. It outputs one list: a probability for every token in its vocabulary. Every one of those two hundred thousand pieces gets a score. Happy might score high. Dear might score high. Banana gets almost nothing.",
    "vocab", sec="05", title=["One list of ","probabilities"], grow=6, sats=0)
add("To show this without faking anything, I built a tiny model. Big warning: this is a toy. It is not a transformer. It just counts which word follows which, in six made up birthday lines. After the word happy, it says: birthday eighty percent, day twenty percent. That list is all one step produces.",
    "bars", sec="05", title=["A toy model, ","not a transformer"], grow=6, sats=0, after="happy",
    sets=[[["birthday",0.80],["day",0.20]]], set_at=["happy,"], show_train=True)
add("Chapter six. So how do you get a whole message? The model picks one token from that list, adds it to the end of the text, and runs everything again, with the new token included. Happy. Then birthday. Then to, you, mom, exclamation mark. Each new word is one full trip through the machine.",
    "loop", sec="06", title=["Pick one word, then ","loop"], grow=7, sats=0,
    gen=["happy","birthday","to","you","mom","!"], gen_at=["Happy.","birthday.","to,","you,","mom,","exclamation"])
add("That is why the answer streams in. You are literally watching the loop run. A long reply is hundreds of trips, and each one rereads everything so far. It is also why the model can't go back and edit an earlier word. Once a token is picked, it becomes part of the input for every step after it.",
    "loop2", sec="06", title=["Why answers ","stream"], grow=7, sats=0)
add("Chapter seven, why it forgets. The model has no memory between those trips. Every step, it rereads the whole conversation as tokens: your messages, its replies, and any hidden instructions. The most tokens it can take in at once is called the context window.",
    "window", sec="07", title=["Why it ","forgets"], grow=7, sats=1, phase=0)
add("Windows have grown a lot. G P T three handled two thousand and forty eight tokens. G P T four oh, for example, had a window of a hundred and twenty eight thousand. That sounds endless, but a long chat, pasted code, and documents all fill it up.",
    "bignum", sec="07", title=["How big is the ","window?"], grow=7, sats=1,
    nums=[["2,048","tokens  (GPT-3, 2020)","two"],["128,000","tokens  (GPT-4o)","G#1"]],
    src="Sources: GPT-3 paper (Brown et al. 2020); OpenAI model docs, GPT-4o: 128,000 context window")
add("When a conversation outgrows the window, something has to go. The oldest tokens get dropped, or summarized by the app. So if you told it your mom's name an hour ago, that may simply not be in the window any more. It did not forget like a person. It was never shown those tokens this time.",
    "window", sec="07", title=["The oldest tokens ","fall out"], grow=7, sats=1, phase=1)
add("Chapter eight. Why does the same prompt give a different birthday message each time? Because picking the token is a dice roll, weighted by the probabilities. A setting called temperature controls how adventurous that roll is. Here is my toy again, after the word mom.",
    "bars", sec="08", title=["Same prompt, different ","answer"], grow=7, sats=2, after="mom",
    sets=[[["!",0.67],["ever",0.17],[".",0.17]]], set_at=["mom."], temps=["T = 1.0"])
add("At temperature one, it uses the real counts: exclamation mark sixty seven percent, ever and full stop seventeen each. At zero point two, the top choice takes almost everything: the safe word wins every time. At two, the bars flatten and rarer words get a real chance. Same model, same counts. Only the dice changed.",
    "bars", sec="08", title=["The temperature ","dial"], grow=7, sats=2, after="mom",
    sets=[[["!",0.67],["ever",0.17],[".",0.17]],[["!",1.00],["ever",0.00],[".",0.00]],[["!",0.50],["ever",0.25],[".",0.25]]],
    set_at=["one,","zero","two,"], temps=["T = 1.0","T = 0.2","T = 2.0"])
add("That is the trade off. Low temperature is predictable, good for code and facts. Higher temperature is more varied, good for brainstorming, but more likely to drift off track. Many apps let you adjust it, or quietly pick it for you.",
    "cards", sec="08", title=["Low vs high ","temperature"], grow=7, sats=2,
    items=[["LOW","predictable","code, facts","Low"],["HIGH","varied","brainstorming","Higher"]])
add("Chapter nine. Where do all those probabilities come from? Training. The first stage is called pre training. The model reads an enormous amount of text and plays one game, billions of times: hide the next token, and guess it. When the guess is wrong, every parameter gets nudged a tiny bit, so the right token becomes a little more likely.",
    "train", sec="09", title=["Where the guesses come ","from"], grow=7, sats=3)
add("Nobody writes rules about grammar, facts, or birthday messages. They soak in as side effects of getting better at guessing. But a model fresh out of pre training is a text continuer, not an assistant. Ask it a question, and it might just write more questions, because that is what often follows a question in text online.",
    "continuer", sec="09", title=["A text continuer, not an ","assistant"], grow=7, sats=3)
add("Chapter ten, teaching it manners. Next comes fine tuning. People write example conversations: a prompt, and a good reply. The model trains on those and learns the shape of a helpful answer. This is called supervised fine tuning.",
    "stages", sec="10", title=["Teaching it ","manners"], grow=7, sats=4, upto=2)
add("Then comes R L H F, reinforcement learning from human feedback. The model writes several answers to the same prompt. People rank them, best to worst. A separate reward model learns to predict those rankings, and the chat model is trained to earn a higher reward. OpenAI described this in its Instruct G P T paper, and said ChatGPT was trained the same way.",
    "rlhf", sec="10", title=["Human ","feedback"], grow=7, sats=4)
add("Chapter eleven, why it makes things up. Look at the loop again. At every step, the model must output a likely next token. There is no step that checks a fact against a source. If the true answer was rare or missing in training, a fluent guess still comes out, in the same confident tone.",
    "nocheck", sec="11", title=["Why it makes things ","up"], grow=7, sats=5)
add("OpenAI's own research from twenty twenty five adds a second reason. Training and tests usually score a right answer as one point, and I don't know as zero. Their example: asked for someone's birthday it doesn't know, a guess like September tenth has a one in three hundred and sixty five chance of being right. Saying I don't know is a guaranteed zero. So guessing wins on the scoreboard.",
    "exam", sec="11", title=["Guessing beats ","I don't know"], grow=7, sats=5)
add("So models learn to guess when unsure. Newer models are better at admitting uncertainty, but no model is immune. That is why you still check code, numbers, names, and sources. A fluent answer is not the same as a true one.",
    "cards", sec="11", title=["Fluent is not ","true"], grow=7, sats=5,
    items=[["CODE","run it","code,"],["NUMBERS","recompute","numbers,"],["NAMES","verify","names,"],["SOURCES","open them","sources."]])
add("Let's connect the dots. You press Enter. Your prompt is cut into tokens. Tokens become I Ds, then embeddings. Attention mixes in context, layer after layer. The model scores every possible next token, temperature shapes the pick, and the loop runs again until the reply is done. The context window limits what it can see. Pre training taught it language. Fine tuning and human feedback taught it to help. And because it predicts instead of looking things up, it can sound sure and still be wrong.",
    "recap", sec="12", title=["Connect the ","dots"])
add("Try it yourself: paste a sentence in your own language into a token counter, and tell me the number in the comments. Then watch how AI tools connect to your own data, in my M C P server video. And subscribe, so the next one finds you.",
    "end")
json.dump({"title":"How ChatGPT Works","scenes":S}, open("script.json","w"), ensure_ascii=False, indent=1)
print(len(S), "scenes", sum(len(s["narration"].split()) for s in S), "words")
