import random
import time


def choose_word():
    words = ["pokemon", "apple", "computer", "python", "hangman", "programming", "challenge", "developer"]
    return random.choice(words)


def display_word(secret_word, guessed_letters):
    return " ".join(letter if letter in guessed_letters else '_' for letter in secret_word)


def save_result(secret_word, elapsed_time, wrong_guesses):
    with open('hangman_result.txt', 'w', encoding='utf-8') as file:
        if elapsed_time is not None:
            file.write(f'Từ bí mật: {secret_word}\n')
            file.write(f'Thời gian hoàn thành: {elapsed_time:.2f} giây\n')
        else:
            file.write(f'Từ bí mật: {secret_word}\n')
            file.write(f'Số lượt sai còn lại: {5 - wrong_guesses}\n')


def main():
    secret_word = choose_word()
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 5

    print('Mini Hangman: Đoán chữ cái')
    print('Từ bí mật có độ dài:', len(secret_word))
    print(display_word(secret_word, guessed_letters))

    start_time = time.time()

    while wrong_guesses < max_wrong and '_' in display_word(secret_word, guessed_letters):
        guess = input('Đoán một chữ cái: ').strip().lower()
        if not guess or len(guess) != 1 or not guess.isalpha():
            print('Vui lòng nhập đúng 1 chữ cái.')
            continue

        if guess in guessed_letters:
            print('Bạn đã đoán chữ cái này rồi.')
            continue

        if guess in secret_word:
            guessed_letters.add(guess)
            print('Đúng rồi!')
        else:
            wrong_guesses += 1
            guessed_letters.add(guess)
            print(f'Sai rồi. Còn {max_wrong - wrong_guesses} lượt sai.')

        print(display_word(secret_word, guessed_letters))

    elapsed_time = None
    if '_' not in display_word(secret_word, guessed_letters):
        elapsed_time = time.time() - start_time
        print(f'Chúc mừng! Bạn đã đoán đúng từ "{secret_word}" trong {elapsed_time:.2f} giây.')
    else:
        print(f'Bạn đã thua. Từ bí mật là "{secret_word}".')

    save_result(secret_word, elapsed_time, wrong_guesses)
    print('Kết quả đã được lưu vào hangman_result.txt')


if __name__ == '__main__':
    main()
