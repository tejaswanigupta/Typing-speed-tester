import time
import random

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "Typing speed tests are a great way to improve your typing skills.",
    "Practice makes perfect when it comes to typing.",
    "Accuracy is just as important as speed in typing.",
]


def measure_accuracy(test_sentence, user_input):
    correctCharacters = sum(1 for a, b in zip(
        test_sentence, user_input) if a == b)
    accuracy = correctCharacters / len(test_sentence) * 100
    return accuracy


def typing_speed_test():
    # picks the random sentence from the list of sentences
    test_sentence = random.choice(sentences)
    print("Type the following sentence as fast as you can:")
    print(test_sentence)
    input("Press Enter to start...")
    start_time = time.time()  # measure the time when the user starts typing
    user_input = input("\nStart Typing...")
    end_time = time.time()  # measure the time when the user finishes typing
    time_taken = end_time - start_time  # calculate the time taken to type
    words_count = len(test_sentence.split(" "))
    # count the number of words typed by the user
    words_typed = len(user_input.split())
    wpm = words_typed / time_taken  # calculate words per minute
    print("results:")
    print(f"Time taken: {time_taken:.2f} seconds")
    print(f"Words typed: {words_typed}")
    print(f"Typing speed:{words_count/(time_taken/60):.2f} Words per minute")
    measure_accuracy(test_sentence, user_input)
    print(f"Accuracy: {measure_accuracy(test_sentence, user_input):.2f}%")


typing_speed_test()
