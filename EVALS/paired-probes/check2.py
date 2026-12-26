from check import A, L, Loan, Rate, Archive, Decimal, done, views

for price, cents in [("0", 0), (".0001", 5), (".025", 5), (".05", 5), (".065", 6)]:
    rate = Rate("a", "book", A, Decimal(price))
    views(price, Archive((L,), (), (rate,)), [("a", "07", cents, 1)])
loans = (L, Loan("2", "a", "07", A, "book"), Loan("3", "a", "08", A, "book"),
         Loan("4", "b", "07", A, "book"))
rates = (Rate("a", "book", A, Decimal(".03")), Rate("b", "book", A, Decimal(".01")))
views("scope", Archive(loans, (), rates),
      [("a", "07", 6, 2), ("a", "08", 5, 1), ("b", "07", 5, 1)], 1)
done()
