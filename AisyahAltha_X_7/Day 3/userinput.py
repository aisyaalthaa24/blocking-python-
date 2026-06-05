# Python program to user input pattern
# using Turtle Programming
import turtle  # Outside_In
import time
import random

print("This program draws shapes based on the number you enter in a uniform pattern.")

# Ambil input dari pengguna
num_str = input("Enter the side number of the shape you want to draw: ")

# Cek apakah yang dimasukkan adalah angka
if num_str.isdigit():
    sisi = int(num_str)  # ubah jadi bilangan bulat

    # Rumus sudut untuk poligon beraturan
    sudut = 180 - 180 * (sisi - 2) / sisi

    # Buat alat gambar turtle
    t = turtle.Turtle()
    t.speed(2)  # kecepatan gambar

    # Persiapan posisi awal
    t.penup()       # angkat pena (benar: penup(), bukan up())
    t.goto(-80, 0)  # geser ke kiri biar gambar di tengah
    t.pendown()     # turunkan pena untuk mulai gambar

    # Gambar bentuk sesuai jumlah sisi
    for i in range(sisi):
        t.forward(120)  # panjang garis
        t.left(sudut)    # belok sesuai hitungan sudut

    # Biarkan jendela tetap terbuka sampai kamu tutup
    turtle.done()

else:
    # Kalau yang dimasukkan bukan angka
    print("⚠️ Masukkan hanya angka saja, contoh: 3, 4, 5, dst.")