# DC2_SPINE2 Commands Output

## Table of Contents

- [show lldp neighbors](#show-lldp-neighbors)
- [show ip interface brief](#show-ip-interface-brief)
- [show interfaces description](#show-interfaces-description)
- [show version](#show-version)
- [show running-config](#show-running-config)
## show interfaces description

```
Interface                      Status         Protocol           Description
Et1                            up             up                 P2P_DC2_LEAF1A_Ethernet2
Et2                            up             up                 P2P_DC2_LEAF1B_Ethernet2
Et3                            up             up                 P2P_DC2_LEAF2A_Ethernet2
Et4                            up             up                 P2P_DC2_LEAF2B_Ethernet2
Et5                            up             up                 P2P_DC2_BORDER_LEAF1_Ethernet2
Et6                            up             up                 P2P_DC2_BORDER_LEAF2_Ethernet2
Lo0                            up             up                 ROUTER_ID
Ma0                            up             up
```
## show ip interface brief

```
Address
Interface       IP Address            Status     Protocol         MTU   Owner  
--------------- --------------------- ---------- ------------ --------- -------
Ethernet1       172.31.200.2/31       up         up              9214          
Ethernet2       172.31.200.6/31       up         up              9214          
Ethernet3       172.31.200.10/31      up         up              9214          
Ethernet4       172.31.200.14/31      up         up              9214          
Ethernet5       172.31.200.18/31      up         up              9214          
Ethernet6       172.31.200.22/31      up         up              9214          
Loopback0       192.168.200.2/32      up         up             65535          
Management0     172.100.100.22/24     up         up              1500
```
## show lldp neighbors

```
Last table change time   : 0:04:40 ago
Number of table inserts  : 1500
Number of table deletes  : 1478
Number of table drops    : 0
Number of table age-outs : 1478

Port          Neighbor Device ID       Neighbor Port ID    TTL
---------- ------------------------ ---------------------- ---
Et1           DC2_LEAF1A               Ethernet2           120
Et2           DC2_LEAF1B               Ethernet2           120
Et3           DC2_LEAF2A               Ethernet2           120
Et4           DC2_LEAF2B               Ethernet2           120
Et5           DC2_BORDER_LEAF1         Ethernet2           120
Et6           DC2_BORDER_LEAF2         Ethernet2           120
Ma0           dc2-client1              ca06.92fb.3403      120
Ma0           dc2-client4              2a8e.f80d.1c11      120
Ma0           dc1-client2              d603.3e81.e526      120
Ma0           dc1-client4              e602.58bc.a67e      120
Ma0           dc2-client3              5e1f.187b.edec      120
Ma0           dc1-client1              722d.54c5.2cf8      120
Ma0           dc1-client3              62e6.71ff.f30e      120
Ma0           dc2-client2              ca85.9336.a035      120
Ma0           WAN                      Management0         120
Ma0           DC2_BORDER_LEAF1         Management0         120
Ma0           DC2_LEAF1A               Management0         120
Ma0           DC1_BORDER_LEAF2         Management0         120
Ma0           DC1_BORDER_LEAF1         Management0         120
Ma0           DC1_SPINE1               Management0         120
Ma0           DC1_LEAF2A               Management0         120
Ma0           DC2_LEAF1B               Management0         120
```
## show running-config

```
! Command: show running-config
! device: DC2-SPINE2 (cEOSLab, EOS-4.32.0F-36401836.4320F (engineering build))
!
no aaa root
!
username admin privilege 15 role network-admin secret sha512 $6$7GTxsrRjnwheeKfR$zhJ8qycVjAJz41rf5JRSfWIzp93IL5WL7sMS/Taz1yfShz.MAnoajCf7R2n1/EZW7PN5QA3Huayl0lVQesBYN1
!
vlan internal order ascending range 1006 1199
!
transceiver qsfp default-mode 4x10G
!
service routing protocols model multi-agent
!
hostname DC2_SPINE2
ip name-server vrf MGMT 1.1.1.1
ip name-server vrf MGMT 8.8.8.8
!
spanning-tree mode mstp
!
system l1
   unsupported speed action error
   unsupported error-correction action error
!
vrf instance MGMT
!
management api http-commands
   protocol https ssl profile eAPI
   no shutdown
   !
   vrf MGMT
      no shutdown
!
management security
   ssl profile eAPI
      cipher-list HIGH:!eNULL:!aNULL:!MD5:!ADH:!ANULL
      certificate eAPI.crt key eAPI.key
!
interface Ethernet1
   description P2P_DC2_LEAF1A_Ethernet2
   mtu 9214
   no switchport
   ip address 172.31.200.2/31
!
interface Ethernet2
   description P2P_DC2_LEAF1B_Ethernet2
   mtu 9214
   no switchport
   ip address 172.31.200.6/31
!
interface Ethernet3
   description P2P_DC2_LEAF2A_Ethernet2
   mtu 9214
   no switchport
   ip address 172.31.200.10/31
!
interface Ethernet4
   description P2P_DC2_LEAF2B_Ethernet2
   mtu 9214
   no switchport
   ip address 172.31.200.14/31
!
interface Ethernet5
   description P2P_DC2_BORDER_LEAF1_Ethernet2
   mtu 9214
   no switchport
   ip address 172.31.200.18/31
!
interface Ethernet6
   description P2P_DC2_BORDER_LEAF2_Ethernet2
   mtu 9214
   no switchport
   ip address 172.31.200.22/31
!
interface Loopback0
   description ROUTER_ID
   ip address 192.168.200.2/32
!
interface Management0
   description OOB_MANAGEMENT
   vrf MGMT
   ip address 172.100.100.22/24
   ipv6 address 2001:172:100:100::14/80
!
ip routing
no ip routing vrf MGMT
!
ip prefix-list PL-LOOPBACKS-EVPN-OVERLAY
   seq 10 permit 192.168.200.0/24 eq 32
!
ip route vrf MGMT 0.0.0.0/0 172.100.100.1
!
ipv6 route vrf MGMT ::/0 2001:172:100:100::1
!
ntp server vrf MGMT time.google.com prefer iburst
!
route-map RM-CONN-2-BGP permit 10
   match ip address prefix-list PL-LOOPBACKS-EVPN-OVERLAY
!
router bfd
   multihop interval 300 min-rx 300 multiplier 3
!
router bgp 65200
   router-id 192.168.200.2
   no bgp default ipv4-unicast
   distance bgp 20 200 200
   maximum-paths 4 ecmp 4
   neighbor EVPN-OVERLAY-PEERS peer group
   neighbor EVPN-OVERLAY-PEERS next-hop-unchanged
   neighbor EVPN-OVERLAY-PEERS update-source Loopback0
   neighbor EVPN-OVERLAY-PEERS bfd
   neighbor EVPN-OVERLAY-PEERS ebgp-multihop 3
   neighbor EVPN-OVERLAY-PEERS password 7 q+VNViP5i4rVjW1cxFv2wA==
   neighbor EVPN-OVERLAY-PEERS send-community
   neighbor EVPN-OVERLAY-PEERS maximum-routes 0
   neighbor IPv4-UNDERLAY-PEERS peer group
   neighbor IPv4-UNDERLAY-PEERS password 7 AQQvKeimxJu+uGQ/yYvv9w==
   neighbor IPv4-UNDERLAY-PEERS send-community
   neighbor IPv4-UNDERLAY-PEERS maximum-routes 12000
   neighbor 172.31.200.3 peer group IPv4-UNDERLAY-PEERS
   neighbor 172.31.200.3 remote-as 65201
   neighbor 172.31.200.3 description DC2_LEAF1A_Ethernet2
   neighbor 172.31.200.7 peer group IPv4-UNDERLAY-PEERS
   neighbor 172.31.200.7 remote-as 65201
   neighbor 172.31.200.7 description DC2_LEAF1B_Ethernet2
   neighbor 172.31.200.11 peer group IPv4-UNDERLAY-PEERS
   neighbor 172.31.200.11 remote-as 65202
   neighbor 172.31.200.11 description DC2_LEAF2A_Ethernet2
   neighbor 172.31.200.15 peer group IPv4-UNDERLAY-PEERS
   neighbor 172.31.200.15 remote-as 65202
   neighbor 172.31.200.15 description DC2_LEAF2B_Ethernet2
   neighbor 172.31.200.19 peer group IPv4-UNDERLAY-PEERS
   neighbor 172.31.200.19 remote-as 65203
   neighbor 172.31.200.19 description DC2_BORDER_LEAF1_Ethernet2
   neighbor 172.31.200.23 peer group IPv4-UNDERLAY-PEERS
   neighbor 172.31.200.23 remote-as 65203
   neighbor 172.31.200.23 description DC2_BORDER_LEAF2_Ethernet2
   neighbor 192.168.200.3 peer group EVPN-OVERLAY-PEERS
   neighbor 192.168.200.3 remote-as 65201
   neighbor 192.168.200.3 description DC2_LEAF1A_Loopback0
   neighbor 192.168.200.4 peer group EVPN-OVERLAY-PEERS
   neighbor 192.168.200.4 remote-as 65201
   neighbor 192.168.200.4 description DC2_LEAF1B_Loopback0
   neighbor 192.168.200.5 peer group EVPN-OVERLAY-PEERS
   neighbor 192.168.200.5 remote-as 65202
   neighbor 192.168.200.5 description DC2_LEAF2A_Loopback0
   neighbor 192.168.200.6 peer group EVPN-OVERLAY-PEERS
   neighbor 192.168.200.6 remote-as 65202
   neighbor 192.168.200.6 description DC2_LEAF2B_Loopback0
   neighbor 192.168.200.7 peer group EVPN-OVERLAY-PEERS
   neighbor 192.168.200.7 remote-as 65203
   neighbor 192.168.200.7 description DC2_BORDER_LEAF1_Loopback0
   neighbor 192.168.200.8 peer group EVPN-OVERLAY-PEERS
   neighbor 192.168.200.8 remote-as 65203
   neighbor 192.168.200.8 description DC2_BORDER_LEAF2_Loopback0
   redistribute connected route-map RM-CONN-2-BGP
   !
   address-family evpn
      neighbor EVPN-OVERLAY-PEERS activate
   !
   address-family ipv4
      no neighbor EVPN-OVERLAY-PEERS activate
      neighbor IPv4-UNDERLAY-PEERS activate
   !
   address-family rt-membership
      neighbor EVPN-OVERLAY-PEERS activate
      neighbor EVPN-OVERLAY-PEERS default-route-target only
!
end
```
## show version

```
Arista cEOSLab
Hardware version: 
Serial number: 735E59A278A1B3166C3689471B6FA185
Hardware MAC address: 001c.73c6.e769
System MAC address: 001c.73c6.e769

Software image version: 4.32.0F-36401836.4320F (engineering build)
Architecture: x86_64
Internal build version: 4.32.0F-36401836.4320F
Internal build ID: e97bbe15-478c-45d1-84fa-332db23aef84
Image format version: 1.0
Image optimization: None

cEOS tools version: (unknown)
Kernel version: 6.17.0-14-generic

Uptime: 21 hours and 41 minutes
Total memory: 32635168 kB
Free memory: 4703096 kB
```
