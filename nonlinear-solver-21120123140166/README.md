# 🔢 Penyelesaian Sistem Nonlinear 2 Variabel

### 👤 Identitas
- **Nama**  : Maulana Yusuf Muhammad
- **NIM**   : 21120123140166
- **Kelas** : Metode Numerik D

---

### 📖 Deskripsi
Program ini menyelesaikan sistem persamaan nonlinear dua variabel:

\[
\begin{cases}
f_1(x,y) = x^2 + xy - 10 = 0 \\
f_2(x,y) = y + 3xy^2 - 57 = 0
\end{cases}
\]

Metode yang digunakan:
1. Iterasi Titik Tetap (Jacobi)
2. Iterasi Titik Tetap (Gauss-Seidel)
3. Newton-Raphson
4. Secant (Broyden)

---

### ⚙️ Cara Menjalankan
1. Pastikan sudah menginstal library berikut:
   ```bash
   pip install numpy pandas matplotlib
   ```
2. Jalankan program:
   ```bash
   python main.py
   ```

Program akan menampilkan tabel iterasi dan menyimpan grafik konvergensi ke folder:
```
images/
 ├─ konvergensi_it_jacobi.png
 ├─ konvergensi_it_seidel.png
 ├─ konvergensi_newton_raphson.png
 └─ konvergensi_broyden.png
```

---

### 🧮 Hasil Akhir
Metode Newton-Raphson dan Broyden konvergen ke:
\[
(x, y) = (2, 3)
\]

Metode Iterasi Titik Tetap (Jacobi & Seidel) divergen.

---

### 📊 Catatan
- Nilai awal: (x0, y0) = (1.5, 3.5)
- Toleransi galat: 10^-6
- Maksimum iterasi: 50
- Semua teks dan grafik dalam Bahasa Indonesia
