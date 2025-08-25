#!/usr/bin/python

from mininet.net import Mininet
from mininet.node import Controller, OVSSwitch
from mininet.cli import CLI
from mininet.link import TCLink

def topology():
    net = Mininet(controller=Controller, link=TCLink, switch=OVSSwitch)

    print("*** Criando nós")
    c0 = net.addController('c0')
    h1 = net.addHost('h1', ip='10.0.0.1/24')
    h2 = net.addHost('h2', ip='10.0.0.2/24')
    h3 = net.addHost('h3', ip='10.0.0.3/24')
    gateway = net.addHost('gw', ip='10.0.0.254/24')
    s1 = net.addSwitch('s1')

    print("*** Criando links")
    net.addLink(h1, s1)
    net.addLink(h2, s1)
    net.addLink(h3, s1)
    net.addLink(gateway, s1)

    print("*** Iniciando rede")
    net.build()
    c0.start()
    s1.start([c0])

    print("*** Rede pronta. Use pingall para testar.")
    CLI(net)
    net.stop()

if __name__ == '__main__':
    topology()
