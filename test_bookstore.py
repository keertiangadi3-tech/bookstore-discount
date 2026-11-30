from bookstore import calculate_bill
def test_no_discount():
    total, discount, final = calculate_bill(3, 100)
    assert total == 300
    assert discount == 0
    assert final == 300
def test_five_books_discount():
    total, discount, final = calculate_bill(5, 100)
    assert total == 500
    assert discount == 25
    assert final == 475
def test_ten_books_discount():
    total, discount, final = calculate_bill(10, 100)
    assert total == 1000
    assert discount == 100
    assert final == 900