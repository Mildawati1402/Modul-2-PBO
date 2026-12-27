class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim               # public
        self.nama = nama             # public
        self._semester = semester    # protected
        self.__ipk = ipk             # private

    # Getter dan Setter untuk _semester (protected)
    def get_semester(self):
        return self._semester

    def set_semester(self, semester_baru):
        if semester_baru < 1:
            raise ValueError("Semester tidak boleh kurang dari 1.")
        self._semester = semester_baru

    # Getter dan Setter untuk __ipk (private)
    def get_ipk(self):
        return self.__ipk

    def set_ipk(self, ipk_baru):
        if not (0.0 <= ipk_baru <= 4.0):
            raise ValueError("IPK harus berada di antara 0.0 dan 4.0.")
        self.__ipk = round(ipk_baru, 2)


if __name__ == "__main__":
    # Buat 2 objek Mahasiswa
    mhs1 = Mahasiswa("20251018", "Milda", 3, 3.80)
    mhs2 = Mahasiswa("20251025", "Raka", 1, 3.25)

    print("=== DATA AWAL MAHASISWA ===")
    print(f"NIM: {mhs1.nim} | Nama: {mhs1.nama} | Semester: {mhs1.get_semester()} | IPK: {mhs1.get_ipk()}")
    print(f"NIM: {mhs2.nim} | Nama: {mhs2.nama} | Semester: {mhs2.get_semester()} | IPK: {mhs2.get_ipk()}")

    # Ganti semester dan IPK
    mhs1.set_semester(4)
    mhs1.set_ipk(3.92)

    mhs2.set_semester(2)
    mhs2.set_ipk(3.55)

    print("\n=== DATA SETELAH PERUBAHAN ===")
    print(f"NIM: {mhs1.nim} | Nama: {mhs1.nama} | Semester: {mhs1.get_semester()} | IPK: {mhs1.get_ipk()}")
    print(f"NIM: {mhs2.nim} | Nama: {mhs2.nama} | Semester: {mhs2.get_semester()} | IPK: {mhs2.get_ipk()}")