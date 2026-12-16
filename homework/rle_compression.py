def compress(a: str, result: str):
    """
    Run-Length Encoding

    Args:
        a (str): Input file name
        result (str): Output file name
    """
    with open(a, 'r') as f:
        data = f.read()

    compressed_data = []
    count = 1

    for i in range(1, len(data)):
        if data[i] == data[i - 1]:
            count += 1
        else:
            compressed_data.append(f"{count}{data[i - 1]}")
            count = 1

    compressed_data.append(f"{count}{data[-1]}")

    with open(result, 'w') as f:
        f.write(''.join(compressed_data))
