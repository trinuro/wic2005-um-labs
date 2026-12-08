1. What does `docker network inspect apilab` show, and how is it built from Week 6's building blocks?
It shows the name, scope, driver, whether IPv6 is enabled etc. It is built by creating a new network namespace and connecting them using veth.
2. For each status code in Step 2, what should a client do next — and which of them should it never retry?
For error code 404, the client can create a new VLAN 77 to resolve the error.
For error code 405, the client should use other HTTP methods such as GET, PUT, PATCH or DELETE.
For error code 400, the client should add `"` around any strings. In this case, it should be `{"id": 30, "name": "guest"}`
For error code 422, the client should replace the vlan id to a number between 1 and 4094
For error code 409, the client should replace VLAN 10 with any other VLAN number that does not exist
For error code 403, the client should use the credentials of netops.
3. Why did `retry_naive.py` create duplicates, and how exactly does your fix prevent them? Why must the `Idempotency-Key` be chosen once, before the first attempt?
retry_naive does not understand idempotency, thus it retries the request until it succeeded. The server meanwhile receives the requests and appends them to the ACL, resulting in duplicates. My fix is by adding an `Idempotency-Key` header and setting the value to be the MD5 hash of the ENTRY dictionary. The `Idempotency-Key` is chosen once, before the first attempt to ensure that all subsequent retries would be identified as belonging to the same request.
4. How many requests did `inventory.py` send to read your devices, and why more than the number of pages?
37 requests were sent. It is more than the number of pages because there is a failed attempt every 6 requests due to rate limit.
5. What did you find in the OpenAPI document that you'd never have guessed?
I learnt that /api/v1/vlans/{id} allows patch method.
