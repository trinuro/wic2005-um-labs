1. How does sync.py decide what to change? Walk through one VLAN that was created, one that was renamed or deleted, and one ACL entry.
First, sync will pull information of the VLANs and ACLs. For VLANs, the script will check each VLAN currently in the network. If a VLAN is not in the desired final state, the VLAN is marked for removal. If a VLAN is in the desired final state but has incorrect info, mark it for modification. If there is a VLAN in the desired final state but not in the current network, mark it for removal. After the appropriate action is identified, VLANs marked for removal is removed by sending delete method to /api/v1/vlans/vid; VLANs marked for modification is modified with a PUT method and missing VLANs are added by sending put method to /api/v1/vlans/vid. For ACLs, the process is the same. However, if any ACL entry is found missing or with wrong information, the ACL has to removed and appended. 
2. For each kind of request your script sends, why is it safe to retry — or why doesn't your script retry it?
The requests are safe to retry because they are idempotent. These include PUT and DELETE to /api/v1/vlans/vid, DELETE to /api/v1/acl/entries/id and POST to /api/v1/acl/entries and other read-only operations.

3. VLANs have PUT; ACL entries only have POST. How did that change your design, and how do you choose each Idempotency-Key? What would go wrong with a new key for every attempt — or the same key for every run?
Since ACL entries only have POST, I could not modify an ACL in place. If an ACL entry is wrong/ to be removed, all the preceding keys have to be removed. The correct ACL entries are then appended to the ACL entries list. In addition, the POST parameter has to be made idempotent with Idempotency-Key.
The Idempotency-key is chosen by getting the MD5 hash of the ACL entry tuple. This ensures all ACL entries are unique.
If a new key is used for every attempt, the ACL entries will be appended to the list of entries, losing idempotency.
If the same key is used for every attempt, it may cause legitimate ACL entries to be ignored.
4. What happens if two people run sync.py with different intents at the same moment? What would the API need to make that safe?
The API need to configure asynchronous locks on the current network state. This ensures that only one thread can modify the current network state at any given moment.

5. Where are your credentials, and how did you make sure no token or password is in your repository?

The credentials are stored as environment variables and has to be loaded every time the script is run, ensuring no token or password in the repo. However, an alternative is to use an .env file and remove it from tracking with .gitignore.
