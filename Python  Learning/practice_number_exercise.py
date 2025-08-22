

def number_prgrm_exercise():
    number1 = int(input("Enter first number: "))
    number2 = int(input("Enter second number: "))
    number3 = int(input("Enter third number: "))
    sum1 = number1 + number2 + number3
    print(f"Sum: {sum1}")
    num_list = [number1, number2, number3]
    num_list.sort(reverse=True)
    print(f"Largest: {num_list[0]}")
    print(f"Smallest: {num_list[-1]}")

# from collections import Counter

from collections import Counter

# word counter function creation
def word_counter():
    sentence = input("Enter a full sentence: ")
    words = sentence.split()
    word_counts = Counter(words)
    most_common_word = word_counts.most_common(1)[0][0]
    for word in words:
        print(word)
    reversed_words = words[::-1]
    print(words)
    print(f"Most common word: {most_common_word}")

def num_prgrm_exercise_2():
    user_entry = input("Enter a list of numbers seperated by spaces: ")
    num_list = [int(num) for num in user_entry.split()]
    print(f"Numbers: {num_list}")
    avg_num = sum(num_list) / len(num_list)
    print(f"Average: {avg_num}")
    greater_than_avg = [num for num in num_list if num > avg_num]
    print(f"Numbers greater than average: {greater_than_avg}")
 