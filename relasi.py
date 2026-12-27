# relasi aggregation
class Nilai:
    def __init__(self, kode_mk: str, skor: float):
        self.kode_mk = kode_mk
        self.skor = skor


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = []  # agregasi: Nilai dapat berdiri sendiri

    def tambah_nilai(self, nilai):
        self.daftar_nilai.append(nilai)

    def rata_rata(self):
        if not self.daftar_nilai:
            return 0.0
        total = sum(n.skor for n in self.daftar_nilai)
        return round(total / len(self.daftar_nilai), 2)


class MataKuliah:
    def __init__(self, kode: str, nama: str):
        self.kode = kode
        self.nama = nama


class ProgramStudi:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_matakuliah = []  # agregasi

    def tambah_matakuliah(self, mk: MataKuliah):
        self.daftar_matakuliah.append(mk)


# relasi composition
class Universitas:
    def __init__(self, nama):
        self.nama = nama
        self.programs = []

    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi


def report_program(prodi: ProgramStudi, semua_mahasiswa: list[Mahasiswa]):
    print(f"Program Studi: {prodi.nama}")
    print("Matakuliah:", ", ".join([mk.kode for mk in prodi.daftar_matakuliah]) or "-")
    print("Mahasiswa dan rata-rata nilai:")
    for m in semua_mahasiswa:
        relevan = [
            n for n in m.daftar_nilai
            if any(n.kode_mk == mk.kode for mk in prodi.daftar_matakuliah)
        ]
        if relevan:
            avg = sum(n.skor for n in relevan) / len(relevan)
            print(f"  {m.nim} - {m.nama}: {round(avg, 2)}")
    print("-" * 40)


if __name__ == "__main__":
    uni = Universitas("Universitas A")

    # Tambahkan 2 Program Studi baru ke objek universitas yang sudah ada
    prodi_ti = uni.buat_program("Teknik Informatika")
    prodi_si = uni.buat_program("Sistem Informasi")
    prodi_man = uni.buat_program("Manajemen")

    # Pada masing-masing Program Studi, tambahkan minimal 2 Mata Kuliah
    mk1 = MataKuliah("TI101", "Pemrograman Dasar")
    mk2 = MataKuliah("TI102", "Struktur Data")
    prodi_ti.tambah_matakuliah(mk1)
    prodi_ti.tambah_matakuliah(mk2)

    mk3 = MataKuliah("SI201", "Basis Data")
    mk4 = MataKuliah("SI202", "Analisis Perancangan Sistem")
    prodi_si.tambah_matakuliah(mk3)
    prodi_si.tambah_matakuliah(mk4)

    mk5 = MataKuliah("MN301", "Manajemen Keuangan")
    mk6 = MataKuliah("MN302", "Pemasaran Digital")
    prodi_man.tambah_matakuliah(mk5)
    prodi_man.tambah_matakuliah(mk6)

    # Buat 3 Mahasiswa, lalu buat beberapa objek Nilai dan tambahkan dengan tambah_nilai()
    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")
    m3 = Mahasiswa("23003", "Rina")

    # relasi association
    m1.tambah_nilai(Nilai("TI101", 85))
    m1.tambah_nilai(Nilai("TI102", 78))

    m2.tambah_nilai(Nilai("TI101", 90))
    m2.tambah_nilai(Nilai("SI201", 88))
    m2.tambah_nilai(Nilai("SI202", 84))

    m3.tambah_nilai(Nilai("MN301", 82))
    m3.tambah_nilai(Nilai("MN302", 87))

    semua_mahasiswa = [m1, m2, m3]

    # Tampilkan daftar mata kuliah dari setiap Program Studi
    print("=== DAFTAR MATA KULIAH SETIAP PROGRAM STUDI ===")
    for prodi in uni.programs:
        list_mk = ", ".join([f"{mk.kode} - {mk.nama}" for mk in prodi.daftar_matakuliah])
        print(f"{prodi.nama}: {list_mk if list_mk else '-'}")

    # Tampilkan daftar nilai dan rata-rata setiap mahasiswa
    print("\n=== DAFTAR NILAI & RATA-RATA MAHASISWA ===")
    for m in semua_mahasiswa:
        detail_nilai = ", ".join([f"{n.kode_mk} ({n.skor})" for n in m.daftar_nilai])
        print(f"{m.nim} - {m.nama} | Nilai: {detail_nilai} | Rata-rata: {m.rata_rata()}")

    # Panggil fungsi report_program untuk setiap Program Studi
    print("\n=== LAPORAN PROGRAM STUDI ===")
    for prodi in uni.programs:
        report_program(prodi, semua_mahasiswa)