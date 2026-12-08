from quay_thuoc import make_shelf, receive, sell


def main():
    shelf = make_shelf()
    while True:
        print("\n===== NHA THUOC LONG CHAU - QUAY THUOC =====")
        print("1. Xem quay thuoc\n2. Nhap thuoc\n3. Tra cuu thuoc\n4. Ban thuoc\n5. Thoat")
        try:
            choice = input("Chon chuc nang (1-5): ").strip()
            if choice == "1":
                for i, drug in enumerate(shelf.items(), 1):
                    print(f"{i}. {drug[0]} | {drug[1]} | {drug[2]} hop")
                print(f"Dang luu {shelf.size()}/{shelf.capacity()} o, da chep {shelf.copies} lan")
            elif choice == "2":
                code = input("Ma thuoc: ")
                name = input("Ten thuoc: ")
                qty = input("So hop: ")
                action, drug = receive(shelf, code, name, qty)
                if action == "cong":
                    print(f"Da cong them {drug[0]}: con {drug[2]} hop.")
                else:
                    print(f"Da them moi {drug[0]}: con {drug[2]} hop.")
            elif choice == "3":
                code = input("Ma thuoc: ")
                shelf.checks = 0
                i = shelf.find(code)
                if i is None:
                    print(f"Khong co thuoc nay (so sanh {shelf.checks} ma).")
                else:
                    drug = shelf.get(i)
                    print(f"Vi tri {i + 1}: {drug[1]}, con {drug[2]} hop (so sanh {shelf.checks} ma).")
            elif choice == "4":
                code = input("Ma thuoc: ")
                qty = input("So hop: ")
                drug = sell(shelf, code, qty)
                print(f"Da ban {drug[0]}: con {drug[2]} hop.")
            elif choice == "5":
                print("Da dong quay. Chuc suc khoe!")
                break
            else:
                print("Lua chon khong hop le, vui long nhap so tu 1 den 5.")
        except ValueError as error:
            print("Loi:", error)
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    main()
