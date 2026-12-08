# Bo kiem tra tu tao theo cac muc trong de va test goc da doc.
import subprocess
import sys
from quay_thuoc import DrugArray, make_shelf, receive, sell


def check_append():
    a = DrugArray()
    caps = []
    for i in range(9):
        a.append([i])
        caps.append(a.capacity())
    assert caps == [1, 2, 4, 4, 8, 8, 8, 8, 16]
    assert a.size() == 9 and a.copies == 15


def check_storage():
    a = DrugArray()
    for i in range(5):
        a.append([i])
    assert len(a._data) == a.capacity() == 8
    assert a.items() == [[0], [1], [2], [3], [4]]


def check_find():
    s = make_shelf()
    for code, index, checks in [("LC101", 0, 1), (" lc103 ", 2, 3), ("LC999", None, 3)]:
        s.checks = 0
        assert s.find(code) == index and s.checks == checks


def raises(message, task):
    try:
        task()
    except ValueError as error:
        assert str(error) == message
        return
    raise AssertionError("Missing ValueError")


def check_receive_sell():
    s = make_shelf()
    assert receive(s, "LC104", " Men vi sinh ", "30") == ("them", ["LC104", "Men vi sinh", 30])
    assert receive(s, "lc102", "", "10") == ("cong", ["LC102", "Berberin", 25])
    assert sell(s, "LC101", "24")[2] == 0
    raises("Khong du hang: con 0 hop", lambda: sell(s, "LC101", "1"))
    raises("Khong co thuoc LC999", lambda: sell(s, "lc999", "1"))
    raises("Ma thuoc phai co dang LC va 3 chu so", lambda: receive(s, "LC10", "X", "5"))
    raises("So hop phai la so nguyen duong", lambda: receive(s, "LC105", "X", "0"))
    raises("Ten thuoc khong duoc de trong", lambda: receive(s, "LC105", " ", "5"))
    assert s.size() == 4


def check_many():
    from time import perf_counter
    start = perf_counter()
    a = DrugArray()
    for i in range(100000):
        a.append([i])
    assert (a.copies, a.capacity()) == (131071, 131072)
    assert perf_counter() - start < 2


def check_cli():
    keys = ["1", "2", "LC104", "Men vi sinh Biolactyl", "30", "2", "lc102", "", "10", "1", "3", "lc103", "3", "LC999", "4", "LC101", "30", "4", "LC101", "0", "2", "LC10", "X", "5", "x", "5"]
    result = subprocess.run([sys.executable, "main.py"], input="\n".join(keys)+"\n", capture_output=True, text=True, encoding="utf-8", timeout=10)
    assert result.returncode == 0
    lines = ["3. LC103 | Vitamin C 500mg | 40 hop", "Dang luu 3/4 o, da chep 0 lan", "Da them moi LC104: con 30 hop.", "Da cong them LC102: con 25 hop.", "Dang luu 4/4 o, da chep 0 lan", "Vi tri 3: Vitamin C 500mg, con 40 hop (so sanh 3 ma).", "Khong co thuoc nay (so sanh 4 ma).", "Loi: Khong du hang: con 24 hop", "Loi: So hop phai la so nguyen duong", "Loi: Ma thuoc phai co dang LC va 3 chu so", "Lua chon khong hop le, vui long nhap so tu 1 den 5.", "Da dong quay. Chuc suc khoe!"]
    pos = 0
    for line in lines:
        pos = result.stdout.index(line, pos) + len(line)


if __name__ == "__main__":
    checks = [check_append, check_storage, check_find, check_receive_sell, check_many, check_cli]
    passed = 0
    for check in checks:
        try:
            check()
            print("DAT |", check.__name__)
            passed += 1
        except Exception as error:
            print("LOI |", check.__name__, error)
    print(f"Ket qua: {passed}/6 muc dat")
