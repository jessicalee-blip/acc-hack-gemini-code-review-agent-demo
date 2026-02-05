def calculate_area(radius):
    # Intentional bug: missing import for math
    import math
    return math.pi * radius ** 2

def main():
    print("Area of circle with radius 5:", calculate_area(5))
    
    # Intentional bug: undefined variable
    print("Result:", undefined_variable)

if __name__ == "__main__":
    main()
