import threading

def Small(str1):
    count = 0

    for ch in str1:
        if ch >= 'a' and ch <= 'z':
            count += 1

    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)
    print("Lowercase Characters :", count)
    print()


def Capital(str1):
    count = 0

    for ch in str1:
        if ch >= 'A' and ch <= 'Z':
            count += 1

    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)
    print("Uppercase Characters :", count)
    print()


def Digits(str1):
    count = 0

    for ch in str1:
        if ch >= '0' and ch <= '9':
            count += 1

    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)
    print("Digits :", count)
    print()


def main():
    str1 = input("Enter a string : ")

    T1 = threading.Thread(target=Small, args=(str1,))
    T2 = threading.Thread(target=Capital, args=(str1,))
    T3 = threading.Thread(target=Digits, args=(str1,))

    T1.start()
    T2.start()
    T3.start()

    T1.join()
    T2.join()
    T3.join()


if __name__ == "__main__":
    main()