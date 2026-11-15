## Lab 6
1. List the Linux building blocks behind one Mininet host and one Mininet cable.
	1. A mininet host is a Linux namespace
	2. A Mininet cable is a pair of ethernet links/ interfaces.
2. Show your MTU and throughput measurements for underlay and overlay, and explain the 50-byte difference header by header. Why does the same tunnel cost 70 bytes over IPv6?
MTU and throughput of underlay is 1500. In Linux, MTU is only for the size of the layer 3 payload.
MTU of overlay is 1450. This is because
20 bytes (Minimum IPv4 header)
8 bytes (UDP header)
8 bytes (VXLAN header)
14 bytes (Inner Ethernet Header)
1500 - 20 - 8 - 8 - 14 = 1450 bytes

Throughput of overlay is even lower. For example, in ICMP,
20 bytes (Minimum IPv4 header)
8 bytes (ICMP header)
1450 - 20 - 8 = 1422 bytes

If the underlay is IPv6 network, the MTU of overlay becomes smaller. This is because IPv6 header is 40 bytes in size. The new MTU is 1430 bytes
40 bytes (IPv6 header)
8 bytes (UDP header)
8 bytes (VXLAN header)
14 bytes (Inner Ethernet Header)
1500 - 40 - 8 - 8 -14 = 1430 bytes

Throughput of overlay (assuming overlay is IPv4 and ping is used) becomes
20 bytes (Minimum IPv4 header)
8 bytes (ICMP header)
1430 - 20 - 8 = 1402 bytes

3. Why did small pings keep working during the MTU mismatch while TCP almost stopped?
TCP is much larger than ICMP and it was sent unfragmented. Hence, the receiving host whose MTU is smaller will drop the packet.
4. What does a Docker container have that a Mininet host doesn't?
It has isolated namespaces for processes. 
5. Compare this VXLAN tunnel with your Week 5 P4 tunnel: how many bytes each adds, which devices on the path must understand it, and what stops a packet looping forever.
VXLAN adds 50 extra bytes while P4 tunnel uses 5 bytes.
In VXLAN, only the host machine needs to understand the VXLAN packets while in P4 tunnel, the host machine and switches must understand it.
In VXLAN, the outer IP header stops the packet from looping forever while in P4 tunnel, the tunnel header prevents infinite loops.

### AI Use for Lab 6
My AI use level is level 2. I use Gemini mainly to explain commands and find references of Linux commands.
