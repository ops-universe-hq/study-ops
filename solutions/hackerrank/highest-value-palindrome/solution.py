def highestValuePalindrome(s, n, k):
    digits = list(s)
    changed = [False] * n
    left, right = 0, n - 1
    while left < right:
        if digits[left] != digits[right]:
            bigger = max(digits[left], digits[right])
            digits[left] = digits[right] = bigger
            changed[left] = True
            k -= 1
        left += 1
        right -= 1
    if k < 0:
        return '-1'
    left, right = 0, n - 1
    while left <= right:
        if left == right:
            if k > 0:
                digits[left] = '9'
        elif digits[left] != '9':
            if changed[left] or changed[right]:
                if k >= 1:
                    digits[left] = digits[right] = '9'
                    k -= 1
            elif k >= 2:
                digits[left] = digits[right] = '9'
                k -= 2
        left += 1
        right -= 1
    return ''.join(digits)
