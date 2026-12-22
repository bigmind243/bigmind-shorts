META={
"aci_centralise":("Cisco ACI : 100 switchs gérés depuis un seul endroit","Changer un mot de passe sur 100 switchs, un par un ? Avec Cisco ACI, tout se gère depuis un seul endroit 🧠","#cisco #aci #datacenter #sdn #reseau"),
"aci_3_apic":("Cisco ACI : pourquoi il faut au moins 3 APIC","Pourquoi Cisco impose un cluster de 3 APIC dans une fabric ACI ? La réponse : la résilience 🛡️","#cisco #aci #apic #datacenter #reseau"),
"aci_bridge_domain":("Bridge domain ACI : plus qu'un simple VLAN","Le bridge domain dans Cisco ACI ressemble à un VLAN… mais sans ses limites 🧩","#cisco #aci #vlan #datacenter #reseau"),
"aci_l3out":("L3Out : la porte de sortie de ta fabric ACI","Tes serveurs ACI doivent sortir vers Internet ou un autre réseau ? C'est le rôle du L3Out 🚪","#cisco #aci #routage #datacenter #reseau"),
"aci_network_centric":("Network centric : le dialogue de sourds réseau / appli","« Mon appli ne marche pas » – « C'est quoi ton IP ? » : le vrai problème de l'approche network centric 😅","#cisco #aci #reseau #datacenter #devops"),
"aci_vpc":("vPC : 2 switchs vus comme un seul","Un serveur branché sur 2 switchs qui croit n'en voir qu'un seul : c'est le vPC 🔗","#cisco #nexus #vpc #datacenter #reseau"),
"ospf_etats":("OSPF : les états DOWN et ATTEMPT expliqués","Avant de devenir voisins, deux routeurs OSPF passent par plusieurs états. Les premiers : DOWN et ATTEMPT 🤝","#ospf #routage #cisco #ccnp #reseau"),
"ospf_passive":("OSPF passive-interface : stop aux Hello inutiles","Pourquoi envoyer des Hello OSPF vers un LAN où il n'y a aucun routeur ? La passive-interface règle ça 🔇","#ospf #routage #cisco #ccna #reseau"),
"ospf_lsa1":("OSPF : le LSA type 1 ne quitte jamais sa zone","Le LSA type 1 est le premier LSA construit par un routeur OSPF… et il reste dans sa zone 📍","#ospf #lsa #routage #ccnp #reseau"),
"bgp_activer":("Activer BGP en quelques commandes Cisco","router bgp, router-id, neighbor remote-as : la base pour monter une session BGP 🌐","#bgp #routage #cisco #ccnp #reseau"),
"lldp":("LLDP : le CDP qui parle à tout le monde","CDP ne parle que Cisco. LLDP, lui, découvre aussi tes switchs Aruba et tes serveurs HP 🔍","#lldp #cdp #switch #ccna #reseau"),
"vtp":("100 VLAN sur 40 switchs ? VTP !","Créer 100 VLAN à la main sur 40 switchs ? VTP les crée une fois et les propage partout ⚡","#vtp #vlan #switch #ccna #reseau"),
"trunk":("Le port trunk : plusieurs VLAN sur un seul câble","Un seul port, plusieurs VLAN : le trunk tague chaque trame pour que l'autre switch s'y retrouve 🏷️","#trunk #vlan #8021q #ccna #reseau"),
"vlan_natif":("Le VLAN natif : celui qu'on ne tague pas","Sur un trunk, tous les VLAN sont tagués… sauf un : le VLAN natif 🏳️","#vlan #trunk #switch #ccna #reseau"),
"root_guard":("Root Guard : protège ton root bridge","Si le root bridge change, toute ta topologie STP change. Root Guard est là pour l'éviter 🛡️","#stp #spanningtree #switch #ccna #reseau"),
"stp_cout":("Spanning tree : comment se calcule le coût ?","10 Mb/s = 100, 100 Mb/s = 19, 1 Gb/s = 4 : c'est avec ce coût que STP choisit le meilleur chemin 🧮","#stp #spanningtree #switch #ccna #reseau"),
"portfast":("PortFast : fini les 30 secondes d'attente","Ton PC attend 30 secondes avant d'avoir le réseau ? PortFast le passe directement en forwarding 🚀","#portfast #stp #switch #ccna #reseau"),
"aci_port_zero_config":("Cisco ACI : un port allumé mais zéro config","Tu branches un serveur sur un leaf ACI… et rien ne passe. Normal : le port n'a aucune configuration 🔌","#cisco #aci #datacenter #leaf #reseau"),
"aci_vrf":("Le VRF dans Cisco ACI, à quoi ça sert ?","Bridge domain pour le niveau 2, VRF pour le niveau 3 : voici le rôle du VRF dans ACI 🧭","#cisco #aci #vrf #datacenter #reseau"),
"cdp":("CDP : qui est branché sur mon switch ?","Pas de schéma réseau ? Le protocole CDP te dit qui est branché sur ton switch, sur quel port et avec quelle version 🕵️","#cdp #cisco #switch #ccna #reseau"),
"mstp":("1000 VLAN = 1000 spanning tree ? Voici MSTP","Avec PVST+, chaque VLAN a son spanning tree… et ses BPDU. MSTP règle ce problème 🌳","#mstp #stp #vlan #ccnp #reseau"),
"cut_through":("Cut-through : le switch qui n'attend pas","En mode cut-through, le switch transmet le paquet sans attendre de l'avoir reçu en entier ⚡","#switch #switching #ethernet #ccna #reseau"),
"ios_modes":("Cisco IOS : le mode utilisateur expliqué","Un chevron après le nom de ton switch Cisco ? C'est le mode utilisateur, et il ne permet pas grand-chose 🔐","#cisco #ios #switch #ccna #reseau"),
"demarrage_cisco":("Comment démarre un switch ou un routeur Cisco","ROM, bootstrap, Flash, RAM, NVRAM : voici ce qui se passe quand tu allumes un équipement Cisco 🔄","#cisco #ios #routeur #ccna #reseau"),
"ssh":("Activer SSH sur un switch Cisco","Telnet envoie tout en clair. SSH chiffre : voici les étapes pour l'activer sur un équipement Cisco 🔒","#ssh #cisco #securite #ccna #reseau"),
"root_bridge":("Root bridge : le chef du spanning tree","Pour casser les boucles, STP choisit d'abord un switch central : le root bridge 👑","#stp #spanningtree #switch #ccna #reseau"),
"connecteurs":("RJ45 ou SFP : quel connecteur choisir ?","Interface Ethernet ou fibre ? C'est elle qui décide si tu as besoin d'un connecteur RJ45 ou SFP 🔌","#reseau #rj45 #sfp #fibre #informatique"),
"cables":("Câble cuivre ou fibre : lequel pour quel port ?","Cuivre pour le RJ45, fibre pour le SFP : le bon câble dépend de l'interface 🧵","#reseau #cable #fibre #ethernet #informatique"),
"champ_protocole":("Le champ Protocole de l'en-tête IP : 1 = ICMP, 6 = TCP","Dans l'en-tête IP, un champ indique ce que transporte le paquet : 1 pour ICMP, 6 pour TCP 📦","#reseau #ip #icmp #tcp #ccna"),
"ipv4_32_bits":("IPv4 : 4 octets, 32 bits, c'est quoi ?","Une adresse IPv4, c'est 4 octets de 8 bits, soit 32 bits. Voici pourquoi 🔢","#ipv4 #adresseip #reseau #ccna #informatique"),
}
META.update({
"ospf_lsa5":("OSPF : le LSA type 5 voyage dans toutes les zones","Tu redistribues des routes dans OSPF ? L'ASBR génère un LSA type 5, propagé tel quel dans toutes les zones 🌍","#ospf #lsa #routage #ccnp #reseau"),
"linkstate_vs_dv":("Link-state contre distance vector, la différence","Un protocole distance vector connaît juste le prochain saut. Un protocole link-state comme OSPF voit toute la carte 🗺️","#ospf #eigrp #routage #ccna #reseau"),
"ospf_stub":("OSPF : une zone stub, c'est quoi ?","Une zone stub OSPF refuse les routes externes générées par l'ASBR. Résultat : moins de routes 📉","#ospf #stub #routage #ccnp #reseau"),
})
META.update({"tcp_flags":("Flags TCP : pourquoi SYN-ACK s'écrit 0x12","SYN, SYN-ACK, ACK : chaque flag TCP a son code en binaire. Le SYN-ACK, c'est 0x12 🔢","#tcp #wireshark #reseau #ccna #informatique")})
META.update({"mgmt_vs_prod":("Réseau de management vs réseau de production","Pourquoi séparer le réseau de management du réseau de production ? Pour garder la main même quand la prod tombe 🛠️","#reseau #cisco #securite #datacenter #ccna")})
META.update({
"ise_chemin_trafic":("Cisco ISE n'est pas dans le chemin du trafic","Cisco ISE décide, mais ce n'est pas lui qui bloque : ce sont tes switchs et routeurs, via RADIUS 👮","#cisco #ise #radius #securite #reseau"),
"ise_posture":("Cisco ISE : pas de Windows 10, pas d'accès au réseau","Avec Secure Client, Cisco ISE sait ce qui tourne sur ton PC… et peut te refuser l'accès au réseau 🚫","#cisco #ise #posture #securite #reseau"),
})
META.update({
"ospf_auth":("OSPF : pourquoi mettre un mot de passe ?","Et si quelqu'un branchait son routeur au milieu pour parler OSPF avec toi ? L'authentification OSPF l'en empêche 🔐","#ospf #securite #routage #ccnp #reseau"),
"ospf_tables":("OSPF : la table de voisinage et la LSDB","Deux routeurs OSPF échangent d'abord des Hello, puis leurs LSA : voici la table de voisinage et la LSDB 📚","#ospf #lsdb #routage #ccna #reseau"),
})
META.update({"ospf_lsa2":("OSPF : le LSA type 2, seul le DR l'envoie","Sur un réseau multi-accès, tous les routeurs envoient un LSA type 1… mais seul le DR envoie le LSA type 2 📢","#ospf #lsa #dr #ccnp #reseau")})
META.update({"ospf_lsa3":("OSPF : LSA type 3, le côté distance vector","Dans une zone, OSPF doit tout savoir. Entre zones ? Il se comporte comme un distance vector, grâce au LSA type 3 🔁","#ospf #lsa #multiarea #ccnp #reseau")})
META.update({"sdwan_besoin":("Pourquoi le WAN est né : relier le siège aux sites","Le serveur est au siège… mais les sites distants n'y ont pas accès. C'est là que naît le WAN 🌍","#sdwan #wan #cisco #reseau #ccnp"),
"device_template":("SD-WAN : CLI ou template, il faut choisir","Dans Cisco SD-WAN, un équipement se configure soit en CLI, soit en template vManage. Jamais les deux ⚙️","#sdwan #vmanage #cisco #automatisation #reseau")})
META.update({"centralized_policy":("SD-WAN : centralized policy vs localized policy","Dans Cisco SD-WAN, une policy passe soit par le vSmart, soit directement sur le routeur. Voici la différence 🧭","#sdwan #vsmart #policy #cisco #reseau")})
META.update({"aar":("SD-WAN AAR : Telnet et SSH par le MPLS d'abord","Perte max 6 %, latence 150 ms, jitter 60 ms : avec l'Application-Aware Routing, Cisco SD-WAN choisit le bon lien 🛣️","#sdwan #aar #mpls #cisco #reseau")})
META.update({"dpi":("SD-WAN DPI : le routeur reconnaît l'application","Plus besoin de port ni de protocole : avec le DPI, le routeur reconnaît Amazon tout seul et l'envoie sur le MPLS 🔍","#sdwan #dpi #cisco #qos #reseau"),
"sdn":("SDN : et si tout le réseau était piloté par un logiciel ?","Software Defined Networking : l'idée qui a changé la façon de gérer routeurs et switchs 💡","#sdn #sdwan #reseau #cisco #automatisation")})
META.update({"local_breakout":("SD-WAN : le local breakout évite l'engorgement du hub","Tout faire passer par le hub de Paris pour aller sur Internet ? Bonjour la congestion. Le local breakout règle ça 🚦","#sdwan #dia #localbreakout #cisco #reseau"),
"control_connections":("SD-WAN : à quoi servent les control connections ?","2 vSmart, 2 vBond, 1 vManage : voici ce que montre show control connections sur un routeur SD-WAN 🔗","#sdwan #vsmart #vbond #vmanage #cisco")})
META.update({"aws_vpc_region":("AWS : un VPC ne quitte jamais sa région","Un VPC créé à Paris ne se retrouvera jamais à Francfort. Et attention : 5 VPC max par région ☁️","#aws #vpc #cloud #reseau #awsnetworking")})
