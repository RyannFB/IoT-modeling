#!/usr/bin/env python3
from mininet.topo import Topo
from mininet.net import Mininet
from mininet.link import TCLink
from mininet.node import OVSBridge
from mininet.cli import CLI
from mininet.log import setLogLevel

class IoTTopo(Topo):
    def build(self):
        # Gateways
        gateway = self.addSwitch('s1', cls=OVSBridge)

        # Dispositivos IoT
        devA = self.addHost('devA', ip='10.0.0.1/24')
        devB = self.addHost('devB', ip='10.0.0.2/24')
        devC = self.addHost('devC', ip='10.0.0.3/24')

        # Controlador/Nuvem
        cloud = self.addHost('cloud', ip='10.0.0.100/24')

        # Conexões com controle de latência/banda
        self.addLink(devA, gateway, cls=TCLink, delay='10ms', bw=1)
        self.addLink(devB, gateway, cls=TCLink, delay='20ms', bw=0.5)
        self.addLink(devC, gateway, cls=TCLink, delay='50ms', bw=0.2)
        self.addLink(gateway, cloud, cls=TCLink, delay='5ms', bw=10)

def run():
    topo = IoTTopo()
    net = Mininet(topo=topo, link=TCLink, controller=None)  # 🚀 sem controlador
    net.start()
    print("*** Rede iniciada. Use pingall para testar conectividade.")
    CLI(net)   # entra no prompt interativo do Mininet
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    run()
