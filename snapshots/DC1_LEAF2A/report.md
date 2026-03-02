# DC1_LEAF2A Commands Output

## Table of Contents

- [show lldp neighbors](#show-lldp-neighbors)
- [show ip interface brief](#show-ip-interface-brief)
- [show interfaces description](#show-interfaces-description)
- [show version](#show-version)
- [show running-config](#show-running-config)
## show interfaces description

```
Interface                      Status         Protocol           Description
Et1                            up             up                 P2P_DC1_SPINE1_Ethernet3
Et2                            up             up                 P2P_DC1_SPINE2_Ethernet3
Et3                            up             up                 MLAG_DC1_LEAF2B_Ethernet3
Et4                            up             up                 MLAG_DC1_LEAF2B_Ethernet4
Et5                            up             up                 SERVER_dc1-server03_Eth1
Et6                            up             up                 SERVER_dc1-server04_Eth1
Lo0                            up             up                 ROUTER_ID
Lo1                            up             up                 VXLAN_TUNNEL_SOURCE
Lo10                           up             up                 DIAG_VRF_RED
Lo20                           up             up                 DIAG_VRF_BLUE
Ma0                            up             up                 
Po3                            up             up                 MLAG_DC1_LEAF2B_Port-Channel3
Po5                            up             up                 PortChannel5
Po6                            up             up                 PortChannel6
Vl112                          up             up                 VRF_RED_VLAN_112
Vl113                          up             up                 VRF_BLUE_VLAN_113
Vl1198                         up             up                 
Vl1199                         up             up                 
Vl4093                         up             up                 MLAG_L3
Vl4094                         up             up                 MLAG
Vx1                            up             up                 DC1_LEAF2A_VTEP
```
## show ip interface brief

```
Address
Interface      IP Address             Status     Protocol         MTU   Owner  
-------------- ---------------------- ---------- ------------ --------- -------
Ethernet1      172.31.100.9/31        up         up              9214          
Ethernet2      172.31.100.11/31       up         up              9214          
Loopback0      192.168.100.5/32       up         up             65535          
Loopback1      192.168.101.5/32       up         up             65535          
Loopback10     10.255.10.5/32         up         up             65535          
Loopback20     10.255.20.5/32         up         up             65535          
Management0    172.100.100.103/24     up         up              1500          
Vlan112        10.1.12.1/24           up         up              1500          
Vlan113        10.1.13.1/24           up         up              1500          
Vlan1198       unassigned             up         up              9164          
Vlan1199       unassigned             up         up              9164          
Vlan4093       10.255.250.4/31        up         up              9214          
Vlan4094       10.255.249.4/31        up         up              9214
```
## show lldp neighbors

```
Last table change time   : 0:01:17 ago
Number of table inserts  : 1112
Number of table deletes  : 1090
Number of table drops    : 0
Number of table age-outs : 1090

Port          Neighbor Device ID       Neighbor Port ID    TTL
---------- ------------------------ ---------------------- ---
Et1           DC1_SPINE1               Ethernet3           120
Et2           DC1_SPINE2               Ethernet3           120
Et3           DC1_LEAF2B               Ethernet3           120
Et4           DC1_LEAF2B               Ethernet4           120
Et5           dc1-client3              aac1.ab77.ad01      120
Et6           dc1-client4              aac1.ab72.c237      120
Ma0           dc1-client2              d603.3e81.e526      120
Ma0           dc1-client4              e602.58bc.a67e      120
Ma0           dc2-client3              5e1f.187b.edec      120
Ma0           dc1-client1              722d.54c5.2cf8      120
Ma0           dc1-client3              62e6.71ff.f30e      120
Ma0           dc2-client1              ca06.92fb.3403      120
Ma0           dc2-client4              2a8e.f80d.1c11      120
Ma0           dc2-client2              ca85.9336.a035      120
Ma0           DC2_SPINE1               Management0         120
Ma0           DC2_BORDER_LEAF2         Management0         120
Ma0           DC2_LEAF2B               Management0         120
Ma0           WAN                      Management0         120
Ma0           DC2_LEAF1B               Management0         120
Ma0           DC2_BORDER_LEAF1         Management0         120
Ma0           DC2_LEAF1A               Management0         120
Ma0           DC1_LEAF1B               Management0         120
```
## show running-config

```
! Command: show running-config
! device: DC1-LEAF2A (cEOSLab, EOS-4.32.0F-36401836.4320F (engineering build))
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
hostname DC1_LEAF2A
ip name-server vrf MGMT 1.1.1.1
ip name-server vrf MGMT 8.8.8.8
!
spanning-tree mode mstp
no spanning-tree vlan-id 4093-4094
spanning-tree mst 0 priority 4096
!
system l1
   unsupported speed action error
   unsupported error-correction action error
!
vlan 112
   name VRF_RED_VLAN_112
!
vlan 113
   name VRF_BLUE_VLAN_113
!
vlan 4093
   name MLAG_L3
   trunk group MLAG
!
vlan 4094
   name MLAG
   trunk group MLAG
!
vrf instance BLUE
!
vrf instance MGMT
!
vrf instance RED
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
interface Port-Channel3
   description MLAG_DC1_LEAF2B_Port-Channel3
   switchport mode trunk
   switchport trunk group MLAG
!
interface Port-Channel5
   description PortChannel5
   switchport trunk allowed vlan 112
   switchport mode trunk
   mlag 5
   spanning-tree portfast
!
interface Port-Channel6
   description PortChannel6
   switchport trunk allowed vlan 113
   switchport mode trunk
   mlag 6
   spanning-tree portfast
!
interface Ethernet1
   description P2P_DC1_SPINE1_Ethernet3
   mtu 9214
   no switchport
   ip address 172.31.100.9/31
!
interface Ethernet2
   description P2P_DC1_SPINE2_Ethernet3
   mtu 9214
   no switchport
   ip address 172.31.100.11/31
!
interface Ethernet3
   description MLAG_DC1_LEAF2B_Ethernet3
   channel-group 3 mode active
!
interface Ethernet4
   description MLAG_DC1_LEAF2B_Ethernet4
   channel-group 3 mode active
!
interface Ethernet5
   description SERVER_dc1-server03_Eth1
   channel-group 5 mode active
!
interface Ethernet6
   description SERVER_dc1-server04_Eth1
   channel-group 6 mode active
!
interface Loopback0
   description ROUTER_ID
   ip address 192.168.100.5/32
!
interface Loopback1
   description VXLAN_TUNNEL_SOURCE
   ip address 192.168.101.5/32
!
interface Loopback10
   description DIAG_VRF_RED
   vrf RED
   ip address 10.255.10.5/32
!
interface Loopback20
   description DIAG_VRF_BLUE
   vrf BLUE
   ip address 10.255.20.5/32
!
interface Management0
   description OOB_MANAGEMENT
   vrf MGMT
   ip address 172.100.100.103/24
   ipv6 address 2001:172:100:100::15/80
!
interface Vlan112
   description VRF_RED_VLAN_112
   vrf RED
   ip address virtual 10.1.12.1/24
!
interface Vlan113
   description VRF_BLUE_VLAN_113
   vrf BLUE
   ip address virtual 10.1.13.1/24
!
interface Vlan4093
   description MLAG_L3
   mtu 9214
   ip address 10.255.250.4/31
!
interface Vlan4094
   description MLAG
   mtu 9214
   no autostate
   ip address 10.255.249.4/31
!
interface Vxlan1
   description DC1_LEAF2A_VTEP
   vxlan source-interface Loopback1
   vxlan virtual-router encapsulation mac-address mlag-system-id
   vxlan udp-port 4789
   vxlan vlan 112 vni 10112
   vxlan vlan 113 vni 10113
   vxlan vrf BLUE vni 20
   vxlan vrf RED vni 10
!
ip virtual-router mac-address 00:00:00:00:00:01
ip address virtual source-nat vrf BLUE address 10.255.20.5
ip address virtual source-nat vrf RED address 10.255.10.5
!
ip routing
ip routing vrf BLUE
no ip routing vrf MGMT
ip routing vrf RED
!
ip prefix-list PL-LOOPBACKS-EVPN-OVERLAY
   seq 10 permit 192.168.100.0/24 eq 32
   seq 20 permit 192.168.101.0/24 eq 32
!
mlag configuration
   domain-id DC1_LEAF2
   local-interface Vlan4094
   peer-address 10.255.249.5
   peer-link Port-Channel3
   reload-delay mlag 300
   reload-delay non-mlag 330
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
route-map RM-MLAG-PEER-IN permit 10
   description Make routes learned over MLAG Peer-link less preferred on spines to ensure optimal routing
   set origin incomplete
!
router bfd
   multihop interval 300 min-rx 300 multiplier 3
!
router bgp 65102
   router-id 192.168.100.5
   no bgp default ipv4-unicast
   distance bgp 20 200 200
   maximum-paths 4 ecmp 4
   neighbor EVPN-OVERLAY-PEERS peer group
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
   neighbor MLAG-IPv4-UNDERLAY-PEER peer group
   neighbor MLAG-IPv4-UNDERLAY-PEER remote-as 65102
   neighbor MLAG-IPv4-UNDERLAY-PEER next-hop-self
   neighbor MLAG-IPv4-UNDERLAY-PEER description DC1_LEAF2B
   neighbor MLAG-IPv4-UNDERLAY-PEER route-map RM-MLAG-PEER-IN in
   neighbor MLAG-IPv4-UNDERLAY-PEER password 7 vnEaG8gMeQf3d3cN6PktXQ==
   neighbor MLAG-IPv4-UNDERLAY-PEER send-community
   neighbor MLAG-IPv4-UNDERLAY-PEER maximum-routes 12000
   neighbor 10.255.250.5 peer group MLAG-IPv4-UNDERLAY-PEER
   neighbor 10.255.250.5 description DC1_LEAF2B_Vlan4093
   neighbor 172.31.100.8 peer group IPv4-UNDERLAY-PEERS
   neighbor 172.31.100.8 remote-as 65100
   neighbor 172.31.100.8 description DC1_SPINE1_Ethernet3
   neighbor 172.31.100.10 peer group IPv4-UNDERLAY-PEERS
   neighbor 172.31.100.10 remote-as 65100
   neighbor 172.31.100.10 description DC1_SPINE2_Ethernet3
   neighbor 192.168.100.1 peer group EVPN-OVERLAY-PEERS
   neighbor 192.168.100.1 remote-as 65100
   neighbor 192.168.100.1 description DC1_SPINE1_Loopback0
   neighbor 192.168.100.2 peer group EVPN-OVERLAY-PEERS
   neighbor 192.168.100.2 remote-as 65100
   neighbor 192.168.100.2 description DC1_SPINE2_Loopback0
   redistribute connected route-map RM-CONN-2-BGP
   !
   vlan 112
      rd 192.168.100.5:10112
      route-target both 10112:10112
      redistribute learned
   !
   vlan 113
      rd 192.168.100.5:10113
      route-target both 10113:10113
      redistribute learned
   !
   address-family evpn
      neighbor EVPN-OVERLAY-PEERS activate
   !
   address-family ipv4
      no neighbor EVPN-OVERLAY-PEERS activate
      neighbor IPv4-UNDERLAY-PEERS activate
      neighbor MLAG-IPv4-UNDERLAY-PEER activate
   !
   address-family rt-membership
      neighbor EVPN-OVERLAY-PEERS activate
   !
   vrf BLUE
      rd 192.168.100.5:20
      route-target import evpn 20:20
      route-target export evpn 20:20
      router-id 192.168.100.5
      redistribute connected
   !
   vrf RED
      rd 192.168.100.5:10
      route-target import evpn 10:10
      route-target export evpn 10:10
      router-id 192.168.100.5
      redistribute connected
!
end
```
## show version

```
Arista cEOSLab
Hardware version: 
Serial number: FA7081916595713BACE3574C16B26F42
Hardware MAC address: 001c.7309.9f01
System MAC address: 001c.7309.9f01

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
Free memory: 4400272 kB
```
