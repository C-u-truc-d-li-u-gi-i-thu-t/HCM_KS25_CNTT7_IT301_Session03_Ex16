"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""

from functools import lru_cache


def choose_count_v1(n, k):
    """Đệ quy theo công thức Pascal; thời gian O(2^n), stack O(n)."""
    if n < 0 or k < 0 or k > n:
        return 0

    # Chọn 0 ô hoặc chọn hết n ô đều có đúng một cách.
    if k == 0 or k == n:
        return 1

    # Một tập chọn hoặc chứa hộp cuối, hoặc không chứa hộp cuối.
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


def choose_count_v2(n, k):
    """Nhân chia số nguyên; thời gian O(min(k, n-k)), bộ nhớ O(1)."""
    if n < 0 or k < 0 or k > n:
        return 0

    if k == 0 or k == n:
        return 1

    # Dùng tính đối xứng để giảm số bước tính.
    smaller_k = min(k, n - k)
    result = 1

    # Mỗi phép chia là chia hết; toàn bộ phép tính dùng số nguyên.
    for i in range(1, smaller_k + 1):
        result = result * (n - smaller_k + i) // i

    return result


@lru_cache(maxsize=None)
def prize_message(n, k):
    """Tạo thông báo bằng cách nhân chia; O(min(k, n-k)) thời gian."""
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."

    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."

    ways = choose_count_v2(n, k)
    return f"Có {ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
