## 2026-05-13 - AI Provider Instance Caching
**Learning:** Re-instantiating AI providers on every request causes significant latency (~137ms per call) because each instance initializes a new 'httpx.AsyncClient', which involves expensive TCP/TLS handshake overhead. Using a module-level cache to reuse provider instances reduces this to <0.001ms per call and enables connection pooling.
**Action:** Always reuse client instances (HTTP clients, DB connections, AI providers) at the module or singleton level in high-frequency paths to benefit from connection pooling and avoid initialization overhead.
