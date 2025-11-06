#!/usr/bin/env python3
"""
Script para monitorear recursos del sistema
Mide: RAM, CPU, Almacenamiento y Hilos de procesamiento
"""

import psutil
import platform
from datetime import datetime


def obtener_tamaño(bytes, sufijo="B"):
    """
    Convierte bytes a formato legible (KB, MB, GB, etc.)
    """
    factor = 1024
    for unidad in ["", "K", "M", "G", "T", "P"]:
        if bytes < factor:
            return f"{bytes:.2f}{unidad}{sufijo}"
        bytes /= factor


def info_sistema():
    """Información general del sistema"""
    print("=" * 60)
    print("INFORMACIÓN DEL SISTEMA")
    print("=" * 60)
    uname = platform.uname()
    print(f"Sistema Operativo: {uname.system}")
    print(f"Nombre del Nodo: {uname.node}")
    print(f"Versión: {uname.release}")
    print(f"Máquina: {uname.machine}")
    print(f"Procesador: {uname.processor}")
    print(f"Fecha y Hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()


def info_cpu():
    """Información de CPU y núcleos de procesamiento"""
    print("=" * 60)
    print("INFORMACIÓN DE CPU E HILOS DE PROCESAMIENTO")
    print("=" * 60)

    # Número de núcleos
    nucleos_fisicos = psutil.cpu_count(logical=False)
    nucleos_logicos = psutil.cpu_count(logical=True)

    print(f"Núcleos Físicos: {nucleos_fisicos}")
    print(f"Núcleos Lógicos (Hilos): {nucleos_logicos}")

    # Frecuencia de CPU
    freq_cpu = psutil.cpu_freq()
    if freq_cpu:
        print(f"Frecuencia Máxima: {freq_cpu.max:.2f} MHz")
        print(f"Frecuencia Mínima: {freq_cpu.min:.2f} MHz")
        print(f"Frecuencia Actual: {freq_cpu.current:.2f} MHz")

    # Uso de CPU
    print(f"\nUso Total de CPU: {psutil.cpu_percent(interval=1)}%")

    # Uso por núcleo
    print("\nUso de CPU por Núcleo:")
    for i, porcentaje in enumerate(psutil.cpu_percent(percpu=True, interval=1)):
        print(f"  Núcleo {i}: {porcentaje}%")
    print()


def info_memoria():
    """Información de memoria RAM"""
    print("=" * 60)
    print("INFORMACIÓN DE MEMORIA RAM")
    print("=" * 60)

    memoria = psutil.virtual_memory()

    print(f"Total: {obtener_tamaño(memoria.total)}")
    print(f"Disponible: {obtener_tamaño(memoria.available)}")
    print(f"Usado: {obtener_tamaño(memoria.used)}")
    print(f"Porcentaje Usado: {memoria.percent}%")

    # Memoria Swap
    swap = psutil.swap_memory()
    print(f"\nMemoria SWAP:")
    print(f"  Total: {obtener_tamaño(swap.total)}")
    print(f"  Usado: {obtener_tamaño(swap.used)}")
    print(f"  Libre: {obtener_tamaño(swap.free)}")
    print(f"  Porcentaje: {swap.percent}%")
    print()


def info_almacenamiento():
    """Información de almacenamiento en disco"""
    print("=" * 60)
    print("INFORMACIÓN DE ALMACENAMIENTO")
    print("=" * 60)

    particiones = psutil.disk_partitions()

    for particion in particiones:
        print(f"Dispositivo: {particion.device}")
        print(f"  Punto de Montaje: {particion.mountpoint}")
        print(f"  Sistema de Archivos: {particion.fstype}")

        try:
            uso = psutil.disk_usage(particion.mountpoint)
            print(f"  Tamaño Total: {obtener_tamaño(uso.total)}")
            print(f"  Usado: {obtener_tamaño(uso.used)}")
            print(f"  Libre: {obtener_tamaño(uso.free)}")
            print(f"  Porcentaje Usado: {uso.percent}%")
        except PermissionError:
            print("  Sin permisos para acceder a esta partición")
        print()

    # I/O de disco
    io_disco = psutil.disk_io_counters()
    if io_disco:
        print("Estadísticas de I/O del Disco:")
        print(f"  Total Leído: {obtener_tamaño(io_disco.read_bytes)}")
        print(f"  Total Escrito: {obtener_tamaño(io_disco.write_bytes)}")
    print()


def info_red():
    """Información adicional de red (opcional)"""
    print("=" * 60)
    print("INFORMACIÓN DE RED")
    print("=" * 60)

    io_red = psutil.net_io_counters()
    print(f"Bytes Enviados: {obtener_tamaño(io_red.bytes_sent)}")
    print(f"Bytes Recibidos: {obtener_tamaño(io_red.bytes_recv)}")
    print()


def main():
    """Función principal que ejecuta todas las mediciones"""
    info_sistema()
    info_cpu()
    info_memoria()
    info_almacenamiento()
    info_red()

    print("=" * 60)
    print("MONITOREO COMPLETADO")
    print("=" * 60)


if __name__ == "__main__":
    main()
