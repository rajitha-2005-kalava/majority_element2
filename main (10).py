def majorityElement(nums):
    if not nums:
        return []

    # Step 1: Find potential candidates
    cand1, cand2 = None, None
    count1, count2 = 0, 0

    for num in nums:
        if num == cand1:
            count1 += 1
        elif num == cand2:
            count2 += 1
        elif count1 == 0:
            cand1, count1 = num, 1
        elif count2 == 0:
            cand2, count2 = num, 1
        else:
            count1 -= 1
            count2 -= 1

    # Step 2: Verify the candidates
    resul
