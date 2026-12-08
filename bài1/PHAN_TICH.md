# PHAN TICH - QUAY THUOC LONG CHAU

## 1. Input va Output

| Chuc nang | Input | Output |
|---|---|---|
| Xem quay | Chon 1 | Danh sach thuoc, size, capacity, copies |
| Nhap thuoc | Ma, ten, so hop | Them moi hoac cong don so hop |
| Tra cuu | Ma thuoc | Vi tri, ten, so hop, so lan so sanh; hoac thong bao khong co |
| Ban thuoc | Ma, so hop | So hop con lai |
| Thoat | Chon 5 | Thong bao dong quay |

Cac truong hop dac biet:
- Mang co 5 thuoc va 8 o: chi hien thi 5 thuoc, khong hien o None.
- Mang day: tao mang moi gap doi, chep cac phan tu cu.
- Ma nhap sai dang LC va 3 chu so, so hop sai, ten moi trong: bao loi, khong doi danh sach thuoc.
- Ma da co: cong don, khong can ten moi.
- Ban ma khong co hoac ban qua so hop: bao loi, khong doi ton kho.
- Menu sai: bao lua chon khong hop le, hien lai menu.

Luong chuong trinh:
1. Tao quay mau bang make_shelf().
2. In menu va nhan lua chon.
3. Nhan du lieu can thiet va goi ham nghiep vu.
4. In ket qua hoac bat ValueError de in loi.
5. Lap lai menu den khi chon 5.

## 2. Mang dong

| Lan them | size | capacity | copies |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Khi them n thuoc (n >= 1), capacity cuoi la luy thua cua 2 nho nhat khong nho hon n. Tong copies = capacity - 1, nho hon 2n.
Tong chi phi n lan them la O(n), nen trung binh moi lan them la O(1) khau hao. Chi khi mang day moi phai chep du lieu.

## 3. So sanh va Big-O

| Vi tri ma | So lan so sanh | Big-O |
|---|---:|---|
| Dau | 1 | O(1) |
| Cuoi | n | O(n) |
| Khong co | n | O(n) |

Cac gia tri tren tinh cho mot lan find, voi n la so thuoc dang luu.

| Ham | Big-O |
|---|---|
| append khi con o | O(1) |
| append khi doi vung | O(n) |
| append khau hao | O(1) |
| find xau nhat | O(n) |
| items | O(n) |

items tao danh sach ket qua gom n thuoc, khong lay cac o trong. Vung luu tru co dung capacity o. Khi nhap thuoc trung ma, size va capacity khong doi.
