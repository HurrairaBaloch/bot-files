# Sources / fact check: What Happens When You Type a URL? (checked 2026-10-15)
- DNS resolution (recursive resolver, root, TLD, authoritative, TTL caching): RFC 1034/1035; Cloudflare Learning Center "What is DNS?" https://www.cloudflare.com/learning/dns/what-is-dns/ ; "DNS server types" https://www.cloudflare.com/learning/dns/dns-server-types/
- Public resolvers 1.1.1.1 (Cloudflare): https://1.1.1.1/
- Hosts file / OS resolver cache precede network DNS: standard OS name-resolution behaviour (nsswitch / Windows DNS Client).
- IP 203.0.113.10 is from TEST-NET-3 documentation range (RFC 5737), not a real host. example.com is reserved (RFC 2606).
- TCP three-way handshake SYN / SYN-ACK / ACK, reliable in-order delivery with retransmission: RFC 9293. HTTPS default port 443: IANA.
- TLS 1.3 full handshake = 1 round trip; TLS 1.2 = 2 round trips; certificate chain to a trusted CA; key exchange (ECDHE) means keys are derived, not sent: RFC 8446; Cloudflare "What happens in a TLS handshake?" https://www.cloudflare.com/learning/ssl/what-happens-in-a-tls-handshake/
- HTTP request method/path/headers (Host, Accept, Cookie); status codes 200/301/404/500; Cache-Control max-age: RFC 9110, RFC 9111; MDN HTTP docs https://developer.mozilla.org/en-US/docs/Web/HTTP
- CDN edge caching, load balancers: Cloudflare Learning "What is a CDN?" / "What is load balancing?"
- Rendering: HTML->DOM, CSS->CSSOM, render tree, layout, paint; parser-blocking <script> without async/defer: MDN "How browsers work" https://developer.mozilla.org/en-US/docs/Web/Performance/How_browsers_work ; web.dev critical rendering path.
- Connection reuse (keep-alive / HTTP/2 multiplexing) for subresources: RFC 9112 / RFC 9113.
- HTTP/3 over QUIC (UDP), transport + TLS 1.3 handshake combined in 1 RTT, 0-RTT on resumption: RFC 9000, RFC 9001, RFC 9114.
- Interview-question popularity: alex/what-happens-when GitHub repo (classic interview question); ByteByteGo video ~478K views (topic_research_2026-10-15.md).

## Stated as illustrative, not measured
- On-screen millisecond timer is labelled "example timeline": assumes ~50 ms round trip, uncached DNS (~80 ms), ~80 ms server time, first paint ~600 ms. Real numbers vary by network/site.
- "Browser checks for a saved copy it's allowed to reuse" = HTTP cache (and HSTS/redirect handling omitted for brevity).
- Simplification: modern browsers may race/skip steps (DNS prefetch, preconnect, HTTP/3); covered by the HTTP/3 bonus.
