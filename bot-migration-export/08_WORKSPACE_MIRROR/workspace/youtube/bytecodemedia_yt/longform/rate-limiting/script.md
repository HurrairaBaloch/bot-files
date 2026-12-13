# Rate Limiting Explained - script (voice: edge-tts en-US-AndrewNeural +8%)

## hook (0:00)
Your API allows 100 requests per minute for each user. Sounds safe, right? But one user can send 200 requests in just two seconds, and your code will allow every single one. This is a classic rate limiting bug, and a classic interview question. Let's fix it, step by step, in simple English.

## what (0:18)
First, what is rate limiting? It's a speed limit for requests. Each user can make only a certain number of requests in a certain time. Think of an ATM. You can take out money, but only up to a daily limit. After that, the machine says no, until tomorrow.

## why (0:34)
Why do we need it? Three reasons. One, bots and attackers can flood your server. Two, someone can try thousands of passwords. Three, one heavy user can slow the app down for everyone else. A rate limiter keeps things fair.

## status (0:47)
So what happens when a user goes over the limit? The server replies with status code 429, which means Too Many Requests. A good server also sends a Retry-After header. It tells the client how many seconds to wait before trying again.

## fixed (1:01)
Now, how do we count? The simplest way is a fixed window. Keep one counter per user for each minute. Every request adds one. If the counter goes over 100, reject. When the next minute starts, the counter resets to zero. Simple and cheap.

## bug (1:16)
But here is the bug from the start. A user sends 100 requests at 12:00 and 59 seconds. All allowed. One second later, the minute changes and the counter resets. They send 100 more at 12:01. Also allowed. That's 200 requests in about two seconds. Double your limit.

## log (1:34)
Fix number one is the sliding window log. Save the time of every request. When a new request comes, count only the requests from the last 60 seconds. It's exact. But you store up to 100 timestamps for every user, and with millions of users, that's a lot of memory.

## counter (1:50)
Fix number two is the sliding window counter. Keep just two numbers: last minute's count and this minute's count. Say we are 15 seconds into this minute. Last minute had 80 requests, this minute has 30. The window still covers 75 percent of last minute. So, 80 times 0.75 is 60, plus 30, is 90. Under 100, so it's allowed. Cheap, and close enough.

## bucket (2:15)
The most famous answer is the token bucket. Picture a bucket that holds 10 tokens. Every second, one new token drops in. Each request must take one token. If the bucket is empty, the request is rejected with 429.

## burst (2:28)
Why do people love it? It allows short bursts. A user who was quiet can send 10 requests at once. But over time, they can never go faster than the refill rate. And you store only two numbers per user: tokens left, and the last refill time. Big companies like Stripe and Amazon's API Gateway describe using token buckets.

## leaky (2:47)
There's a cousin called the leaky bucket. Requests go into a bucket with a small hole at the bottom. They leak out at a steady speed, like water dripping. If the bucket overflows, extra requests are dropped. This gives a smooth, even flow. NGINX's request limiter works this way.

## servers (3:03)
Now a real world mistake. Your app runs on three servers, and each server keeps its counter in its own memory. The load balancer spreads the user's requests across all three. So each server allows 100, and the user gets 300. The fix: keep counters in one shared store, like Redis.

## race (3:21)
Mistake number two is a race. Two requests arrive at the same moment. Both read the counter: 99. Both think, fine, and both write 100. Now two requests got in, but the counter only went up by one. The fix: use an atomic operation, like Redis INCR, which reads and adds in one step.

## where (3:40)
And what do you limit by? Not just the IP address. A whole office or school can share one IP. So limit by user ID or API key when you can. And put the limiter early, at the gateway, before your app does any expensive work.

## interview (3:54)
So, in an interview, answer in four steps. One, what do you limit by? User or API key. Two, which algorithm? Usually the token bucket. Three, where do counters live? A shared store, with atomic updates. Four, what do you return? 429, with Retry-After.

## recap (4:11)
Quick recap. A rate limiter is a speed limit for requests. Fixed windows can let in double at the edges. Sliding windows fix that. Token buckets allow short bursts with a steady average. And with many servers, use a shared, atomic counter.

## cta (4:26)
If this helped, subscribe to ByteCode Media for more system design, explained simply. Next, watch how a load balancer picks a server, or how consistent hashing saves your cache. Both are right here on the screen. See you in the next one.
