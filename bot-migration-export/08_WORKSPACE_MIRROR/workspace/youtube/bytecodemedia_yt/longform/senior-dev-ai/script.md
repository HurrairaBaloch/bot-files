# How Senior Developers Use AI in 2026: 7 Rules

**Duration:** 343.15s (5:43) | **Voice:** Kokoro-82M af_heart @ 0.98 | **Format:** 1920x1080 30fps H.264/AAC

**Format reference:** numbered 'N rules of a senior dev' listicle (structure only; all content, code and visuals original).

## Target searches
- how senior developers use ai
- ai coding best practices
- how to use ai for coding

## Hooks (5 written, 2 kept)
- **H1 (chosen):** "You use AI to write code, but senior developers follow seven rules most people break. This function came straight from an AI. It looks clean, it runs, and it silently skips your first ten users. By rule three, you'll catch bugs like this with one line." (specificity 7 + 'first ten users'; 'You' is word 1; stakes: skipped users; curiosity: how does rule 3 catch it; artifact on screen at 0:00)
- **H2 (kept):** "Your AI assistant just invented a function argument that doesn't exist. Senior developers have seven rules that catch that before it ships." (strong stakes, but the artifact appears at rule 6, too late to prove the payoff)
- **H3:** "You're prompting AI like a junior. Here's what senior developers type instead, across seven rules." (good address, weaker stakes)
- **H4:** "Senior developers use AI every day, but they never trust it. Here are their seven rules, with real code." (no 'you' in first 6 words; reads like a summary)
- **H5:** "This AI code passed review and still broke page one. Seven senior rules, and rule four protects your API keys." (two ideas in one hook)

On-screen text 0-2s: "AI wrote this. Spot the bug?" (differs from the spoken line).

Turn (0:16): "So here are the seven rules senior developers use with AI in 2026, each one with real code."

CTA (one, at close): "Which rule do you break the most? Tell me the number in the comments." End screen-friendly last 17s.

## Chapters
- 00:00 The AI bug that skips page 1
- 00:28 Rule 1: Review AI code like a PR
- 01:09 Rule 2: Context, not wishes
- 01:52 Rule 3: Tests before code
- 02:27 Rule 4: No secrets in prompts
- 03:11 Rule 5: Let AI read legacy code
- 03:49 Rule 6: Verify with tools, not vibes
- 04:49 Rule 7: When to skip AI
- 05:13 Recap: all 7 rules
- 05:25 Which rule do you break?

## Scenes

### 1. [00:00-00:15] `code`: AI wrote this. Spot the bug?

```python
# AI draft: "paginate the users list"
def paginate(items, page, size=10):
    start = page * size
    return items[start:start + size]

users = list(range(1, 26))  # ids 1..25
first = paginate(users, page=1)
print("page 1 starts at id:", first[0])
```
Output: page 1 starts at id: 11  (verified by running)

> You use AI to write code, but senior developers follow seven rules most people break. This function came straight from an AI. It looks clean, it runs, and it silently skips your first ten users. By rule three, you'll catch bugs like this with one line.

### 2. [00:15-00:28] `title`: 7 RULES. REAL CODE.

> So here are the seven rules senior developers use with AI in twenty twenty-six, each one with real code. No hype. Just the habits that make AI faster without making you sloppy.

### 3. [00:28-00:32] `rule`: AI drafts. You own the review.

> Rule one. AI writes the first draft, but you own the review.

### 4. [00:32-00:54] `code`: Review it like a pull request

```python
def paginate(items, page, size=10):
    if page < 1:
        raise ValueError("page starts at 1")
    start = (page - 1) * size
    return items[start:start + size]

users = list(range(1, 26))
p1 = paginate(users, 1)
print("page 1:", p1[0], "to", p1[-1])
print("page 3:", paginate(users, 3))
```
Output: page 1: 1 to 10 | page 3: [21, 22, 23, 24, 25]  (verified by running)

> Read AI code like a pull request from a confident new hire. The draft assumed pages start at zero, but your product starts at one. So the review adds a guard for page zero, and subtracts one before slicing. Now page one starts at id one, and the last page is short, like it should be. If you can't explain every line, you can't merge it.

### 5. [00:54-01:09] `bullets`: Your 4-point review pass

> A quick review pass checks four things. Edge cases, like page zero or an empty list. What happens on errors. Whether the names match your domain. And security, because AI will happily write code that trusts user input.

### 6. [01:09-01:12] `rule`: Context, not wishes.

> Rule two. Give AI context, not wishes.

### 7. [01:12-01:37] `prompts`: Same task, two prompts

> A junior types: make this endpoint faster. A senior gives the stack, FastAPI and Postgres sixteen. The symptom: the orders endpoint is slow under load. The evidence: the handler and the explain analyze output. One constraint: no schema changes. And the output: two options with trade-offs, and no code yet. One prompt gets confident, generic advice. The other gets a plan you can check.

### 8. [01:37-01:52] `layers`: The 4-part senior prompt

> That's the pattern. Context: the stack, the versions, and the real files. Constraints: what must not change. Output format: options, a diff, or tests. And done when: how you'll check the answer. Vague prompts get vague code.

### 9. [01:52-01:55] `rule`: Tests first. Code second.

> Rule three. Make AI write the tests first.

