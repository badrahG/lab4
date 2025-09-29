def sum_numbers(a, b):
    """
    Хоёр тоог нийлбэрлэх функц.
    Хэрэв тоо биш өгөгдөл ирвэл ValueError гаргана.
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError("Тоог оруулах шаардлагатай!")
    return a + b
