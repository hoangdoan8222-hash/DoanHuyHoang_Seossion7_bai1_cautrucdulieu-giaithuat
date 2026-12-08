import re


class DrugArray:
    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0
        self.checks = 0

    def size(self):
        return self._size

    def capacity(self):
        return self._capacity

    def get(self, i):
        if type(i) is not int or not 0 <= i < self._size:
            raise IndexError("Chi so ngoai pham vi phan tu")
        return self._data[i]

    def _grow(self):
        # Tang so o gap doi va chep du lieu cu
        self._capacity *= 2
        new_data = [None] * self._capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
            self.copies += 1
        self._data = new_data

    def append(self, item):
        if self._size == self._capacity:
            self._grow()
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        code = code.strip().upper()
        for i in range(self._size):
            self.checks += 1
            if self._data[i][0].upper() == code:
                return i
        return None

    def items(self):
        return [self._data[i] for i in range(self._size)]


SAMPLE = [["LC101", "Panadol Extra", 24], ["LC102", "Berberin", 15], ["LC103", "Vitamin C 500mg", 40]]


def make_shelf():
    shelf = DrugArray()
    for row in SAMPLE:
        shelf.append(row[:])
    shelf.copies = shelf.checks = 0
    return shelf


def positive_qty(qty_text):
    # Kiem tra so hop truoc khi thay doi du lieu
    try:
        qty = int(qty_text)
    except (ValueError, TypeError):
        raise ValueError("So hop phai la so nguyen duong")
    if qty <= 0:
        raise ValueError("So hop phai la so nguyen duong")
    return qty


def receive(shelf, code, name, qty_text):
    code = code.strip().upper()
    if not re.fullmatch(r"LC[0-9]{3}", code):
        raise ValueError("Ma thuoc phai co dang LC va 3 chu so")
    qty = positive_qty(qty_text)
    i = shelf.find(code)
    if i is not None:
        drug = shelf.get(i)
        drug[2] += qty
        return "cong", drug
    name = name.strip()
    if not name:
        raise ValueError("Ten thuoc khong duoc de trong")
    drug = [code, name, qty]
    shelf.append(drug)
    return "them", drug


def sell(shelf, code, qty_text):
    code = code.strip().upper()
    i = shelf.find(code)
    if i is None:
        raise ValueError(f"Khong co thuoc {code}")
    qty = positive_qty(qty_text)
    drug = shelf.get(i)
    if qty > drug[2]:
        raise ValueError(f"Khong du hang: con {drug[2]} hop")
    drug[2] -= qty
    return drug
