import threading

def EvenList(arr):
    even = []
    sum_even = 0

    for i in arr:
        if i % 2 == 0:
            even.append(i)
            sum_even += i

    print("Even Elements :", even)
    print("Sum of Even Elements :", sum_even)


def OddList(arr):
    odd = []
    sum_odd = 0

    for i in arr:
        if i % 2 != 0:
            odd.append(i)
            sum_odd += i

    print("Odd Elements :", odd)
    print("Sum of Odd Elements :", sum_odd)


def main():
    arr = []

    size = int(input("Enter number of elements : "))

    print("Enter the elements :")
    for i in range(size):
        no = int(input())
        arr.append(no)

    T1 = threading.Thread(target=EvenList, args=(arr,))
    T2 = threading.Thread(target=OddList, args=(arr,))

    T1.start()
    T2.start()

    T1.join()
    T2.join()


if __name__ == "__main__":
    main()