from datetime import date


class Buku:
    def __init__(self, judul: str, penulis: str, kode_buku: str, stok: int, lokasi_rak: str):
        self.judul = judul                  # public
        self.penulis = penulis              # public
        self.kode_buku = kode_buku          # public
        self._stok = stok                   # protected
        self.__lokasi_rak = lokasi_rak      # private

    # Getter dan Setter untuk __lokasi_rak (private)
    def get_lokasi_rak(self) -> str:
        return self.__lokasi_rak

    def set_lokasi_rak(self, rak_baru: str):
        if not rak_baru:
            raise ValueError("Lokasi rak tidak boleh kosong.")
        self.__lokasi_rak = rak_baru

    def get_stok(self) -> int:
        return self._stok

    # Method tambah_stok dan kurangi_stok
    def tambah_stok(self, jumlah: int):
        if jumlah <= 0:
            raise ValueError("Jumlah penambahan stok harus lebih dari 0.")
        self._stok += jumlah

    def kurangi_stok(self, jumlah: int):
        if jumlah <= 0:
            raise ValueError("Jumlah pengurangan stok harus lebih dari 0.")
        if jumlah > self._stok:
            raise ValueError(f"Stok buku '{self.judul}' tidak mencukupi.")
        self._stok -= jumlah


class Peminjaman:
    def __init__(self, kode_buku: str, tanggal_pinjam: str, tanggal_kembali: str = "-", status: str = "Dipinjam"):
        self.kode_buku = kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
        self.status = status

    def info_peminjaman(self) -> str:
        return (
            f"Kode Buku: {self.kode_buku} | Tgl Pinjam: {self.tanggal_pinjam} | "
            f"Tgl Kembali: {self.tanggal_kembali} | Status: {self.status}"
        )


class Anggota:
    def __init__(self, id_anggota: str, nama: str, maks_pinjam: int = 3, status_aktif: bool = True):
        self.id_anggota = id_anggota        # public
        self.nama = nama                    # public
        self._maks_pinjam = maks_pinjam     # protected
        self.__status_aktif = status_aktif  # private

        self.daftar_peminjaman: list[Peminjaman] = []  # aggregation

    # Getter dan Setter untuk __status_aktif (private)
    def get_status(self) -> bool:
        return self.__status_aktif

    def set_status(self, aktif: bool):
        self.__status_aktif = bool(aktif)

    def get_maks_pinjam(self) -> int:
        return self._maks_pinjam

    # Relasi association: Anggota & Buku berinteraksi lewat objek Peminjaman
    def pinjam_buku(self, buku: Buku, tanggal_pinjam: str):
        if not self.__status_aktif:
            print(f"[GAGAL] Anggota {self.nama} tidak aktif.")
            return

        aktif_dipinjam = sum(1 for p in self.daftar_peminjaman if p.status == "Dipinjam")
        if aktif_dipinjam >= self._maks_pinjam:
            print(f"[GAGAL] {self.nama} telah mencapai batas maksimal pinjam ({self._maks_pinjam} buku).")
            return

        if buku.get_stok() <= 0:
            print(f"[GAGAL] Stok buku '{buku.judul}' sedang habis.")
            return

        buku.kurangi_stok(1)
        data_pinjam = Peminjaman(
            kode_buku=buku.kode_buku,
            tanggal_pinjam=tanggal_pinjam,
            tanggal_kembali="-",
            status="Dipinjam"
        )
        self.daftar_peminjaman.append(data_pinjam)
        print(f"[BERHASIL] {self.nama} meminjam '{buku.judul}' ({buku.kode_buku}).")

    def kembalikan_buku(self, buku: Buku, tanggal_kembali: str):
        for p in self.daftar_peminjaman:
            if p.kode_buku == buku.kode_buku and p.status == "Dipinjam":
                p.status = "Dikembalikan"
                p.tanggal_kembali = tanggal_kembali
                buku.tambah_stok(1)
                print(f"[BERHASIL] {self.nama} mengembalikan '{buku.judul}' ({buku.kode_buku}).")
                return
        print(f"[INFO] Tidak ada peminjaman aktif untuk buku '{buku.judul}' oleh {self.nama}.")


class Perpustakaan:
    def __init__(self, nama: str):
        self.nama = nama
        self.__koleksi_buku: list[Buku] = []  # composition: buku dikelola oleh Perpustakaan

    def tambah_buku(self, judul: str, penulis: str, kode_buku: str, stok: int, lokasi_rak: str) -> Buku:
        buku_baru = Buku(judul, penulis, kode_buku, stok, lokasi_rak)
        self.__koleksi_buku.append(buku_baru)
        return buku_baru

    def daftar_buku(self) -> list[Buku]:
        return self.__koleksi_buku


if __name__ == "__main__":
    perpus = Perpustakaan("Perpustakaan STITEK")

    #  Buat 3 buku (composition melalui Perpustakaan)
    b1 = perpus.tambah_buku("Dasar Pemrograman Python", "Budi Santoso", "BK001", 4, "Rak A1")
    b2 = perpus.tambah_buku("Struktur Data & Algoritma", "Rina Wijaya", "BK002", 3, "Rak A2")
    b3 = perpus.tambah_buku("Basis Data Relasional", "Ahmad Fauzi", "BK003", 2, "Rak B1")

    #  Buat 2 anggota
    ang1 = Anggota("AGT01", "Milda", maks_pinjam=3, status_aktif=True)
    ang2 = Anggota("AGT02", "Raka", maks_pinjam=2, status_aktif=True)

    print("=== PROSES TRANSAKSI PEMINJAMAN & PENGEMBALIAN ===")
    # Anggota 1 pinjam 2 buku
    ang1.pinjam_buku(b1, "2026-12-01")
    ang1.pinjam_buku(b2, "2026-12-01")

    # Anggota 2 pinjam 1 buku
    ang2.pinjam_buku(b3, "2026-12-02")

    # Pengembalian buku (misalnya Anggota 1 mengembalikan BK001)
    ang1.kembalikan_buku(b1, "2026-12-02")

    # Informasi buku dan stoknya
    print("\n=== INFORMASI BUKU DAN STOK ===")
    for buku in perpus.daftar_buku():
        print(
            f"Kode: {buku.kode_buku} | Judul: {buku.judul} | Penulis: {buku.penulis} | "
            f"Stok: {buku.get_stok()} | Rak: {buku.get_lokasi_rak()}"
        )

    # Informasi anggota
    print("\n=== INFORMASI ANGGOTA ===")
    for ang in [ang1, ang2]:
        status_teks = "Aktif" if ang.get_status() else "Nonaktif"
        print(
            f"ID: {ang.id_anggota} | Nama: {ang.nama} | "
            f"Maks Pinjam: {ang.get_maks_pinjam()} | Status: {status_teks}"
        )

    # Daftar peminjaman masing-masing anggota
    print("\n=== DAFTAR PEMINJAMAN ANGGOTA ===")
    for ang in [ang1, ang2]:
        print(f"Anggota: {ang.nama} ({ang.id_anggota})")
        if not ang.daftar_peminjaman:
            print("  - Belum ada riwayat peminjaman.")
        else:
            for p in ang.daftar_peminjaman:
                print(f"  - {p.info_peminjaman()}")

