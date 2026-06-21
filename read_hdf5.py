#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 21 20:31:26 2026

@author: emma
"""

import h5py
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Configura la ruta del archivo .h5 que quieras comprobar
h5_file_path = Path('/Users/emma/Downloads/out_h5/ALUMINIUM_load_0_temp_26_pre.h5')

if not h5_file_path.exists():
    print(f"Error: El archivo no existe en la ruta especificada:\n{h5_file_path}")
else:
    with h5py.File(h5_file_path, 'r') as h5file:
        print("=== hdf5 FILE STRUCTURE ===")
        def print_attrs(name, obj):
            if isinstance(obj, h5py.Dataset):
                print(f" Dataset: {name} | Shape: {obj.shape} | dtype: {obj.dtype}")
        h5file.visititems(print_attrs)
        
        # 1. Leer nombres de los caminos grabados en este experimento
        # HDF5 guarda texto como bytes, los decodificamos a string
        caminos_grabados = [name.decode('utf-8') for name in h5file["CORDMS/CORDMS_N"][:]]
        print(f"\nNUmber of paths: {len(caminos_grabados)}")
        print(f"1st Path found in the matrix: {caminos_grabados[0]}")
        
        # 2. Extraer las matrices completas [Caminos x Muestras]
        matriz_t = h5file["CORDMS/CORDMS_T"][:]
        matriz_tx = h5file["CORDMS/CORDMS_TX"][:]
        matriz_rx = h5file["CORDMS/CORDMS_RX"][:]
        
        print("\n=== MATRIX DIMENSIONS ===")
        print(f"Time matrix (T):  {matriz_t.shape}  -> [Caminos x Muestras]")
        print(f"MInterrogation matrix (Tx): {matriz_tx.shape}")
        print(f"Receiver matrix (Rx): {matriz_rx.shape}")
        
        # 3. Seleccionar el primer camino para graficar (Índice 0)
        idx_camino = 0
        nombre_del_camino = caminos_grabados[idx_camino]
        
        t_camino = matriz_t[idx_camino, :]
        tx_camino = matriz_tx[idx_camino, :]
        rx_camino = matriz_rx[idx_camino, :]
        
        # 4. Leer las unidades asignadas para los ejes
        unidades_db = {k.decode('utf-8'): v.decode('utf-8') for k, v in h5file["CORDMS/CORDMS_UNI"][:]}
        u_t = unidades_db.get("TIME", "s")
        u_tx = unidades_db.get("TX", "V")
        u_rx = unidades_db.get("RX", "V")

        # ==========================================
        # GRAFICACIÓN: T frente a Tx y Rx
        # ==========================================
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
        
        # Gráfica de la Señal Emitida (Tx Monitor)
        ax1.plot(t_camino, tx_camino, color='crimson', label=f'Tx ({nombre_del_camino})', alpha=0.8)
        ax1.set_ylabel(f"Interrogator Tx ({u_tx})")
        ax1.grid(True, linestyle='--', alpha=0.6)
        ax1.legend(loc='upper right')
        ax1.set_title(f"Verification .h5 file - Piezo Path: {nombre_del_camino}")
        
        # Gráfica de la Señal Recibida (Rx)
        ax2.plot(t_camino, rx_camino, color='navy', label=f'Rx ({nombre_del_camino})', alpha=0.8)
        ax2.set_xlabel(f"Time ({u_t})")
        ax2.set_ylabel(f"Receiver Rx ({u_rx})")
        ax2.grid(True, linestyle='--', alpha=0.6)
        ax2.legend(loc='upper right')
        
        plt.tight_layout()
        print(f"\n[+] Mostrando gráfica del camino '{nombre_del_camino}' para validación visual...")
        plt.show()