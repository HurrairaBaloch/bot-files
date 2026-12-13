# How Git Works - script (voice: edge-tts en-US-AndrewNeural +8%)

## hook
A Git branch can be a tiny 41-byte file. Just 40 characters — a commit ID — and a newline. That's it. So how does Git track a whole project with something so small? Let's see how Git works, step by step, in simple English.

## what
First, what is Git? Git is a version control system. It saves the history of your files, so you can go back, try ideas, and work with other people. It is free, open source, and distributed: every copy of the repo can have the full history.

## snapshot
Here's the key idea. Git does not store your project as a list of diffs, or only what changed. Each commit is a snapshot of all your tracked files at that moment. If a file didn't change, Git just points to the same file it already stored.

## hash
Every commit gets a name: a hash. Think of it as a fingerprint. With the default SHA-1, that name is 40 hexadecimal characters — the digits 0 to 9 and the letters a to f. Change one character in a file, and the hash changes. Git is also moving toward SHA-256, which uses a longer 64-character name.

## objects
A commit is more than the files. A commit object stores a pointer to a tree — that's the snapshot of the folder — plus the author, the message, and a pointer to the parent commit, the one before it. That's how history is a chain.

## head
HEAD is the name Git uses for where you are right now. Most of the time, HEAD points to a branch, and that branch points to a commit. When you make a new commit, the branch moves forward to it.

## branch
So what is a branch? A branch is just a pointer: a name that points to a commit. In the simple case, it's a tiny file in Git's data folder. The file holds the 40-character commit ID and a newline — 41 bytes. That's why creating a branch is cheap and instant.

## merge
When you want to combine two branches, you can merge. Git finds a shared starting point, then makes a new merge commit. That merge commit has two parents — it remembers both lines of history.

## rebase
Rebase is different. Rebase takes your commits and replays them on top of another branch. Each replayed commit is a new commit, with a new hash. The old commits are replaced. The history looks like a straight line.

## danger
The important rule: do not rebase commits that other people already have. Because rebase rewrites history, their copies no longer match. The Git book says: do not rebase commits that exist outside your repository and that people may have based work on.

## remote
A remote is another copy of the repo, often named origin, like on GitHub. Fetch downloads new commits from the remote, but it does not change the files you are working on. Pull is fetch, plus a second step that updates your current branch. That step may be a merge, or a rebase, if you set it that way.

## push
Push sends your new commits to the remote. If the remote already has newer commits that you don't have, Git rejects the push. You need to fetch those commits, combine them with your work, and then push again. This stops you from overwriting someone else's work.

## interview
So, in an interview, if someone asks, Could you explain Git? Say this in four steps. One: commits are snapshots, each named by a hash. Two: a branch is a pointer to a commit, and HEAD is where you are. Three: merge keeps both histories; rebase rewrites commits into a straight line — never rebase shared history. Four: fetch copies from the remote; pull also updates your branch; push is rejected if the remote is ahead.

## recap
Quick recap. Commits are snapshots with 40-character names. Branches are tiny pointers. Merge joins; rebase replays and rewrites. Fetch, pull, and push move work to and from a remote.

## cta
If this helped, subscribe to ByteCode Media for more coding, explained simply. Next, watch rate limiting, or how a load balancer picks a server. Both are right here on the screen. See you in the next one.
