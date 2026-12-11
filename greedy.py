def _cari_nama_kanonik(graph, nama):
    """Mengembalikan nama vertex asli yang tersimpan di graph (case-insensitive)."""
    target = nama.strip().lower()
    for v in graph.ambil_semua_vertex():
        if v.lower() == target:
            return v
    return None


def greedy_shortest_path(graph, asal, tujuan):
    """
    Mencari rute dari vertex asal ke tujuan menggunakan algoritma Greedy Shortest Path.
    Pada setiap vertex, memilih tetangga yang belum dikunjungi dengan bobot edge terkecil.
    """
    asal_kanonik = _cari_nama_kanonik(graph, asal)
    tujuan_kanonik = _cari_nama_kanonik(graph, tujuan)

    if asal_kanonik is None:
        return {
            "ditemukan": False,
            "pesan": f"Vertex asal '{asal}' tidak ditemukan dalam graph.",
            "rute": [],
            "detail": [],
            "total_jarak": 0,
        }

    if tujuan_kanonik is None:
        return {
            "ditemukan": False,
            "pesan": f"Vertex tujuan '{tujuan}' tidak ditemukan dalam graph.",
            "rute": [],
            "detail": [],
            "total_jarak": 0,
        }

    if asal_kanonik == tujuan_kanonik:
        return {
            "ditemukan": True,
            "pesan": "Vertex asal dan tujuan sama.",
            "rute": [asal_kanonik],
            "detail": [],
            "total_jarak": 0,
        }

    sekarang = asal_kanonik
    visited = {sekarang.lower()}
    rute = [sekarang]
    detail = []
    total_jarak = 0

    while sekarang.lower() != tujuan_kanonik.lower():
        tetangga = graph.ambil_tetangga(sekarang)
        kandidat = [
            (nama, bobot)
            for nama, bobot in tetangga
            if nama.lower() not in visited
        ]

        if not kandidat:
            return {
                "ditemukan": False,
                "pesan": f"Jalan buntu di '{sekarang}'. Tidak ada jalur lanjutan menuju '{tujuan_kanonik}'.",
                "rute": rute,
                "detail": detail,
                "total_jarak": total_jarak,
            }

        berikutnya, bobot_min = min(kandidat, key=lambda item: item[1])
        visited.add(berikutnya.lower())
        rute.append(berikutnya)
        detail.append((sekarang, berikutnya, bobot_min))
        total_jarak += bobot_min
        sekarang = berikutnya

    return {
        "ditemukan": True,
        "pesan": "Rute berhasil ditemukan.",
        "rute": rute,
        "detail": detail,
        "total_jarak": total_jarak,
    }


def tampilkan_graph(graph):
    """Menampilkan daftar seluruh vertex beserta koneksi tetangga dan bobotnya."""
    daftar_vertex = graph.ambil_semua_vertex()
    if not daftar_vertex:
        print("\nGraph masih kosong.")
        return

    print(f"\n=== STRUKTUR GRAPH (Total Vertex: {graph.jumlah_vertex()}) ===")
    for vertex in daftar_vertex:
        tetangga = graph.ambil_tetangga(vertex)
        if tetangga:
            isi = ", ".join(f"{tujuan} (bobot: {bobot:g})" for tujuan, bobot in tetangga)
        else:
            isi = "(belum ada edge)"
        print(f"  {vertex} -> {isi}")


def cetak_hasil_rute(hasil):
    """Menampilkan hasil pencarian rute terpendek ke Command Line Interface."""
    print("\n=== HASIL PENCARIAN RUTE TERPENDEK (GREEDY) ===")
    if not hasil["ditemukan"]:
        print(f"Status : Gagal - {hasil['pesan']}")
        if len(hasil["rute"]) > 1:
            print(f"Jejak  : {' -> '.join(hasil['rute'])}")
        return

    print(f"Rute Terpendek : {' -> '.join(hasil['rute'])}")
    print("Jarak Antar Vertex:")
    if not hasil["detail"]:
        print("  - Tidak ada perpindahan (asal dan tujuan sama)")
    else:
        for dari, ke, bobot in hasil["detail"]:
            print(f"  - {dari} -> {ke} : {bobot:g}")
    print(f"Total Jarak    : {hasil['total_jarak']:g}")
