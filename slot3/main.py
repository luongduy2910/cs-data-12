# Bài tập 1: Viết ứng dụng tìm số lớn thứ hai trong danh sách số nguyên
print("Bài tập 1: Tìm số lớn thứ hai trong danh sách số nguyên")

def find_second_largest(numbers):
    if len(numbers) < 2:
        return None  
    
    # float('-inf') đại diện cho giá trị âm vô cực, 
    # đảm bảo mọi số nguyên đều lớn hơn nó
    first = second = float('-inf')

    # thuật toán O(n) để tìm số lớn thứ hai
    for num in numbers:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num

    return second if second != float('-inf') else None

input_str = input("Nhập vào một danh sách các số nguyên, phân tách bởi dấu phẩy: ")
try:
    numbers = [int(num.strip()) for num in input_str.split(',')]
    second_largest = find_second_largest(numbers)
    if second_largest is not None:
        print(f"Số lớn thứ hai trong danh sách là: {second_largest}")
    else:
        print("Không đủ số để tìm số lớn thứ hai.")
except ValueError:
    print("Vui lòng nhập đúng định dạng số nguyên, phân tách bởi dấu phẩy.")

print("-"*50)

# Bài tập 2: Viết ứng dụng phân loại số chẵn và số lẻ trong danh sách số nguyên
print("Bài tập 2: Phân loại số chẵn và số lẻ trong danh sách số nguyên")
def classify_even_odd(numbers):
    even_numbers = []
    odd_numbers = []
    
    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)
        else:
            odd_numbers.append(num)
    
    return even_numbers, odd_numbers
input_str = input("Nhập vào một danh sách các số nguyên, phân tách bởi dấu phẩy: ")
try:
    numbers = [int(num.strip()) for num in input_str.split(',')]
    even_numbers, odd_numbers = classify_even_odd(numbers)
    print(f"Số chẵn: {even_numbers}")
    print(f"Số lẻ: {odd_numbers}")
except ValueError:
    print("Vui lòng nhập đúng định dạng số nguyên, phân tách bởi dấu phẩy.")


print("-"*50)

# Bài tập 3: Viết ứng dụng lọc các số lớn hơn hoặc bằng một ngưỡng cho trước
print("Bài tập 3: Lọc các số lớn hơn hoặc bằng một ngưỡng cho trước")
def filter_numbers(numbers, threshold):
    return [num for num in numbers if num >= threshold]
input_str = input("Nhập vào một danh sách các số nguyên, phân tách bởi dấu phẩy: ")
try:
    numbers = [int(num.strip()) for num in input_str.split(',')]
    threshold = int(input("Nhập vào ngưỡng: "))
    filtered_numbers = filter_numbers(numbers, threshold)
    print(f"Các số lớn hơn hoặc bằng {threshold}: {filtered_numbers}")
except ValueError:
    print("Vui lòng nhập đúng định dạng số nguyên, phân tách bởi dấu phẩy và ngưỡng là một số nguyên.")

print("-"*50)

# Bài tập 4: Viết ứng dụng sắp xếp danh sách số nguyên theo thứ tự tăng dần
print("Bài tập 4: Sắp xếp danh sách số nguyên theo thứ tự tăng dần")
def sort_numbers(numbers):
    # Áp dụng thuật toán Selection Sort 
    # để sắp xếp danh sách theo thứ tự tăng dần.
    n = len(numbers)
    for i in range(n):
        min_index = i
        for j in range(i+1, n):
            if numbers[j] < numbers[min_index]:
                min_index = j
        numbers[i], numbers[min_index] = numbers[min_index], numbers[i]
    return numbers

input_str = input("Nhập vào một danh sách các số nguyên, phân tách bởi dấu phẩy: ")
try:
    numbers = [int(num.strip()) for num in input_str.split(',')]
    sorted_numbers = sort_numbers(numbers)
    print(f"Danh sách số nguyên sau khi sắp xếp: {sorted_numbers}")
except ValueError:
    print("Vui lòng nhập đúng định dạng số nguyên, phân tách bởi dấu phẩy.")

print("-"*50)

# Bài tập 5: Viết ứng dụng tìm kiếm phần tử trong danh sách số nguyên
print("Bài tập 5: Tìm kiếm phần tử trong danh sách số nguyên")
def search_number(numbers, target):
    # Áp dụng thuật toán Linear Search để tìm kiếm phần tử trong danh sách.
    for index, num in enumerate(numbers):
        if num == target:
            return index
    return -1
input_str = input("Nhập vào một danh sách các số nguyên, phân tách bởi dấu phẩy: ")
try:
    numbers = [int(num.strip()) for num in input_str.split(',')]
    target = int(input("Nhập vào số cần tìm: "))
    index = search_number(numbers, target)
    if index != -1:
        print(f"Số {target} được tìm thấy tại vị trí: {index}")
    else:
        print(f"Số {target} không được tìm thấy trong danh sách.")
except ValueError:
    print("Vui lòng nhập đúng định dạng số nguyên, phân tách bởi dấu phẩy và số cần tìm là một số nguyên.")




