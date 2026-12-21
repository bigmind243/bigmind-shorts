# key, segs (approx seg starts), theme(prompt), badge theme, title lines
PICKS=[
("A1",[[114,181]],"ACI","ACI",[["100 SWITCHS",0],["À GÉRER ? ACI",0],["CENTRALISE TOUT",1]],"aci_centralise"),
("A2",[[37,95]],"ACI","ACI",[["POURQUOI",0],["3 APIC DANS",0],["CISCO ACI ?",1]],"aci_3_apic"),
("A4",[[94,147]],"ACI","ACI",[["LE BRIDGE DOMAIN,",0],["PLUS QU'UN",0],["SIMPLE VLAN",1]],"aci_bridge_domain"),
("A7",[[5,46],[86,94]],"ACI","ACI",[["L3OUT : LA",0],["PORTE DE SORTIE",0],["DE LA FABRIC",1]],"aci_l3out"),
("A9",[[34,81],[141,162]],"ACI","ACI",[["NETWORK CENTRIC :",0],["LE DIALOGUE",0],["DE SOURDS",1]],"aci_network_centric"),
("A10",[[6,74]],"ACI","ACI",[["vPC : 2 SWITCHS",0],["VUS COMME",0],["UN SEUL",1]],"aci_vpc"),
("O2",[[36,56],[95,146]],"OSPF","OSPF",[["OSPF : LES ÉTATS",0],["DOWN PUIS",0],["ATTEMPT",1]],"ospf_etats"),
("O6",[[68,100],[221,258]],"OSPF","OSPF",[["PASSIVE",0],["INTERFACE :",0],["STOP AUX HELLO",1]],"ospf_passive"),
("O7",[[15,81]],"OSPF","OSPF",[["LE LSA TYPE 1",0],["NE QUITTE JAMAIS",0],["SA ZONE",1]],"ospf_lsa1"),
("B5",[[101,160]],"BGP","BGP",[["ACTIVER BGP",0],["EN QUELQUES",0],["COMMANDES",1]],"bgp_activer"),
("C11",[[9,32],[134,162],[172,192]],"CCNA","SWITCHING",[["LLDP : LE CDP",0],["QUI PARLE À",0],["TOUT LE MONDE",1]],"lldp"),
("C12",[[36,88]],"CCNA","SWITCHING",[["100 VLAN SUR",0],["40 SWITCHS ?",0],["VTP !",1]],"vtp"),
("C13",[[40,63],[108,147]],"CCNA","SWITCHING",[["LE PORT TRUNK",0],["TRANSPORTE",0],["PLUSIEURS VLAN",1]],"trunk"),
("C13",[[160,216]],"CCNA","SWITCHING",[["LE VLAN NATIF,",0],["CELUI QU'ON",0],["NE TAGUE PAS",1]],"vlan_natif"),
("C16",[[5,58]],"CCNA","SWITCHING",[["ROOT GUARD",0],["PROTÈGE TON",0],["ROOT BRIDGE",1]],"root_guard"),
("C16",[[149,213]],"CCNA","SWITCHING",[["STP : COMMENT",0],["SE CALCULE",0],["LE COÛT ?",1]],"stp_cout"),
("C3",[[69,88],[148,200]],"CCNA","SWITCHING",[["PORTFAST : PLUS",0],["DE 30 SECONDES",0],["D'ATTENTE",1]],"portfast"),
]
PICKS+=[
("A11",[[80,131]],"ACI","ACI",[["PORT ACI :",0],["ALLUMÉ MAIS",0],["ZÉRO CONFIG",1]],"aci_port_zero_config"),
("A8",[[5,46],[105,137]],"ACI","ACI",[["LE VRF DANS",0],["ACI, À QUOI",0],["ÇA SERT ?",1]],"aci_vrf"),
("C10",[[0,29],[114,163]],"CCNA","SWITCHING",[["CDP : QUI EST",0],["BRANCHÉ SUR",0],["MON SWITCH ?",1]],"cdp"),
("C17",[[104,143],[168,199]],"CCNA","SWITCHING",[["1000 VLAN =",0],["1000 SPANNING",0],["TREE ? MSTP",1]],"mstp"),
("C5",[[56,69],[171,219]],"CCNA","SWITCHING",[["CUT-THROUGH :",0],["LE SWITCH QUI",0],["N'ATTEND PAS",1]],"cut_through"),
("C6",[[34,96]],"CCNA","CCNA",[["CISCO IOS :",0],["LE MODE",0],["UTILISATEUR",1]],"ios_modes"),
("C8",[[64,90],[167,200],[228,252]],"CCNA","CCNA",[["COMMENT",0],["DÉMARRE UN",0],["ÉQUIPEMENT CISCO",1]],"demarrage_cisco"),
("C9",[[45,98]],"CCNA","CCNA",[["ACTIVER SSH",0],["SUR UN SWITCH",0],["CISCO",1]],"ssh"),
("C14",[[267,299],[351,392]],"CCNA","SWITCHING",[["ROOT BRIDGE :",0],["LE CHEF DU",0],["SPANNING TREE",1]],"root_bridge"),
]
PICKS+=[
("F1",[[38,84],[160,194]],"BASE","RÉSEAU",[["RJ45 OU SFP ?",0],["LE BON",0],["CONNECTEUR",1]],"connecteurs"),
("F2",[[130,175]],"BASE","RÉSEAU",[["CUIVRE OU FIBRE ?",0],["QUEL CÂBLE",0],["POUR QUEL PORT",1]],"cables"),
("F3",[[25,56],[131,163]],"BASE","RÉSEAU",[["ICMP, TCP :",0],["LE CHAMP",0],["PROTOCOLE",1]],"champ_protocole"),
]
PICKS+=[("F4",[[138,180]],"BASE","RÉSEAU",[["IPV4 : 4 OCTETS,",0],["32 BITS,",0],["C'EST QUOI ?",1]],"ipv4_32_bits")]
PICKS+=[
("O10",[[15,56],[112,137]],"OSPF","OSPF",[["LE LSA TYPE 5",0],["VOYAGE DANS",0],["TOUTES LES ZONES",1]],"ospf_lsa5"),
("O7",[[136,199]],"OSPF","OSPF",[["LINK-STATE",0],["CONTRE DISTANCE",0],["VECTOR",1]],"linkstate_vs_dv"),
("O12",[[167,226]],"OSPF","OSPF",[["ZONE STUB :",0],["PAS DE ROUTES",0],["EXTERNES",1]],"ospf_stub"),
]
PICKS+=[("F5",[[68,135]],"BASE","RÉSEAU",[["SYN-ACK = 0X12 ?",0],["LES FLAGS TCP",0],["EN BINAIRE",1]],"tcp_flags")]
PICKS+=[("I1",[[127,185]],"ISE","RÉSEAU",[["RÉSEAU DE",0],["MANAGEMENT VS",0],["PRODUCTION",1]],"mgmt_vs_prod")]
PICKS+=[
("I2",[[67,102],[218,263]],"ISE","ISE",[["ISE N'EST PAS",0],["DANS LE CHEMIN",0],["DU TRAFIC",1]],"ise_chemin_trafic"),
("I4",[[160,234]],"ISE","ISE",[["WINDOWS 10 ?",0],["PAS D'ACCÈS",0],["AU RÉSEAU",1]],"ise_posture"),
]
FIX={
"aci_bridge_domain":[("Pourquoi ? Arrêténie que le","Retenez que le"),("parce qu'il n'a pas beaucoup de lignes. En fait, il n'a pas","parce qu'il n'a pas")],
"aci_network_centric":[("est se liper","est l'IP")],
"aci_port_zero_config":[("Lyft","leaf"),("port A","port 1")],
"aci_vpc":[("virtual pour channel","virtual port channel"),("pour couper court le VPC","pour faire court le vPC"),("leaf sans 1 et sans 2","leaf 101 et 102"),("du VPC","du vPC"),("le VPC va","le vPC va")],
"aci_vrf":[("for holding domain","forwarding domain"),("vous pouvez observer une autre VRF","vous pouvez avoir une autre VRF")],
"bgp_activer":[("votre procès plutôt","votre process, plutôt"),("Je peux aussi voir que je suis à IPBGP, vous allez voir que ça m'arrive,","Je peux aussi faire un show ip bgp :"),("vous allez voir ce que je n'ai pas","je n'ai pas")],
"cdp":[("Cisco Disco MeriProtocol","Cisco Discovery Protocol"),("connecté dans votre code de quoi, la découverte de réseau","connecté dans votre réseau. La découverte réseau"),("les sujets de distribution","les switchs de distribution"),("les sujets des distributions","les switchs de distribution"),("Et ce cours, en fait, je vais","Dans ce cours, je vais")],
"cut_through":[("le CATS. Le CATS True Switching, ça c'est en anglais. Le CATS True Switching,","le cut-through. Le cut-through switching, c'est en anglais. En cut-through, quand le"),("PC ou bien, quand l'équipement","équipement"),("laisser voir ce paquet","recevoir ce paquet"),("le PCA","le PC A")],
"demarrage_cisco":[("sous attention","sous tension"),("les systèmes d'éclotation","le système d'exploitation"),("NVIRAM","NVRAM"),("Donc c'est qui va se passer","Donc ce qui va se passer"),("c'est qu'il fait, il va charger","il va charger")],
"connecteurs":[("interface Internet","interface Ethernet"),("À dire que","C'est-à-dire que")],
}
FIX.update({
"ios_modes":[("mode privilégier","mode privilégié"),("Et plus on parlera","Et puis on parlera"),("Si vous voulez, c'est plus tardé. ",""),("des commandes, des surveillance","des commandes de surveillance")],
"lldp":[("un équipement à Rouba","un équipement Aruba"),("switch à Rouba","switch Aruba"),("Discovery Protocole","Discovery Protocol")],
"mstp":[("vulnérable face au bout, veut dire aussi","vulnérable face aux boucles. Et activer une instance, ça veut dire aussi"),("doublent attachés","doublement attachés")],
"ospf_etats":[("Alors, la tente, c'est quoi","Alors, ATTEMPT, c'est quoi"),("c'est le état","c'est l'état"),("mettant que","admettons que"),("c'est qui va faire","ce qu'il va faire"),("intervalle régulé","intervalle régulier")],
"portfast":[("l'espagnolitrie","le spanning tree"),("bar métal","bare metal"),("leur maître","les mettre"),("port-faste","PortFast")],
"root_bridge":[("tu sais quoi ?","c'est quoi ?"),("STPC dit","STP se dit"),("pêcher sous toute","empêcher toute"),("d'états, de blocages, bien","des états de blocage, ou bien"),("connectées","connectés"),("centrales","central")],
"root_guard":[("d'exinated port","designated port"),("l'atopologie","la topologie")],
"ssh":[("VTUI","VTY")],
"stp_cout":[("ROOTA PAD COAST","root path cost"),("éternelle de 10 MHz","Ethernet de 10 Mb/s"),("un coup de 100 MHz","un coût de 100"),("éternelle de 100 MHz","Ethernet de 100 Mb/s"),("un coup de 19 MHz","un coût de 19"),("éternelle de 1 Giga, donc 1000 MHz","Ethernet de 1 Giga, donc 1000 Mb/s"),("un coup de 4 MHz","un coût de 4"),("il y a un coup","il y a un coût"),("du coup, là","du coût, là"),("le coup c'est","le coût c'est"),("du Mega","du 10 Mb/s")],
"trunk":[("Port Trunk","port trunk"),("transporter de, je dirais","transporter deux, je dirais"),("transporter de ou plusieurs","transporter deux ou plusieurs"),("De ou plusieurs VLAN, et c'est en l'utilisant","Deux ou plusieurs VLAN. Et c'est en utilisant"),("le switch la puisse","le switch là puisse"),("où c'est trouve","où se trouve")],
"vlan_natif":[("ports troncs","ports trunk"),("votre tronc","votre trunk"),("VLAN-1","VLAN 1"),("C'est VLAN natif. ",""),("on pourra laisser, en fait, ils","ils"),("c'est rentaguer","sera tagué"),("port de tronc","port trunk")],
"vtp":[("Cisco, si vous voulez à développer ces protocoles qu'on appelle VTP","Cisco a développé un protocole qu'on appelle VTP")],
})
PICKS+=[
("O13",[[88,136],[185,215]],"OSPF","OSPF",[["OSPF : POURQUOI",0],["UN MOT DE",0],["PASSE ?",1]],"ospf_auth"),
("O14",[[20,58],[174,201]],"OSPF","OSPF",[["OSPF : TABLE",0],["DE VOISINAGE",0],["ET LSDB",1]],"ospf_tables"),
]
PICKS+=[("O8",[[23,41],[197,245]],"OSPF","OSPF",[["LE LSA TYPE 2,",0],["SEUL LE DR",0],["L'ENVOIE",1]],"ospf_lsa2")]
PICKS+=[("O9",[[111,160]],"OSPF","OSPF",[["LSA TYPE 3 :",0],["OSPF DEVIENT",0],["DISTANCE VECTOR",1]],"ospf_lsa3")]
PICKS+=[("S1",[[149,200]],"SDWAN","SD-WAN",[["POURQUOI LE WAN",0],["EST NÉ :",0],["RELIER LES SITES",1]],"sdwan_besoin"),
("S10",[[93,131],[152,180]],"SDWAN","SD-WAN",[["SD-WAN :",0],["CLI OU",0],["TEMPLATE ?",1]],"device_template")]
PICKS+=[("S11",[[47,56],[76,116],[141,158]],"SDWAN","SD-WAN",[["CENTRALIZED VS",0],["LOCALIZED",0],["POLICY",1]],"centralized_policy")]
FIX.update({"centralized_policy":[("vizmart Edge","vManage"),("centralise policier","centralized policy"),("centralises policiers","centralized policies"),("localise policier","localized policy"),("policiers","policies"),("policier","policy"),("vizmartes","vSmart"),("vizmarte","vSmart"),("vizmart","vSmart"),("ruteur","routeur"),("ruteurs","routeurs")]})
PICKS+=[("S12",[[30,57],[62,105]],"SDWAN","SD-WAN",[["AAR : TELNET ET",0],["SSH PAR LE",0],["MPLS D'ABORD",1]],"aar")]
FIX.update({"aar":[("telles mettes","Telnet"),("tel met","Telnet"),("PLMET","Telnet"),("liaison interne","liaison Internet"),("des CSL","des SLA"),("un SL","un SLA"),("ce SL","ce SLA"),("l'ingiteur","le jitter"),("150 000 de secondes","150 millisecondes"),("60 000 de secondes","60 millisecondes"),("admettant que","admettons que")]})
PICKS+=[("S13",[[25,55],[69,111]],"SDWAN","SD-WAN",[["DPI : LE ROUTEUR",0],["RECONNAÎT",0],["L'APPLICATION",1]],"dpi"),
("S4",[[75,142]],"SDWAN","SD-WAN",[["SDN : ET SI LE",0],["RÉSEAU ÉTAIT",0],["UN LOGICIEL ?",1]],"sdn")]
FIX.update({"dpi":[("de l'inspectation","Deep Packet Inspection"),("motor S1","moteur SD-WAN"),("moteur des pays","moteur DPI"),("c'est fruit là concernent le fruit","ce flux-là concerne le flux"),("les fruits","les flux"),("le fruit","le flux"),("dachs en ligne","d'achats en ligne"),("émerions","aimerions"),("c'est l'an apolitique moi en m'a dit","c'est la politique qui m'a dit"),("essaie là","SLA"),("examine","agreement")],
"sdn":[("D pour D5","D pour Defined"),("en anglais, D5","en anglais, Defined"),("PUNN pour network","N pour Network"),("suits","switchs"),("v'est dire","veut dire"),("s'est faits et contrôlé","était géré et contrôlé")]})
PICKS+=[("S8",[[40,59],[98,150]],"SDWAN","SD-WAN",[["LOCAL BREAKOUT :",0],["NE PLUS TOUT",0],["ENVOYER AU HUB",1]],"local_breakout"),
("S9",[[35,50],[73,96],[117,141]],"SDWAN","SD-WAN",[["SD-WAN : LES",0],["CONTROL",0],["CONNECTIONS",1]],"control_connections")]
FIX.update({"local_breakout":[("DEA","DIA"),("Benspoken","hub and spoke"),("en fuite","ensuite"),("à le mettant que","en admettant que"),("admettant que","admettons que"),("le un des sites","l'un des sites"),("dans ton plusieurs sites","dans plusieurs sites"),("on va lire vos ressources","vos ressources"),("server applicatives","serveurs applicatifs"),("il faut y tout","et tout"),("au stade","hébergés")],
"control_connections":[("chaud contrôle connection","show control connections"),("vysmart","vSmart"),("vibondes","vBond"),("vimandage","vManage"),("hop ok","up, ok"),("sont bien hop","sont bien up"),("contrôles connections","control connections"),("contrôles connection","control connections"),("contrôle connection","control connection"),("6QSD1","Cisco SD-WAN"),("des managers","de manager"),("sur routeurs","routeurs"),("labici","lab ici")]})
PICKS+=[("W3",[[39,72],[112,143]],"AWS","AWS",[["AWS : UN VPC",0],["NE QUITTE JAMAIS",0],["SA RÉGION",1]],"aws_vpc_region")]
FIX.update({"aws_vpc_region":[("et le VPC était compris","était compris"),("appartient nos régions","appartient à une région"),("dans une esthétant pas sur deux régions","pas être sur deux régions"),("espace cloud et devais","espace cloud AWS"),("ne s'est pas à travers","ne s'étend pas à travers"),("il n'est que vous attendez pas parce que ce VPC se retrouve à front fort","ne vous attendez pas à ce que ce VPC se retrouve à Francfort"),("à front fort","à Francfort"),("J'ai m'a aussi rappelé","J'ai aussi rappelé"),("criez","créez"),("ramener mon stylo","prendre mon stylo")]})
FIX.update({
"champ_protocole":[("c'est rendu des protocoles","ce sont des protocoles"),("ça c'est des protocoles, ça ces deux protocoles","ces deux protocoles"),("Si vous avez, si vous voyez","Si vous voyez"),("ou bien de protocole","ou bien un protocole"),("excuse-moi, j'ai mis l'air 3","excusez-moi, j'ai mis L3")],
"cables":[("le câble cuivre sont utilisés","les câbles cuivre sont utilisés"),("et souvent à ceci aux connecteurs RJ45","et associés aux connecteurs RJ45"),("Les câbles fibres, par contre, le câble fibre, eux,","Les câbles fibre, par contre,"),("Vous venez avec vos câbles cuivres et vous branchez sur vos connecteurs SFP.","Vous venez avec vos câbles fibre et vous branchez sur vos modules SFP."),("normalement le câble qu'on utilise là.","comme le câble de console.")],
"ipv4_32_bits":[("vous auriez trouvé plusieurs parties, sinon on les appelle","vous trouvez plusieurs parties, qu'on appelle"),("à la valeur","a la valeur"),("il taille de 32 bits","a une taille de 32 bits"),("c'est qui m'est fait 4 x 8","ce qui fait 4 x 8")],
"ospf_lsa5":[("C'est laissé à parer pour les routes","C'est le LSA à part pour les routes"),("on nous a fait","nous avons fait"),("l'ERGRP","EIGRP"),("des EIGRP","de l'EIGRP"),("entre les autres zones","avec les autres LSA"),("cet LSA-là va être propagée","ce LSA-là va être propagé"),("cet LSA","ce LSA")," Ça va être propagé dans toutes les zones et ça ne va pas changer.".join(["",""]) and ("et ça ne va pas changer. Ça va être propagé dans toutes les zones et ça ne va pas changer.","sans être modifié.")],
"linkstate_vs_dv":[("va se joindre à R1","veut joindre R1"),("dans sa table des routages","dans sa table de routage"),("des routes qui sont au niveau R1","des routes qui sont derrière R1"),("du NEXOP, en anglais,","du next hop, en anglais,"),("NEXOP","next hop"),("Ça, c'est avec la connaissance qu'on appelle","Ça, c'est ce qu'on appelle")],
"ospf_stub":[("zone stab","zone stub"),("le route externe provienne","les routes externes proviennent"),("Le route externe OSPF provienne","Les routes externes OSPF proviennent"),("Le route externe, il provienne qui génère","Qui génère"),("le route externe","les routes externes")]})
FIX["ospf_stub"].append(("C'est lui qui génère les routes externes.","C'est l'ASBR qui génère les routes externes."))
FIX.update({
"tcp_flags":[("communiquent TCP le premier flag","communiquent en TCP"),("Mettre, se mettre une connexion","Pour mettre en place une connexion"),("le SYN, le SYN, dans","le SYN, dans"),("ce co de l'abinaire","ce code binaire"),("En binaire, vous allez voir 0 comme ça, ok.","En binaire, ça donne 010010."),("C'est où le ACK encore, voilà. Donc ça sera 4-0 plutôt 3-0-1 et ensuite le SYN c'est 0-0-10.","Le ACK, c'est 010000, et le SYN, c'est 000010."),("Ça, ça vous fait un hexadecimal, 12, ok. On va le voir aussi là-bas et on verra aussi pour la partie.","Ça vous fait, en hexadécimal, 12.")],
"mgmt_vs_prod":[("Vous allez savoir","Vous devez savoir"),("routeurs machins","routeurs"),("que nous ne perdons pas","nous ne perdons pas")],
"ise_chemin_trafic":[("police enforcement","policy enforcement"),("politiques des sécurité","politiques de sécurité"),("C'est lui qui applique","Ce qui applique"),("Tout ça et avoir","Pour tout ça et avoir"),("si j'ai vu","si je veux"),("radius","RADIUS"),("ne fait pas partie de chemin","ne fait pas partie du chemin")],
"ise_posture":[("C'est que l'ISE fait, c'est que l'ISE, Cisco au fait a","Ce que l'ISE fait : Cisco a"),("des l'utilisateur","de l'utilisateur"),("Caspersky","Kaspersky")],
"ospf_auth":[("ou admettant que","où, admettons,"),("qui est vous tirer","tirée"),("des mécanismes.","des mécanismes de vérification."),("je saurais","je saurai")],
"ospf_tables":[("qu'est-ce qui se fait","ce qui se passe"),("la première de choses","la première des choses"),("de elo paquets","paquets Hello"),("C'est elo paquets","Ces paquets Hello"),("c'est changé","c'est échangé"),("des elo","des Hello"),("table de routage OSPF","table de voisinage OSPF"),("base donnée","base de données")],
"ospf_lsa2":[("admettant que","admettons que"),("c'est né que","ce n'est que"),("qui va envoyer ces LSA.","qui va envoyer ce LSA ?")],
"ospf_lsa3":[("En étant que","Admettons que"),("Pour communiquer, pour communiquer","Pour communiquer"),("c'est que OSPF est fait, c'est OSPF permet, c'est qu'on appelle le fonctionnement,","ce que OSPF permet, c'est ce qu'on appelle le fonctionnement,"),("mais si 50 LSA,","")]})
FIX.update({
"centralized_policy":[("centralize-policy","centralized policy"),("localize-policy","localized policy"),("le localized policy sont","les localized policies sont"),("les centralized policy sont","les centralized policies sont"),("Vous avez déjà expliqué","Je vais déjà expliquer"),("routeur-edge","routeur Edge"),("et ensuite le vSmart est envoyé, en fait les politiques","et ensuite, les politiques"),("le résultat de ces politiques-là sont envoyées","le résultat de ces politiques-là est envoyé"),("Donc ici on n'a pas le niveau du vSmart-edge,","Donc ici, on n'a pas besoin du vSmart."),("Il y a ce qu'on appelle","Il y a ce qu'on appelle"),("et ensuite les vSmart.","et ensuite vers les routeurs.")],
"aar":[("Telnet, bien SSH","Telnet ou bien SSH"),("ne marche pas, qu'ils puissent plus passer par la liaison MPLS.","ne marche pas, qu'ils puissent utiliser la liaison Internet."),("on sait qu'on appelle un SLAE et en fonction de ces SLE-là","ont ce qu'on appelle un SLA, et en fonction de ce SLA"),("ce SLAE-là","ce SLA"),("qui m'est garantie","qui me garantit"),("je préfère que prioriser","je préfère prioriser")],
"sdwan_besoin":[("Au niveau siège, capable","Un serveur au niveau siège, capable"),("stock les données. Ouais, OK ?","stocke les données."),("C'est comme ça qu'est venu ou bien c'est comme ça que nait le wan traditionnel.","C'est comme ça qu'est né le WAN traditionnel."),("Et le wan traditionnel","Et le WAN traditionnel"),("baison","besoin"),("site distan ?","site distant ?")],
"device_template":[("SD-WAN-VT","SD-WAN"),("que cet équipement soit","que pour cet équipement, soit"),("au CLI","en CLI"),("accéder sur","accéder à"),("faire donc l'objectif","faire les configurations. Donc l'objectif"),("pour un autre, pour un autre routeur","pour un autre routeur"),("récréer","recréer"),("re-utiliser","réutiliser"),("mais non, c'est quoi","Maintenant, c'est quoi")]})
FIX["aar"]=[x for x in FIX["aar"] if "SLAE" not in x[0]]+[("il faudrait qu'ils puissent plus passer","il faudrait qu'ils passent plutôt"),("on sait qu'on appelle un SLE et en fonction de ces SLE-là","ont ce qu'on appelle un SLA, et en fonction de ce SLA"),("ce SLE-là","ce SLA")]
FIX["centralized_policy"].append(("vSmart. si on","vSmart. Si on"))
FIX.update({
"dpi":[("le D-Packet Inspection","le Deep Packet Inspection"),("le moteur SD-WAN le même pouvoir détecter quelle application le flux concerne quelle application","le moteur SD-WAN lui-même détecter quelle application le flux concerne"),("Par exemple, pour nous, LS, sauf que","Sauf que"),("l'engin ou bien le moteur DPI","le moteur DPI"),("ces flux là concernent le flux Amazon","ces flux-là concernent Amazon"),("selon la politique, moi, je dis que Amazon","selon la politique, Amazon")],
"sdn":[("Mais non, c'est quoi","Mais alors, c'est quoi"),("veut dire tout simplement software, donc S pour software","veut dire tout simplement Software Defined Networking : S pour software"),("D pour define,","D pour defined,"),("en anglais define et puis","en anglais, defined, et puis"),("n'est plus nouvelle","n'est plus nouveau"),("ça date un peu d'il y a 5 ans plus ou moins","ça date un peu"),("s'est fait contrôler","était contrôlé")],
"local_breakout":[("Et le app chez nous","Et le hub chez nous"),("C'est un peu le routeur au-dessus ici. C'est un peu le routeur au-dessus ici.","C'est le routeur au-dessus ici."),("poste par","passe par"),("Admettant que","Admettons que"),("ce qu'on appelle bottleneck","ce qu'on appelle un bottleneck"),("hostés","hébergés"),(" internet"," Internet")]})
FIX["control_connections"]=[("quand je tape chaud, vous pourriez quand même voir.","quand je tape show control connections, vous pouvez voir."),("vBondes","vBond"),("c'est hop.","c'est up."),("c'est quoi le Control Connections","c'est quoi les Control Connections"),("est manager à travers","est managé à travers")]
