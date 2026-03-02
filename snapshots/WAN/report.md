# WAN Commands Output

## Table of Contents

- [show lldp neighbors](#show-lldp-neighbors)
- [show ip interface brief](#show-ip-interface-brief)
- [show interfaces description](#show-interfaces-description)
- [show version](#show-version)
- [show running-config](#show-running-config)
## show interfaces description

```
Interface                      Status         Protocol           Description
Et1                            up             up                 
Et2                            up             up                 
Et3                            up             up                 
Et4                            up             up                 
Ma0                            up             up
```
## show ip interface brief

```
Address
Interface       IP Address            Status     Protocol        MTU    Owner  
--------------- --------------------- ---------- ------------ --------- -------
Management0     172.100.100.30/24     up         up             1500
```
## show lldp neighbors

```
Last table change time   : 0:00:19 ago
Number of table inserts  : 33
Number of table deletes  : 13
Number of table drops    : 0
Number of table age-outs : 13

Port          Neighbor Device ID       Neighbor Port ID    TTL
---------- ------------------------ ---------------------- ---
Et1           dc1-border-leaf1         Ethernet5           120
Et2           dc1-border-leaf2         Ethernet5           120
Et3           dc2-border-leaf1         Ethernet5           120
Et4           dc2-border-leaf2         Ethernet5           120
Ma0           dc1-client1              0242.ac64.646f      120
Ma0           dc2-client1              0242.ac64.6483      120
Ma0           dc1-client4              0242.ac64.6472      120
Ma0           dc1-client3              0242.ac64.6471      120
Ma0           dc2-client3              0242.ac64.6485      120
Ma0           dc1-client2              0242.ac64.6470      120
Ma0           dc2-client2              0242.ac64.6484      120
Ma0           dc2-client4              0242.ac64.6486      120
Ma0           dc2-spine1               Management0         120
Ma0           dc2-border-leaf1         Management0         120
Ma0           dc2-spine2               Management0         120
Ma0           dc1-leaf2a               Management0         120
Ma0           dc2-leaf2b               Management0         120
Ma0           dc1-border-leaf2         Management0         120
Ma0           dc1-leaf1b               Management0         120
Ma0           dc1-spine1               Management0         120
```
## show running-config

```
! Command: show running-config
! device: wan (cEOSLab, EOS-4.32.0F-36401836.4320F (engineering build))
!
no aaa root
!
username admin privilege 15 role network-admin secret sha512 $6$pf7Bkf/xL5q4DhW4$3Qx47B3AZrC/fqcvD4u1uPHgBMH5s7EB4n0tUD8P5KRANoODwJ.qzUmfnRBglG9uU5F8tQPRqfH2mGf5Z7ST41
!
transceiver qsfp default-mode 4x10G
!
service routing protocols model multi-agent
!
hostname wan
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
!
interface Ethernet2
!
interface Ethernet3
!
interface Ethernet4
!
interface Management0
   description oob_management
   vrf MGMT
   ip address 172.100.100.30/24
   ipv6 address 2001:172:100:100::1b/80
!
no ip routing
no ip routing vrf MGMT
!
ip route vrf MGMT 0.0.0.0/0 172.100.100.1
!
ipv6 route vrf MGMT ::/0 2001:172:100:100::1
!
end
```
## show version

```
Arista cEOSLab
Hardware version: 
Serial number: 03208C6F40E748953250FA3E2970C68D
Hardware MAC address: 001c.738e.8aef
System MAC address: 001c.738e.8aef

Software image version: 4.32.0F-36401836.4320F (engineering build)
Architecture: x86_64
Internal build version: 4.32.0F-36401836.4320F
Internal build ID: e97bbe15-478c-45d1-84fa-332db23aef84
Image format version: 1.0
Image optimization: None

cEOS tools version: (unknown)
Kernel version: 6.14.0-37-generic

Uptime: 18 minutes
Total memory: 32636864 kB
Free memory: 4731968 kB
```
