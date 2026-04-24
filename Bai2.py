import re
from collections import Counter


def clean_and_tokenize(text):
    text = text.lower()
    text = re.sub(r'[.,!?;:\"()\[\]{}]', ' ', text)
    words = [word for word in text.split() if word]
    return words


def get_word_statistics(text):
    words = clean_and_tokenize(text)
    total_words = len(words)
    most_common = None
    if words:
        counts = Counter(words)
        most_common = counts.most_common(1)[0]
    return words, total_words, most_common


def main():
    print('Phân tích và thống kê văn bản')
    text = input('Nhập đoạn văn bản (2-3 câu): ').strip()
    if not text:
        print('Không có văn bản nào được nhập.')
        return

    words, total_words, most_common = get_word_statistics(text)

    print('\nDanh sách từ sau khi tách:')
    print(words)
    print(f'Tổng số từ: {total_words}')

    if most_common:
        word, count = most_common
        print(f'Từ xuất hiện nhiều nhất: "{word}" (xuất hiện {count} lần)')
    else:
        print('Không tìm được từ nào.')


if __name__ == '__main__':
    main()
