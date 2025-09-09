#!/usr/bin/python
from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.cli import CLI
from mininet.log import setLogLevel, info

def spineLeafNet(N=6):
    # Verificar que N sea un número par mayor que 3
    if N < 4:
        info("Error: N should be greater than 3 and even.\n")
        return False
    elif N % 2 == 1:
        info("Error: N should be even and greater than 3.\n")
        return False

    # Crear la red Mininet
    net = Mininet(controller=RemoteController, switch=OVSSwitch)

    # Crear el controlador remoto
    c1 = net.addController('c1', controller=RemoteController, ip="192.168.56.102", port=6653)

    # Crear switches
    switchArray = []
    for i in range(N):
        switchArray.append(net.addSwitch(f's{i+1}', protocols="OpenFlow13"))

    # Crear hosts
    hostArray = []
    for i in range(N):
        hostArray.append(net.addHost(f'h{i+1}'))

    # Conectar switches spine (0, N/2) con switches leaf (N/2, N)
    for i in range(N // 2):
        for j in range(N // 2, N):
            net.addLink(switchArray[i], switchArray[j])

    # Conectar switches leaf (N/2+1, N) a los hosts
    j = 0
    for i in range(N // 2, N):
        net.addLink(switchArray[i], hostArray[j])
        j += 1
        net.addLink(switchArray[i], hostArray[j])
        j += 1

    # Construir la red
    net.build()

    # Iniciar el controlador y los switches
    c1.start()
    for switch in switchArray:
        switch.start([c1])

    # Iniciar la red
    net.start()

    # Abrir la CLI de Mininet
    CLI(net)

    # Detener la red
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    spineLeafNet()
