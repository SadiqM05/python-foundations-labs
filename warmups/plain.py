def warmup1():
    for i in range(1, 11):
        print(i, end=", " if i < 10 else "\n")


def warmup2():
    for i in range(1, 21):
        if i % 2 == 0:
            print(i, end=", " if i < 20 else "\n")


def warmup3():
    nums = [4,8,15,16]
    for i, n in enumerate(nums):
        print(f"index: {i}; number: {n}")


def warmup4():
    nums = [1,2,3,4,5]
    total = 0
    for i in nums:
        total += i

    print(f"the sum of the 'nums' array is {total}")


def warmup5():
    nums = [6, 3, 9, 35]
    temp = float('-inf')
    for i in nums:
        if temp < i:
            temp = i

    print(f"the biggest number in 'nums' array is {temp}")

def warmup6():
    # FizzBuzz 1-30
    # if the number is divisible by 3, print Fizz instead of the number
    # divisible by 5, print Buzz instead
    # divisible by both, print FizzBuzz
    # else, print the number 
    for i in range(1, 31):
        ending = ", " if i < 30 else "\n"
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz", end=ending)
        elif i % 3 == 0:
            print("Fizz", end=ending)
        elif i % 5 == 0:
            print("Buzz", end=ending)
        else:
            print(f"{i}", end=ending)


def warmup7():
    nums = [1,2,-3, 4, -5, 10]
    agg = 0
    for i in nums:
        if i < 0:
            agg += 1

    print(f"the number of negative nums in 'nums' array is {agg}")


def main():
    warmup1()
    warmup2()
    warmup3()
    warmup4()
    warmup5()
    warmup6()
    warmup7()

if __name__ == "__main__":
    main()
