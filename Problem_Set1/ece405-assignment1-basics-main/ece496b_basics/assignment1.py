import helpers

# chr(0) returns an invisible character which is not a space, NoneType, or empty.
def problem_1a():
    print('a' + chr(0) + 'b')
    print(type(chr(0)))
    print(chr(0) == '')
    print(chr(0) == None)

# Although chr(0) is represented by a single hex value like other characters ('\x00'), it does not visibly appear when printed.
def problem_1b():
    print(chr(0).__repr__())
    print(chr(1).__repr__())

# When chr(0) occurs in a string, it is omitted, but when represented on its own (in the console), it appears as the hex value '\x00'.
def problem_1c():
    print('chr(0): ' + '\''+ chr(0) + '\'')
    print("this is a test" + chr(0) + "string")

# UTF-8 encoded bytes comprise fewer possible vocabulary terms, leading to shorter training times and better usability for small training data. 
def problem_2a():
    print(chr(97).encode('utf-8'))
    print(chr(97).encode('utf-16'))
    print(chr(97).encode('utf-32'))



# Some characters are represented by multiple bytes, so parsing them as individual bytes fails. len(bytes) =/= len(characters)
def problem_2b():
    def decode_utf8_bytes_to_str_wrong(bytestring: bytes):
        return "".join([bytes([b]).decode("utf-8") for b in bytestring])
    
    message_1 = "hello!".encode("utf-8")
    print(decode_utf8_bytes_to_str_wrong(message_1))
    # >> john smith

    try:
        message_2 = "こんにちは！".encode("utf-8")
        print(decode_utf8_bytes_to_str_wrong(message_2))
    except UnicodeDecodeError as e:
        print(f'Error: {e}')
    # >> Error: 'utf-8' codec can't decode byte 0xe3 in position 0: unexpected end of data


def problem_2c():
    try:
        text = bytearray([0xC2, 0xA9])  # This is valid UTF-8
        decoded_text = text.decode('utf-8')
        print(decoded_text)
    except UnicodeDecodeError as e:
        print(f'Error: {e}')

    try:
        text = bytearray([0xC2, 0xC2])  # This is not a valid UTF-8 sequence
        decoded_text = text.decode('utf-8')
        print(decoded_text)
    except UnicodeDecodeError as e:
        print(f'Error: {e}')

# bpe tokenizer
### params: ###
# input_path: str Path to a text file with BPE tokenizer training data
# vocab_size: int A non-negative integer that defines the maximum final vocabulary size (including
#   the initial byte vocabulary, vocabulary items produced from merging, and any special tokens).
# special_tokens: list[str] A list of strings to add to the vocabulary. These special tokens do not
#   otherwise affect BPE training.
#
### returns: ###
# vocab: dict[int, bytes] The tokenizer vocabulary, a mapping from int (token ID in the vocabu￾lary) to bytes (token bytes).
# merges: list[tuple[bytes, bytes]] A list of BPE merges produced from training. Each list
#   item is a tuple of bytes (<token1>, <token2>), representing that <token1> was merged with
#   <token2>. The merges should be ordered by order of creation.
def train_bpe(input_path: str, vocab_size: int, special_tokens: list[str]):
    # pretokenization
    print()


def __main__():
    helpers.problem_set([problem_1a, problem_1b, problem_1c], problem_number='2.1', label='unicode1', desc='Understanding Unicode')
    helpers.problem_set([problem_2a, problem_2b, problem_2c], problem_number='2.2', label='unicode2', desc='Unicode Encodings')
    helpers.problem_set([train_bpe], problem_number='2.4', label='train_bpe', desc='BPE Tokenizer Training')

__main__()