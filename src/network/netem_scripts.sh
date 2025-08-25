#!/bin/bash
# Script simples para simular condições de rede (latência, perda de pacotes etc.)
# Uso: ./netem_scripts.sh add|del

IFACE="s1-eth1"   # ajuste para a interface certa

case "$1" in
  add)
    echo "Adicionando atraso de 100ms e perda de 2% no link $IFACE"
    sudo tc qdisc add dev $IFACE root netem delay 100ms loss 2%
    ;;
  del)
    echo "Removendo regras de netem no link $IFACE"
    sudo tc qdisc del dev $IFACE root
    ;;
  *)
    echo "Uso: $0 {add|del}"
    ;;
esac
