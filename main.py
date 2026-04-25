import time
import random

# Stylish welcome banner
print("=" * 60)
print("⌨️🔥 WELCOME TO PYTHON TYPING SPEED TEST 🔥⌨️")
print("=" * 60)

# Sentences for test
sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "A journey of a thousand miles begins with a single step.",
    "This is the way for us to reference the object of the class.",
    "Python is a powerful and beginner friendly programming language.",
    "Success usually comes to those who are too busy to be looking for it."
]

def measure_accuracy(user_input, test_sentence):
    correct_chars = 0

    for a, b in zip(user_input, test_sentence):
        if a.lower() == b.lower():   # Ignore uppercase/lowercase
            correct_chars += 1

    accuracy = (correct_chars / len(test_sentence)) * 100 if test_sentence else 0
    return accuracy


def typing_test():
    while True:
        test_sentence = random.choice(sentences)

        print("\n📝 Type the following sentence exactly as shown:\n")
        print(f'"{test_sentence}"')

        input("\nPress Enter when you are ready to start...")

        print("\n⏳ Timer Started... Start Typing Now!\n")

        # Start timer
        start_time = time.time()

        # User input
        user_input = input("👉 Your Input: ")

        # End timer
        end_time = time.time()

        # Calculate time
        time_taken = round(end_time - start_time, 2)

        # Word count based on user input
        word_count = len(user_input.split())

        # WPM Calculation
        if time_taken > 0:
            wpm = (word_count / time_taken) * 60
        else:
            wpm = 0

        # Accuracy Calculation
        accuracy = measure_accuracy(user_input, test_sentence)

        # Performance message
        if wpm >= 60:
            performance = "🚀 Excellent Typing Speed!"
        elif wpm >= 40:
            performance = "🔥 Very Good!"
        elif wpm >= 20:
            performance = "👍 Good, Keep Practicing!"
        else:
            performance = "💪 Need More Practice!"

        # Final Results
        print("\n" + "=" * 60)
        print("📊 YOUR TYPING TEST RESULT")
        print("=" * 60)
        print(f"⏰ Time Taken      : {time_taken} seconds")
        print(f"📝 Words Typed     : {word_count}")
        print(f"⚡ Typing Speed    : {wpm:.2f} WPM")
        print(f"🎯 Accuracy        : {accuracy:.2f}%")
        print(f"🏆 Performance     : {performance}")
        print("=" * 60)

        # Retry option
        choice = input("\nDo you want to try again? (yes/no): ").lower()

        if choice != "yes":
            print("\n🙏 Thank you for using Typing Speed Test!")
            print("Keep practicing and keep improving 🚀")
            break


# Run the program
typing_test()