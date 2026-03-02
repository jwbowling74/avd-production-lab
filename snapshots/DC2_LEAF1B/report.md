# DC2_LEAF1B Commands Output

## Table of Contents

- [show lldp neighbors](#show-lldp-neighbors)
- [show ip interface brief](#show-ip-interface-brief)
- [show interfaces description](#show-interfaces-description)
- [show version](#show-version)
- [show running-config](#show-running-config)
## show interfaces description

```
Interface                      Status         Protocol           Description
Et1                            up             up                 P2P_DC2_SPINE1_Ethernet2
Et2                            up             up                 P2P_DC2_SPINE2_Ethernet2
Et3                            up             up                 MLAG_DC2_LEAF1A_Ethernet3
Et4                            up             up                 MLAG_DC2_LEAF1A_Ethernet4
Et5                            up             up                 SERVER_dc2-server01_Eth2
Et6                            up             up                 SERVER_dc2-server02_Eth2
Lo0                            up             up                 ROUTER_ID
Lo1                            up             up                 VXLAN_TUNNEL_SOURCE
Lo10                           up             up                 DIAG_VRF_RED
Lo20                           up             up                 DIAG_VRF_BLUE
Ma0                            up             up                 
Po3                            up             up                 MLAG_DC2_LEAF1A_Port-Channel3
Po5                            up             up                 PortChannel5
Po6                            up             up                 PortChannel6
Vl120                          up             up                 VRF_RED_VLAN_120
Vl121                          up             up                 VRF_BLUE_VLAN_121
Vl1006                         up             up                 
Vl1199                         up             up                 
Vl4093                         up             up                 MLAG_L3
Vl4094                         up             up                 MLAG
Vx1                            up             up                 DC2_LEAF1B_VTEP
```
## show ip interface brief

```
Address
Interface      IP Address             Status     Protocol         MTU   Owner  
-------------- ---------------------- ---------- ------------ --------- -------
Ethernet1      172.31.200.5/31        up         up              9214          
Ethernet2      172.31.200.7/31        up         up              9214          
Loopback0      192.168.200.4/32       up         up             65535          
Loopback1      192.168.202.3/32       up         up             65535          
Loopback10     10.255.10.4/32         up         up             65535          
Loopback20     10.255.20.4/32         up         up             65535          
Management0    172.100.100.122/24     up         up              1500          
Vlan120        10.1.20.1/24           up         up              1500          
Vlan121        10.1.21.1/24           up         up              1500          
Vlan1006       unassigned             up         up              9164          
Vlan1199       unassigned             up         up              9164          
Vlan4093       10.255.252.1/31        up         up              9214          
Vlan4094       10.255.251.1/31        up         up              9214
```
## show lldp neighbors

```
Last table change time   : 0:00:52 ago
Number of table inserts  : 1398
Number of table deletes  : 1376
Number of table drops    : 0
Number of table age-outs : 1376

Port          Neighbor Device ID       Neighbor Port ID    TTL
---------- ------------------------ ---------------------- ---
Et1           DC2_SPINE1               Ethernet2           120
Et2           DC2_SPINE2               Ethernet2           120
Et3           DC2_LEAF1A               Ethernet3           120
Et4           DC2_LEAF1A               Ethernet4           120
Et5           dc2-client1              aac1.ab6e.d685      120
Et6           dc2-client2              aac1.abb2.20e5      120
Ma0           dc2-client1              ca06.92fb.3403      120
Ma0           dc2-client4              2a8e.f80d.1c11      120
Ma0           dc1-client2              d603.3e81.e526      120
Ma0           dc1-client4              e602.58bc.a67e      120
Ma0           dc2-client3              5e1f.187b.edec      120
Ma0           dc1-client1              722d.54c5.2cf8      120
Ma0           dc1-client3              62e6.71ff.f30e      120
Ma0           dc2-client2              ca85.9336.a035      120
Ma0           DC1_LEAF1B               Management0         120
Ma0           DC1_BORDER_LEAF2         Management0         120
Ma0           DC2_SPINE2               Management0         120
Ma0           DC1_SPINE1               Management0         120
Ma0           DC2_BORDER_LEAF2         Management0         120
Ma0           DC1_SPINE2               Management0         120
Ma0           DC2_BORDER_LEAF1         Management0         120
Ma0           DC1_BORDER_LEAF1         Management0         120
```
## show running-config

```
! Command: show running-config
! device: DC2-LEAF1B (cEOSLab, EOS-4.32.0F-36401836.4320F (engineering build))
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
hostname DC2_LEAF1B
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
vlan 120
   name VRF_RED_VLAN_120
!
vlan 121
   name VRF_BLUE_VLAN_121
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
   description MLAG_DC2_LEAF1A_Port-Channel3
   switchport mode trunk
   switchport trunk group MLAG
!
interface Port-Channel5
   description PortChannel5
   switchport trunk allowed vlan 120
   switchport mode trunk
   mlag 5
   spanning-tree portfast
!
interface Port-Channel6
   description PortChannel6
   switchport trunk allowed vlan 121
   switchport mode trunk
   mlag 6
   spanning-tree portfast
!
interface Ethernet1
   description P2P_DC2_SPINE1_Ethernet2
   mtu 9214
   no switchport
   ip address 172.31.200.5/31
!
interface Ethernet2
   description P2P_DC2_SPINE2_Ethernet2
   mtu 9214
   no switchport
   ip address 172.31.200.7/31
!
interface Ethernet3
   description MLAG_DC2_LEAF1A_Ethernet3
   channel-group 3 mode active
!
interface Ethernet4
   description MLAG_DC2_LEAF1A_Ethernet4
   channel-group 3 mode active
!
interface Ethernet5
   description SERVER_dc2-server01_Eth2
   channel-group 5 mode active
!
interface Ethernet6
   description SERVER_dc2-server02_Eth2
   channel-group 6 mode active
!
interface Loopback0
   description ROUTER_ID
   ip address 192.168.200.4/32
!
interface Loopback1
   description VXLAN_TUNNEL_SOURCE
   ip address 192.168.202.3/32
!
interface Loopback10
   description DIAG_VRF_RED
   vrf RED
   ip address 10.255.10.4/32
!
interface Loopback20
   description DIAG_VRF_BLUE
   vrf BLUE
   ip address 10.255.20.4/32
!
interface Management0
   description OOB_MANAGEMENT
   vrf MGMT
   ip address 172.100.100.122/24
   ipv6 address 2001:172:100:100::11/80
!
interface Vlan120
   description VRF_RED_VLAN_120
   vrf RED
   ip address virtual 10.1.20.1/24
!
interface Vlan121
   description VRF_BLUE_VLAN_121
   vrf BLUE
   ip address virtual 10.1.21.1/24
!
interface Vlan4093
   description MLAG_L3
   mtu 9214
   ip address 10.255.252.1/31
!
interface Vlan4094
   description MLAG
   mtu 9214
   no autostate
   ip address 10.255.251.1/31
!
interface Vxlan1
   description DC2_LEAF1B_VTEP
   vxlan source-interface Loopback1
   vxlan virtual-router encapsulation mac-address mlag-system-id
   vxlan udp-port 4789
   vxlan vlan 120 vni 10120
   vxlan vlan 121 vni 10121
   vxlan vrf BLUE vni 20
   vxlan vrf RED vni 10
!
ip virtual-router mac-address 00:00:00:00:00:01
ip address virtual source-nat vrf BLUE address 10.255.20.4
ip address virtual source-nat vrf RED address 10.255.10.4
!
ip routing
ip routing vrf BLUE
no ip routing vrf MGMT
ip routing vrf RED
!
ip prefix-list PL-LOOPBACKS-EVPN-OVERLAY
   seq 10 permit 192.168.200.0/24 eq 32
   seq 20 permit 192.168.202.0/24 eq 32
!
mlag configuration
   domain-id DC2_LEAF1
   local-interface Vlan4094
   peer-address 10.255.251.0
   peer-link Port-Channel3
   reload-delay mlag 300
   reload-delay non-mlag 330
!
ip route vrf MGMT 0.0.0.0/0 172.100.100.1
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
router bgp 65201
   router-id 192.168.200.4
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
   neighbor MLAG-IPv4-UNDERLAY-PEER remote-as 65201
   neighbor MLAG-IPv4-UNDERLAY-PEER next-hop-self
   neighbor MLAG-IPv4-UNDERLAY-PEER description DC2_LEAF1A
   neighbor MLAG-IPv4-UNDERLAY-PEER route-map RM-MLAG-PEER-IN in
   neighbor MLAG-IPv4-UNDERLAY-PEER password 7 vnEaG8gMeQf3d3cN6PktXQ==
   neighbor MLAG-IPv4-UNDERLAY-PEER send-community
   neighbor MLAG-IPv4-UNDERLAY-PEER maximum-routes 12000
   neighbor 10.255.252.0 peer group MLAG-IPv4-UNDERLAY-PEER
   neighbor 10.255.252.0 description DC2_LEAF1A_Vlan4093
   neighbor 172.31.200.4 peer group IPv4-UNDERLAY-PEERS
   neighbor 172.31.200.4 remote-as 65200
   neighbor 172.31.200.4 description DC2_SPINE1_Ethernet2
   neighbor 172.31.200.6 peer group IPv4-UNDERLAY-PEERS
   neighbor 172.31.200.6 remote-as 65200
   neighbor 172.31.200.6 description DC2_SPINE2_Ethernet2
   neighbor 192.168.200.1 peer group EVPN-OVERLAY-PEERS
   neighbor 192.168.200.1 remote-as 65200
   neighbor 192.168.200.1 description DC2_SPINE1_Loopback0
   neighbor 192.168.200.2 peer group EVPN-OVERLAY-PEERS
   neighbor 192.168.200.2 remote-as 65200
   neighbor 192.168.200.2 description DC2_SPINE2_Loopback0
   redistribute connected route-map RM-CONN-2-BGP
   !
   vlan 120
      rd 192.168.200.4:10120
      route-target both 10120:10120
      redistribute learned
   !
   vlan 121
      rd 192.168.200.4:10121
      route-target both 10121:10121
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
      rd 192.168.200.4:20
      route-target import evpn 20:20
      route-target export evpn 20:20
      router-id 192.168.200.4
      redistribute connected
   !
   vrf RED
      rd 192.168.200.4:10
      route-target import evpn 10:10
      route-target export evpn 10:10
      router-id 192.168.200.4
      redistribute connected
!
end
```
## show version

```
Arista cEOSLab
Hardware version: 
Serial number: A18D8B80E28939E95E17AC688DD1D7E4
Hardware MAC address: 001c.7344.e5ea
System MAC address: 001c.7344.e5ea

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
Free memory: 4349132 kB
```
