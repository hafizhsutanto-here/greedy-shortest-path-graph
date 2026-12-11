"""
main.py - Program utama Pencarian Rute Terpendek (Greedy) berbasis Graph Linked List.

Menggabungkan:
  - graph.py  
  - greedy.py
"""

from graph import GraphLinkedList
from greedy import greedy_shortest_path, tampilkan_graph, cetak_hasil_rute


# ---------- FUNGSI BANTU INPUT ----------
def input_teks(prompt):
    """Meminta input teks yang tidak boleh kosong."""
    while True:
        teks = input(prompt).strip()
        if teks:
            return teks
        print("  Input tidak boleh kosong, coba lagi.")


def input_bobot(prompt):
    """Meminta input bobot berupa angka lebih dari 0."""
    while True:
        teks = input(prompt).strip().replace(",", ".")
        try:
            bobot = float(teks)
        except ValueError:
            print("  Bobot harus berupa angka, coba lagi.")
            continue
        if bobot <= 0:
            print("  Bobot harus lebih dari 0, coba lagi.")
            continue
        return bobot


def tampilkan_daftar_vertex(graph):
    """Menampilkan daftar vertex singkat sebagai panduan input."""
    daftar = graph.ambil_semua_vertex()
    if daftar:
        print(f"  Vertex tersedia: {', '.join(daftar)}")


# ---------- AKSI MENU ----------
def menu_tambah_vertex(graph):
    print("\n--- TAMBAH VERTEX ---")
    nama = input_teks("Nama daerah/vertex: ")
    if graph.tambah_vertex(nama):
        print(f"Vertex '{nama}' berhasil ditambahkan.")
    else:
        print(f"Gagal: vertex '{nama}' sudah ada.")


def menu_tambah_edge(graph):
    print("\n--- TAMBAH EDGE (DUA ARAH) ---")
    if graph.jumlah_vertex() < 2:
        print("Minimal harus ada 2 vertex sebelum menambah edge.")
        return
    tampilkan_daftar_vertex(graph)
    asal = input_teks("Vertex asal  : ")
    tujuan = input_teks("Vertex tujuan: ")

    # Cek dulu agar pesan error lebih jelas
    if not graph.cek_vertex(asal):
        print(f"Gagal: vertex '{asal}' tidak ditemukan.")
        return
    if not graph.cek_vertex(tujuan):
        print(f"Gagal: vertex '{tujuan}' tidak ditemukan.")
        return
    if asal.lower() == tujuan.lower():
        print("Gagal: vertex asal dan tujuan tidak boleh sama.")
        return

    bobot = input_bobot("Bobot/jarak  : ")
    if graph.tambah_edge(asal, tujuan, bobot):
        print(f"Edge {asal} <-> {tujuan} (bobot {bobot:g}) berhasil ditambahkan.")
    else:
        print("Gagal menambahkan edge.")


def menu_cek_vertex(graph):
    print("\n--- CEK VERTEX & TETANGGA ---")
    nama = input_teks("Nama vertex: ")
    if not graph.cek_vertex(nama):
        print(f"Vertex '{nama}' tidak ditemukan.")
        return
    tetangga = graph.ambil_tetangga(nama)
    print(f"Vertex '{nama}' ditemukan.")
    if tetangga:
        for t, b in tetangga:
            print(f"  - {t} (bobot: {b:g})")
    else:
        print("  (belum memiliki tetangga)")


def menu_cari_rute(graph):
    print("\n--- CARI RUTE TERPENDEK (GREEDY) ---")
    if graph.jumlah_vertex() < 5:
        print(f"Minimal harus ada 5 vertex sebelum mencari rute (saat ini: {graph.jumlah_vertex()}).")
        return
    tampilkan_daftar_vertex(graph)
    asal = input_teks("Vertex asal  : ")
    tujuan = input_teks("Vertex tujuan: ")
    hasil = greedy_shortest_path(graph, asal, tujuan)
    cetak_hasil_rute(hasil)


def muat_data_contoh(graph):
    """Mengisi graph dengan data contoh untuk keperluan demo/pengujian."""
    daerah = ["Bandung", "Cimahi", "Lembang", "Soreang", "Sumedang", "Garut"]
    jalan = [
        ("Bandung", "Cimahi", 12),
        ("Bandung", "Lembang", 16),
        ("Bandung", "Soreang", 20),
        ("Bandung", "Sumedang", 45),
        ("Cimahi", "Lembang", 18),
        ("Lembang", "Sumedang", 25),
        ("Soreang", "Garut", 55),
        ("Sumedang", "Garut", 60),
        ("Bandung", "Garut", 64),
    ]
    tambah_v = sum(graph.tambah_vertex(d) for d in daerah)
    tambah_e = sum(graph.tambah_edge(a, t, b) for a, t, b in jalan)
    print(f"\nData contoh dimuat: {tambah_v} vertex baru, {tambah_e} edge.")


# ---------- MENU UTAMA ----------
def tampilkan_menu():
    print("\n" + "=" * 45)
    print("   PENCARIAN RUTE TERPENDEK - ALGORITMA GREEDY")
    print("=" * 45)
    print("1. Tambah Vertex (Daerah)")
    print("2. Tambah Edge (Jalan)")
    print("3. Tampilkan Graph")
    print("4. Cek Vertex & Tetangganya")
    print("5. Cari Rute Terpendek (Greedy)")
    print("6. Muat Data Contoh")
    print("0. Keluar")


def main():
    graph = GraphLinkedList()
    aksi = {
        "1": menu_tambah_vertex,
        "2": menu_tambah_edge,
        "3": tampilkan_graph,
        "4": menu_cek_vertex,
        "5": menu_cari_rute,
        "6": muat_data_contoh,
    }

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih, program selesai.")
            break
        if pilihan in aksi:
            aksi[pilihan](graph)
        else:
            print("Pilihan tidak valid, masukkan angka 0-6.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")
