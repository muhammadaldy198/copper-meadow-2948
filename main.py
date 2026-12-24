import os

input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(input_dir)[0]
fd = os.open(input_dir + "/" + name, os.O_RDONLY)
data = os.read(fd, os.fstat(fd).st_size)
digit_values = bytes((i - 48) if 48 <= i <= 57 else i for i in range(256))
vals = data.translate(digit_values)
out = bytearray()
extend = out.extend
pieces = [None] * 256
letter = 0
count = 0
for byte in vals:
    if byte >= 97:
        if count:
            piece = pieces[letter]
            if piece is None:
                single = bytes([letter])
                piece = [single * i for i in range(64)]
                pieces[letter] = piece
            extend(piece[count] if count < 64 else bytes([letter]) * count)
        letter = byte
        count = 0
    elif byte <= 9:
        count = count * 10 + byte
if count:
    piece = pieces[letter]
    if piece is None:
        single = bytes([letter])
        piece = [single * i for i in range(64)]
        pieces[letter] = piece
    extend(piece[count] if count < 64 else bytes([letter]) * count)
out_fd = os.open(output_dir + "/" + name[:-3] + ".out",
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
written = os.writev(out_fd, (out, b"\n"))
if written < len(out) + 1:
    os.write(out_fd, (bytes(out) + b"\n")[written:])
os._exit(0)
