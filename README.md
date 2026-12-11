# Implementasi Algoritma Greedy Shortest Path pada Graph Berbasis Linked List

Program Command Line Interface (CLI) berbahasa Python untuk merepresentasikan graph berbobot menggunakan struktur data **Linked List** dan menentukan rute terpendek antar daerah menggunakan algoritma **Greedy Shortest Path**.

## Fitur Utama
- Representasi Graph menggunakan struktur data Linked List (`VertexNode` & `EdgeNode`)
- Input dinamis nama daerah (vertex), jalur penghubung (edge), dan bobot jarak
- Validasi minimal 5 vertex sebelum pencarian rute
- Pencarian rute terpendek dari vertex asal ke tujuan dengan algoritma Greedy Shortest Path
- Output CLI menampilkan rute yang dilalui, jarak antar vertex, dan total jarak tempuh

## Struktur File
- `graph.py` — ADT Graph berbasis Linked List (`EdgeNode`, `VertexNode`, `GraphLinkedList`)
- `greedy.py` — Implementasi algoritma `greedy_shortest_path`, tampilan graph, dan format output rute
- `main.py` — Program utama CLI, validasi input dinamis, dan data contoh pengujian

## Cara Menjalankan
```bash
git clone https://github.com/hafizhsutanto-here/greedy-shortest-path-graph.git
cd greedy-shortest-path-graph
python main.py
```

## Anggota Kelompok
- **Muhammad Hafizh Basita Sutanto** — `108102500022`
- **Mochamad Ariq Shabri Sarono** — `108102500015`
- **Raffata Arkan Fitrasya** — `108102500012`
