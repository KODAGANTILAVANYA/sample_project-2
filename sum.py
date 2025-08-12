def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    print("All tests passed!")

if __name__ == "__main__":
    # Run the function
    print("Sum of 5 and 10 is:", add(5, 10))

    # Run the tests
    test_add()
