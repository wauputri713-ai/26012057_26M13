# kasir.py
# tugas 1: kasir dengan diskon yang diketik pengguna dalam persen

# input
nama = input("nama barang:")
harga= int(input("harga satuan: "))
jumlah= int(input("jumlah beli: "))
persen= float(input("diskon (%): "))

# proses 
total = harga * jumlah
diskon = total * persen / 100
bayar = total - diskon

# uotput
print(f"{nama} × {jumlah}")
print(f"Total  : Rp{total:,.0f}")
print(f"Diskin : Rp{diskon:,.0f}")
print(f"Bayar  : Rp{bayar:,.0f}")