### 10. [01:55-02:14] `code`: Tests from the spec, not the code

```python
import pytest
from pager import paginate

USERS = list(range(1, 26))

def test_first_page_starts_at_one():
    assert paginate(USERS, 1)[0] == 1

def test_last_page_is_partial():
    assert paginate(USERS, 3) == [21, 22, 23, 24, 25]

def test_page_zero_is_rejected():
    with pytest.raises(ValueError):
        paginate(USERS, 0)
```

> Before any implementation, ask AI for tests from the spec, then read them. Three tests: the first page starts at id one, the last page holds only five users, and page zero raises a value error. Tests are short, so you can actually check them. That's where your judgment goes.

### 11. [02:14-02:27] `terminal`: Draft fails. Review passes.

> Run them against the AI draft, and all three fail. Assert eleven equals one. That's the bug from the start of this video, caught in one line. Run them against the reviewed version, and all three pass.

### 12. [02:27-02:31] `rule`: No secrets. No prod data.

> Rule four. Never paste secrets or production data into a prompt.

### 13. [02:31-02:52] `compare`: What goes in the chat box

> Keys, tokens, and env files don't belong in a chat box. Neither do customer emails, or a dump of your production database. OWASP's top ten for LLM apps lists sensitive information disclosure as a core risk. Paste redacted logs, fake sample rows, the schema instead of the data, and the error with its stack trace.

### 14. [02:52-03:11] `code`: Redact before you paste

```python
import re

KEY = r"sk_live_\w+"
EMAIL = r"[\w.+-]+@[\w-]+\.\w+"

def redact(text):
    text = re.sub(KEY, "[API_KEY]", text)
    return re.sub(EMAIL, "[EMAIL]", text)

log = "charge failed sk_live_9f2Kx ana@shop.io"
print(redact(log))
```
Output: charge failed [API_KEY] [EMAIL]  (verified by running)

> Better yet, automate it. A tiny redact function masks anything that looks like a live API key, then any email address, before the log leaves your machine. The AI still sees the error. It never sees the secret. And use the AI tool your company approved, because that's where the data policy lives.

### 15. [03:11-03:16] `rule`: Let it read code for you.

> Rule five. Use AI to read unfamiliar code, not just to write it.

### 16. [03:16-03:31] `steps`: The code-reading prompt

> When you inherit a legacy file, ask for three things. Explain it line by line. List the side effects, like writes, network calls, or global state. And name the inputs that break it. Then prove the claim yourself with one quick run.

### 17. [03:31-03:49] `code`: Legacy one-liner, explained

```python
def bucket(xs):
    return {k: [x for x in xs if x[0] == k]
            for k in {x[0] for x in xs}}

# AI: "groups strings by first letter,
#      and crashes on an empty string"
try:
    bucket(["api", "app", ""])
except IndexError as e:
    print("IndexError:", e)
```
Output: IndexError: string index out of range  (verified by running)

> Here's a cryptic one-liner from an old utils file. The AI says it groups strings by their first letter, and that it crashes on an empty string. Don't take its word for it. Call it with an empty string, and you get an index error. Now you understand the code, and you found a real bug.

### 18. [03:49-03:53] `rule`: Verify with tools, not vibes.

> Rule six. Verify with the compiler, the tests, and the docs.

### 19. [03:53-04:11] `terminal`: AI invented an argument

> AI often invents APIs that sound right. Here, it passes retries equals three to requests dot get. That argument doesn't exist. Run it, and Python tells you immediately: unexpected keyword argument, retries. One run beats a confident paragraph.

### 20. [04:11-04:28] `code`: The real fix, from the docs

```python
import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

s = requests.Session()
retry = Retry(total=3, backoff_factor=0.5,
              status_forcelist=[502, 503, 504])
s.mount("https://", HTTPAdapter(max_retries=retry))
print(s.adapters["https://"].max_retries.total)
```
Output: 3  (verified by running)

> The real fix is in the requests and urllib3 docs. Create a session, then build a Retry with a total of three, a back-off, and the status codes worth retrying. Mount it on an HTTP adapter. Now the session really retries, and the check prints three.

### 21. [04:28-04:49] `flow`: Before you trust an answer

> So every answer goes through the same gates: the type checker, your tests, and the official docs. Packages too. A USENIX Security twenty twenty-five study found nearly one in five package names suggested by code models didn't exist, and attackers can register those names. Check that a package is real before you install it.

### 22. [04:49-04:52] `rule`: Know when to skip AI.

> Rule seven. Know when not to use AI at all.

### 23. [04:52-05:13] `compare`: Keep it vs hand it off

> Keep the high-stakes calls: authentication and crypto choices, the root cause of an incident, and any code you can't verify. And if you're still learning the basics, write them yourself first. Hand AI the boring parts: boilerplate, test scaffolds, explaining legacy code, regex and SQL drafts, docs and commit messages.

### 24. [05:13-05:25] `board`: The 7 rules

> So, the seven rules. AI drafts, you review. Context, not wishes. Tests first. No secrets, no production data. Let it read code. Verify with tools. And know when to skip it.

### 25. [05:25-05:43] `endcard`: Which rule do you / break the most?

> Which rule do you break the most? Tell me the number in the comments. And if you want to see AI used the right way on a real tool, the next video on screen walks through one, with real code.
