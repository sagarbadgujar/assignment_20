import threading

def EvenFactor(no):
    sum_even = 0

    print("Even Factors are : ", end=" ")
    for i in range(1, no + 1):
        if no % i == 0 and i % 2 == 0:
            print(i, end=" ")
            sum_even += i

    print("\nSum of Even Factors :", sum_even)


def OddFactor(no):
    sum_odd = 0

    print("Odd Factors are : ", end=" ")
    for i in range(1, no + 1):
        if no % i == 0 and i % 2 != 0:
            print(i, end=" ")
            sum_odd += i

    print("\nSum of Odd Factors :", sum_odd)


def main():
    no = int(input("Enter a number : "))

    T1 = threading.Thread(target=EvenFactor, args=(no,))
    T2 = threading.Thread(target=OddFactor, args=(no,))

    T1.start()
    T2.start()

    T1.join()
    T2.join()

    print("Exit from main")


if __name__ == "__main__":
    main()