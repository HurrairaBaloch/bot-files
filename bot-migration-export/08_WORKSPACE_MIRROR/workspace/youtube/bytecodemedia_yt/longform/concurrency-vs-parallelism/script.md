# Concurrency vs Parallelism - script (edge-tts en-US-AndrewNeural +5%)

## hook — One core, a hundred users
Your app runs on one CPU core. A hundred users click at the same time. And somehow, every single one of them gets an answer.

## hook2 — Not the same as parallelism
How is that possible? The answer is concurrency. And no, concurrency is not the same as parallelism.

## confuse — Two words that sound the same
Concurrency and parallelism sound like the same thing. Both are about many tasks. So most developers mix them up, even in job interviews.

## oneline — Dealing vs doing
Here is the short version. Concurrency means dealing with many tasks at once. Parallelism means doing many tasks at the same instant.

## promise — Let's break it down
That sounds like a small difference. But it changes how you write code, and how fast your program runs. So let's break it down, step by step, with simple examples.

## task — First, what is a task?
First, what is a task? A task is just one piece of work your program must do. Like answering a user, reading a file, or resizing a photo.

## core — One core, one thing at a time
Tasks run on a CPU core. A core is the part of the processor that runs instructions. And one core can run only one stream of instructions at a time.

## kitchen — One cook, three dishes
Let's use a kitchen. You are one cook. And you must make soup, rice, and tea.

## serial — One by one is slow
The slow way is one by one. Make all the soup. Then start the rice. Then make the tea. While the soup boils, you just stand there and wait.

## juggle — Switch while you wait
A smart cook does better. Put the soup on to boil. While it boils, wash the rice. While the rice cooks, make the tea.

## concdef — This is concurrency
This is concurrency. You are still one cook. You never do two things in the exact same second. But all three dishes are in progress at the same time.

## second — Add a second cook
Now, add a second cook. One cook makes the soup. The other cook makes the rice. In the same second, two things really happen.

## pardef — This is parallelism
This is parallelism. Two or more workers, doing work at the exact same time.

## map — Cook is a core, dish is a task
Now back to the computer. The cook is a CPU core. The dishes are tasks. One core switching between tasks is concurrency. Many cores running tasks at the same time is parallelism.

## switch — The context switch
But how does one core switch? It does a context switch. The core saves where it stopped in task A. It loads task B, and runs it for a few milliseconds. A millisecond is one thousandth of a second.

## illusion — Fast switching feels parallel
It switches so fast that it looks like everything runs together. But on one core, that is an illusion. It is concurrency, not parallelism.

## waiting — Most tasks wait
Concurrency shines when tasks wait. Think of a web server. A user asks for their orders. The server asks the database, and then it waits for the answer. This kind of waiting is called I/O, short for input and output, like reading from a disk or the network.

## usewait — Use the waiting time
While one request waits for the database, the core works on another request. No time is wasted. That is how one server can handle thousands of users.

## async — async and await
In code, you see this as async and await, in JavaScript, Python, C sharp, and more. Await means: pause this task here, and let other tasks run until the answer comes back.

## cpubound — Some tasks never wait
But some tasks never wait. They just calculate. Like resizing a thousand photos, or training a model. We call these CPU-bound tasks. CPU-bound means the speed is limited by the processor, not by waiting.

## nohelp — Switching won't help here
For CPU-bound work, switching does not help. The core is already busy all the time. Each switch just adds a little extra cost.

## split — Split the work across cores
Here you need parallelism. Split the photos into four groups. Give each group to a different core. Now four photos are resized at the same instant. So the job can finish up to four times faster.

## upto — Why up to 4x?
Why up to? Because splitting the work and joining the results also takes time. And some parts of a program cannot be split at all.

## matrix — You can have both
You can also have one without the other. One core with one task has neither. One core with many tasks is concurrency. Many cores splitting one big job is parallelism. And many cores, each juggling many tasks, is both. That is how most modern servers work.

## threads — Where do threads fit?
You will often hear the word thread. A thread is one line of work inside your program. Many threads on one core give you concurrency. Many threads on many cores can give you parallelism.

## danger — The danger: race conditions
Running many tasks at once brings one big danger, called a race condition. That is when two tasks change the same data at the same time, and the result depends on who goes first.

## race — 5 + 1 + 1 = 6?
Two tasks read a counter. It says 5. Both add one. Both write 6. But the right answer is 7. One update is lost. A lock fixes this. A lock lets only one task change the data at a time.

## which — Which one do you need?
So which one do you need? If your tasks spend time waiting, for the network, a database, or files, use concurrency, like async code. If your tasks do heavy math, use parallelism, and spread the work across cores.

## interview — The interview answer
In an interview, say it like this. Concurrency is about structure: dealing with many tasks at once, by switching between them. Parallelism is about execution: running many tasks at the same instant, on many cores. Concurrency helps with waiting. Parallelism helps with heavy work.

## recap — Quick recap
Quick recap. One cook switching dishes is concurrency. Many cooks working together is parallelism. Waiting tasks need concurrency. Heavy tasks need parallelism. And when tasks share data, protect it with a lock.

## cta — Watch next
If this finally made it clear, subscribe to ByteCode Media for more simple explanations. And watch this video next, to see how Git really works.
