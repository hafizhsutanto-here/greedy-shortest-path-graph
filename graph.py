class EdgeNode:
    """Node edge: satu sisi dari sebuah vertex menuju vertex tujuan."""
    def __init__(self, tujuan, bobot):
        self.tujuan = tujuan      
        self.bobot = bobot        
        self.next = None          


class VertexNode:
    """Node vertex: menyimpan nama daerah dan linked list edge-nya."""
    def __init__(self, nama):
        self.nama = nama
        self.edge_head = None     
        self.next = None          


class GraphLinkedList:
    def __init__(self):
        self.head = None          
        self._jumlah = 0

    # ---------- VERTEX ----------
    def cek_vertex(self, nama):
        """Return True jika vertex ada."""
        return self._cari_vertex(nama) is not None

    def _cari_vertex(self, nama):
        cur = self.head
        while cur is not None:
            if cur.nama.lower() == nama.lower():
                return cur
            cur = cur.next
        return None

    def tambah_vertex(self, nama):
        """Tambah vertex baru. Return True jika berhasil, False jika kosong/sudah ada."""
        nama = nama.strip()
        if not nama or self.cek_vertex(nama):
            return False
        baru = VertexNode(nama)
        if self.head is None:
            self.head = baru
        else:
            cur = self.head
            while cur.next is not None:
                cur = cur.next
            cur.next = baru
        self._jumlah += 1
        return True

    def ambil_semua_vertex(self):
        """Return list nama semua vertex."""
        hasil = []
        cur = self.head
        while cur is not None:
            hasil.append(cur.nama)
            cur = cur.next
        return hasil

    def jumlah_vertex(self):
        return self._jumlah

    # ---------- EDGE ----------
    def tambah_edge(self, asal, tujuan, bobot):
        """Tambah edge dua arah asal <-> tujuan. Return True jika berhasil."""
        v_asal = self._cari_vertex(asal)
        v_tujuan = self._cari_vertex(tujuan)
        if v_asal is None or v_tujuan is None:
            return False
        if v_asal is v_tujuan or bobot <= 0:
            return False
        self._sambung_edge(v_asal, v_tujuan.nama, bobot)
        self._sambung_edge(v_tujuan, v_asal.nama, bobot)
        return True

    def _sambung_edge(self, vertex, tujuan, bobot):
        # kalau edge sudah ada, perbarui bobotnya
        cur = vertex.edge_head
        while cur is not None:
            if cur.tujuan.lower() == tujuan.lower():
                cur.bobot = bobot
                return
            cur = cur.next
        baru = EdgeNode(tujuan, bobot)
        baru.next = vertex.edge_head   
        vertex.edge_head = baru

    def ambil_tetangga(self, nama):
        """Return list of (nama_tetangga, bobot) dari sebuah vertex."""
        v = self._cari_vertex(nama)
        hasil = []
        if v is None:
            return hasil
        cur = v.edge_head
        while cur is not None:
            hasil.append((cur.tujuan, cur.bobot))
            cur = cur.next
        return hasil



