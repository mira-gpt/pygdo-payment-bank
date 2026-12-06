# PyGDO Payment Bank

Module skeleton for manual bank-transfer payments. It depends on PyGDO's
`payment` module and does not appear as a checkout option yet.

Planned flow: give the customer the bank details, exact amount, and a unique
payment reference after checkout. Keep the order awaiting payment until staff
match the incoming transfer. Invoice generation and delivery belong to Billing.
