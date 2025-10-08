# =====================================================
# Program: Penyelesaian Sistem Nonlinear 2 Variabel
# Metode: Iterasi Titik Tetap (Jacobi & Seidel),
#         Newton-Raphson, dan Secant (Broyden)
# Nama  : Maulana Yusuf Muhammad
# NIM   : 21120123140166
# Kelas : Metode Numerik D
# =====================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# Buat folder images otomatis
os.makedirs("images", exist_ok=True)

def f(vec):
    x, y = vec
    return np.array([x**2 + x*y - 10, y + 3*x*y**2 - 57], dtype=float)

def g1B(x, y):
    return (57 - y) / (3 * y**2)

def g2A(x, y):
    return (10 - x**2) / x

def jacobian(vec):
    x, y = vec
    return np.array([[2*x + y, x], [3*y**2, 1 + 6*x*y]], dtype=float)

def it_jacobi(x0, y0, eps=1e-6, maxit=50):
    hasil = []
    for k in range(maxit):
        x1 = g1B(x0, y0)
        y1 = g2A(x0, y0)
        F = f([x1, y1])
        galat = np.linalg.norm(F, 2)
        hasil.append([k, x0, y0, x1, y1, galat])
        if galat < eps: break
        x0, y0 = x1, y1
    return pd.DataFrame(hasil, columns=["Iterasi","x_k","y_k","x_{k+1}","y_{k+1}","Galat"])

def it_seidel(x0, y0, eps=1e-6, maxit=50):
    hasil = []
    for k in range(maxit):
        x1 = g1B(x0, y0)
        y1 = g2A(x1, y0)
        F = f([x1, y1])
        galat = np.linalg.norm(F, 2)
        hasil.append([k, x0, y0, x1, y1, galat])
        if galat < eps: break
        x0, y0 = x1, y1
    return pd.DataFrame(hasil, columns=["Iterasi","x_k","y_k","x_{k+1}","y_{k+1}","Galat"])

def newton(vec0, eps=1e-6, maxit=50):
    hasil = []
    x = np.array(vec0, dtype=float)
    for k in range(maxit):
        F = f(x)
        J = jacobian(x)
        delta = np.linalg.solve(J, -F)
        x_new = x + delta
        galat = np.linalg.norm(F, 2)
        hasil.append([k, x[0], x[1], x_new[0], x_new[1], galat])
        if np.linalg.norm(delta, 2) < eps: break
        x = x_new
    return pd.DataFrame(hasil, columns=["Iterasi","x_k","y_k","x_{k+1}","y_{k+1}","Galat"])

def broyden(vec0, eps=1e-6, maxit=50):
    hasil = []
    x = np.array(vec0, dtype=float)
    B = jacobian(x)
    for k in range(maxit):
        F = f(x)
        delta = np.linalg.solve(B, -F)
        x_new = x + delta
        F_new = f(x_new)
        s = x_new - x
        y = F_new - F
        B = B + np.outer((y - B @ s), s) / (s @ s)
        galat = np.linalg.norm(F, 2)
        hasil.append([k, x[0], x[1], x_new[0], x_new[1], galat])
        if galat < eps: break
        x = x_new
    return pd.DataFrame(hasil, columns=["Iterasi","x_k","y_k","x_{k+1}","y_{k+1}","Galat"])

def plot_konvergensi(df, nama):
    plt.figure()
    plt.plot(df["Iterasi"], df["Galat"], marker="o")
    plt.yscale("log")
    plt.xlabel("Iterasi ke-n")
    plt.ylabel("Nilai Galat ||F(x,y)||₂")
    plt.title(f"Grafik Konvergensi Metode {nama}")
    plt.grid(True)
    plt.savefig(f"images/konvergensi_{nama.lower().replace(' ','_')}.png", dpi=300, bbox_inches="tight")
    plt.close()

if __name__ == "__main__":
    print("==========================================")
    print("   Penyelesaian Sistem Nonlinear 2 Variabel")
    print("   Maulana Yusuf Muhammad | 21120123140166")
    print("   Kelas: Metode Numerik D")
    print("==========================================\n")

    x0, y0 = 1.5, 3.5
    metode = [("IT Jacobi", it_jacobi(x0, y0)),
              ("IT Seidel", it_seidel(x0, y0)),
              ("Newton-Raphson", newton([x0, y0])),
              ("Broyden", broyden([x0, y0]))]

    for nama, df in metode:
        print(f"\n=== {nama} ===")
        print(df)
        plot_konvergensi(df, nama)

    sol_newton = newton([x0, y0]).iloc[-1][["x_{k+1}", "y_{k+1}"]]
    sol_broyden = broyden([x0, y0]).iloc[-1][["x_{k+1}", "y_{k+1}"]]

    print("\n------------------------------------------")
    print(f"Hasil Newton-Raphson: x = {sol_newton[0]:.6f}, y = {sol_newton[1]:.6f}")
    print(f"Hasil Broyden       : x = {sol_broyden[0]:.6f}, y = {sol_broyden[1]:.6f}")
    print("------------------------------------------")
    print("\nKesimpulan:")
    print("Metode Newton-Raphson dan Broyden konvergen ke titik (x,y) = (2,3).")
    print("Metode Iterasi Titik Tetap (Jacobi & Seidel) tidak konvergen.")
    print("Semua grafik konvergensi disimpan di folder 'images/'.")
