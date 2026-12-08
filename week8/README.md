1. Which rules could you **not** express in YANG, or only awkwardly? Where should they live instead, and why there? (Try `10.NN.40.5/24` — a prefix with host bits set — against your model, and against the lab API.)
	1. When the address has host bit set, the YANG model fails to verify that the the host bit is set. However, when tested against the lab API, it will reject the network address as the host bit is set. This is because YANG model cannot perform bitwise operations. This type of verification should occur in the network engine and verified with application code 
2. Your address rule is about your own block. How would one model, shared by the whole class, express "addresses from the owner's block"?
	1. The YANG model should read the last 2 digits of `student_id_last4` key and verify that the NN is equal to the last 2 digits. This ensures that the addressed are from the owner's block.
3. In Week 7's lab API, which data would be `config false` if it had a YANG model? Name three things.
	1. Devices container and its leaf nodes: name, site, model, mgmt_ip, os_version.
4. Week 7's API answered a bad VLAN with a _422_. If the API validated against your model, what would that answer tell the client that it can't now?
	1. Previously, the API will only tell the client that the VLAN ID isn't valid. Now, it will tell the client that the VLAN ID is outside the allowed range and they can use the YANG model to obtain the valid range.
5. Which change in G4 would break your `sync.py`, or someone else's client — and why didn't yours?
	1. In G4, an addition of a new mandatory leaf node would break `sync.py` and other people's client because this leaf node is not present in the old intent.yaml. My change did not break `sync.py` because I configured the leaf node to be not mandatory, so it is backwards compatible.
6. Your network later gains a **measured** value for each entry, such as the round-trip time to a server. Is it configuration or state? How is that marked in YANG, and which NMDA datastore would you read it from?
	1. It is a state as this information cannot be included before runtime. It is marked in YANG with `config false;`. The NMDA datastore used is operational.

# AI Use
Levels 2 Limited AI use. Mostly to search RFC and explain statements. Used Gemini
