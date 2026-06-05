# Impor modul turtle dan buat objek 'tt'
import turtle
tt = turtle.Turtle()

# Pengaturan awal
# curve as 10(relative)
tt.screen.bgcolor('black')  # Perbaikan: bgcolor() ada di layar/screen, bukan di objek turtle
tt.pensize(2)
tt.speed(10)

# Iterasi enam kali
for i in range(6):
    # Daftar warna
    for color in ('red', 'magenta', 'blue',
                  'cyan', 'green', 'white',
                  'yellow'):
        tt.color(color)
        # Gambar lingkaran ukuran 100
        tt.circle(100)
        # Geser 10 piksel ke kiri
        tt.left(10)

# Sembunyikan kursor turtle
tt.hideturtle()

# Agar jendela tidak langsung tertutup
turtle.done()