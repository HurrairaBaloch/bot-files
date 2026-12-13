# Consistent hashing: script with timings and a source for every number

Voice: edge-tts en-US-AndrewNeural +8%. Full source list: sources.txt. Test script: ch_sim.py (python3).

## hook (0:00.0)
You run four cache servers. Traffic grows, so you add a fifth one. Sounds safe, right? But the moment it joins, about 80 percent of your cached data is now in the wrong place. Your database gets hit by almost every request at once. Today you'll see why this happens, and the clever trick that moves only 20 percent instead. It's called consistent hashing.
> Source: 80% = ch_sim.py 4->5 mod N test (80.03%); 20% = expected 1/(N+1)=1/5, ch_sim.py 200 vnodes 19.78%

## cache (0:20.6)
First, a quick reminder. A cache is a fast store in memory, like Redis or Memcached. It sits in front of your database. When a user asks for data, you check the cache first. If the data is there, that's a hit, and the answer comes back fast. If it's not there, that's a miss, and you have to ask the slow database.

## many (0:38.8)
One cache server can only hold so much. So big apps use several cache servers, and split the data between them. Now, every time you save or read a key, like user 42, you must answer one question. Which server holds this key?

## hash (0:52.8)
The usual answer starts with a hash. A hash function turns any text into a number. The same text always gives the same number. Different texts give numbers that look random. So the keys spread out nicely.

## mod (1:04.6)
Then you take that number mod the number of servers. Mod just means the remainder after you divide. Say the hash of user 42 is 27. With four servers, 27 divided by 4 is 6, with a remainder of 3. So user 42 lives on server 3. Simple and fast.
> Source: 27/4 = 6 r 3; example hash value labelled "small example numbers" on screen

## add (1:22.2)
Now you add a fifth server. Your formula changes from mod 4 to mod 5. And 27 mod 5 is 2. Same key, different server. The data is still sitting on server 3, but your app now looks on server 2. That's a miss.
> Source: 27 mod 5 = 2 (arithmetic)

## eighty (1:36.0)
This doesn't happen to a few keys. It happens to most of them. A key stays put only when both remainders match. Going from four servers to five, that's just one key in five. So four in five keys move. I tested it with one million keys, and 80.03 percent of them moved.
> Source: h mod 4 == h mod 5 only when h mod 20 in {0..3} -> 4/20 stay; ch_sim.py: 80.03% of 1,000,000 keys moved

## worse (1:52.9)
And it gets worse as you grow. Going from 10 servers to 11? About 91 percent of keys move. From 100 servers to 101? 99 percent. The bigger your system, the more damage one small change does.
> Source: ch_sim.py: 10->11 = 90.87% (~91%), 100->101 = 99.0%; math N/(N+1)

## stampede (2:06.2)
Here's why that hurts. Say your cache answers nine out of ten requests, so your database only sees one in ten. After the change, about eight in ten requests miss. That's eight times the load on your database. It slows down, requests time out, and the server you added to help just took you down.
> Source: 90% hits -> misses = 10% + 90%*80% = 82% ~ 8 in 10; 82/10 = 8.2x (~8x)

## idea (2:23.0)
In 1997, a team at MIT published a better way. They called it consistent hashing. The big idea is this. Stop dividing by the number of servers. Instead, put everything on a circle.
> Source: Karger, Lehman, Leighton, Panigrahy, Levine, Lewin (MIT), ACM STOC 1997

## ring (2:34.7)
Take all the possible hash numbers and bend them into a ring, so the biggest number wraps back around to zero. Now hash each server's name, and place that server on the ring at its spot. Four servers, four points on the ring.

## clockwise (2:47.4)
To find where a key lives, hash the key and put it on the same ring. Then walk clockwise. The first server you meet owns that key. That's the whole rule. No division by the number of servers anywhere.

## addring (2:58.8)
Now add the fifth server. It lands at one spot on the ring. Only the keys between it and the server before it change owner. Every other key stays exactly where it was. On average, only about one key in five moves. That's just the new server's fair share, the smallest amount that has to move.
> Source: expected moved share = 1/(N+1) = 1/5; ch_sim.py 19.78% with vnodes

## remove (3:15.6)
It works the other way too. If a server dies, only its keys move, to the next server clockwise. Every other key stays put, and the cache keeps most of its hits.

## uneven (3:25.7)
But there's a catch. With only five points on a huge ring, the gaps between them are random. In my test with five servers, one server got 53 percent of all the keys. Another got only 4 percent. That's not balanced at all.
> Source: ch_sim.py, 5 servers x 1 point: 28.0 / 52.7 / 11.0 / 4.3 / 3.9 %

## vnodes (3:38.9)
The fix is virtual nodes. Instead of placing each server once, you place it many times, using names like S1 dash 1, S1 dash 2, and so on. With 200 points per server, every server in my test got between 19 and 21 percent. Very close to a perfect 20.
> Source: ch_sim.py, 200 points/server: 20.8 / 20.0 / 18.7 / 20.7 / 19.8 % (19-21 rounded)

## bonus (3:56.5)
Virtual nodes give you two more wins. A bigger machine can get more points, so it takes more data. And when a server dies, its keys spread across many servers, not just one unlucky neighbor.

## replicas (4:08.2)
The ring also makes copies easy. To survive a crash, store each key on its owner, and also on the next two servers clockwise. Amazon's Dynamo does exactly this. So if one server dies, the data is already waiting on the next one.
> Source: Dynamo SOSP 2007 sec 4.3: N hosts = coordinator + N-1 clockwise successors; common config (3,2,2) -> next two

## lookup (4:22.6)
Is the lookup slow with so many points? No. You keep the points in a sorted list, and use binary search to find the next one clockwise. With 1,000 points, that's only about 10 steps.
> Source: log2(1000) = 9.97 ~ 10 steps

## real (4:33.9)
This isn't just theory. Amazon's Dynamo paper from 2007 uses consistent hashing with virtual nodes. Cassandra uses the same idea. In Cassandra 4.0, each node gets 16 tokens by default, down from 256. Many cache client libraries use it too.
> Source: Dynamo SOSP 2007 sec 4.2 (consistent hashing + virtual nodes); Cassandra 4.0 NEWS.txt CASSANDRA-13701 num_tokens 256 -> 16

## nginx (4:51.7)
Load balancers use it as well. In NGINX, you can write hash, then a key, then the word consistent. Now requests for the same key keep going to the same server, even when you add or remove one. NGINX uses a version called ketama for this.
> Source: nginx.org ngx_http_upstream_module: hash key consistent -> ketama

## jump (5:06.1)
And in 2014, two engineers at Google published jump consistent hash. It's about five lines of code. It needs no memory for a ring, and it spreads keys more evenly. The catch is that servers must be numbered in order, so it fits storage shards better than web caches.
> Source: Lamping & Veach, arXiv:1406.2294 (Google, 2014): ~5 lines, no storage, more even, buckets numbered sequentially, better for storage than web caching

## recap (5:22.4)
So here's the short version. Mod N is simple, but changing N moves almost every key. Consistent hashing puts keys and servers on a ring, so only a fair share moves. Virtual nodes fix the uneven gaps. And jump hash does it with no ring at all.

## cta (5:37.7)
Have you ever seen a cache fall over after adding a server? Tell me in the comments. And subscribe for more system design, explained simply.
